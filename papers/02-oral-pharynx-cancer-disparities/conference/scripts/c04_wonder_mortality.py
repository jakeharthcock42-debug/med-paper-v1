"""Paper 02 conference: common-period 2019-2023 mortality from CDC WONDER tab-delimited exports.

Usage (run from anywhere):
  python scripts/c04_wonder_mortality.py --states A.txt --us B.txt [--us-ex-ms C.txt]
      [--outdir processed] [--report reports/c04_wonder_output.md] [--allow-unreliable]

Expected files: standard CDC WONDER "Export" text files (tab-delimited) from Underlying Cause of Death,
single race, grouped by State (file A: MS, AL, AR, LA, TN) or not grouped (files B, C), and by
Single Race 6 and Hispanic Origin, with Deaths, Population and Age Adjusted Rate (standard error optional).
Rows are located by their labels, so column order and extra code columns do not matter.
The query-parameter footer must be intact (saved with the export) and is checked.

Fails loudly (exit code 2, nothing written) if, for any Black or White non-Hispanic row used:
  - Deaths, Population or Age Adjusted Rate is "Suppressed", "Missing", "Not Applicable", blank or non-numeric;
  - the rate is flagged Unreliable (fewer than 20 deaths), or Deaths < 20 (unless --allow-unreliable);
  - Deaths < 11 (project rule; such counts are never reported);
  - the expected row is missing or duplicated, or an unexpected state appears in file A;
  - the footer does not show years 2019-2023, ICD-10 C00-C14, or the 2000 US standard population.
Nothing is imputed, estimated or back-calculated from totals.

CIs: age-adjusted rate CIs use the gamma (Fay-Feuer) interval when the standard error is exported
(the Tiwari et al. 2006 modification needs age-specific weights, which WONDER does not export); otherwise WONDER's own 95% CI columns are used if present; otherwise
the script stops. Rate-ratio and ratio-of-rate-ratio CIs are log-normal with delta-method SEs on the log
scale (labeled approximate). MS/US ratio treats MS and US as independent; MS is part of the US, so that CI
is conservative. Holm correction over the 4 MS-vs-neighbor comparisons.
"""
import argparse, csv, hashlib, io, math, os, re, sys
from datetime import datetime
import numpy as np
from scipy.stats import norm, chi2

Z = norm.ppf(0.975)
STATES = {'Mississippi': 'MS', 'Alabama': 'AL', 'Arkansas': 'AR', 'Louisiana': 'LA', 'Tennessee': 'TN'}
NEIGHBORS = ['AL', 'AR', 'LA', 'TN']
BAD = re.compile(r'^\s*(suppressed|unreliable|missing|not applicable|not available|n/?a|\*+)?\s*(\(?(unreliable)\)?)?\s*$', re.I)


class Fail(Exception):
    pass


def die(msg):
    print(f'FAIL: {msg}', file=sys.stderr)
    sys.exit(2)


def sha256(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def read_export(path):
    if not os.path.isfile(path):
        raise Fail(f'file not found: {path}')
    raw = open(path, 'rb').read()
    for enc in ('utf-8-sig', 'utf-16', 'latin-1'):
        try:
            text = raw.decode(enc)
            if '\t' in text:
                break
        except UnicodeError:
            continue
    else:
        raise Fail(f'{path}: could not decode as text')
    lines = text.replace('\r\n', '\n').replace('\r', '\n').split('\n')
    rows = [ln.split('\t') for ln in lines]
    hi = None
    for i, r in enumerate(rows[:20]):
        cells = [c.strip().strip('"').lower() for c in r]
        if 'deaths' in cells and any(c.startswith('age adjusted rate') for c in cells):
            hi = i
            break
    if hi is None:
        raise Fail(f'{path}: no header row with "Deaths" and "Age Adjusted Rate" found in the first 20 lines')
    header = [c.strip().strip('"') for c in rows[hi]]
    data, footer = [], []
    in_footer = False
    for j in range(hi + 1, len(rows)):
        r = rows[j]
        first = r[0].strip().strip('"') if r else ''
        joined = '\t'.join(r)
        if not in_footer and (first.startswith('---') or first.lower().startswith('dataset') or first.lower().startswith('query parameters')
                              or (len([c for c in r if c.strip()]) <= 1 and j > hi + 1 and any(x.strip() for x in r) is False and j < len(rows) - 1
                                  and any(rows[k][0].strip().strip('"').lower().startswith(('---', 'dataset', 'query parameters')) for k in range(j, len(rows))))):
            in_footer = True
        if in_footer:
            footer.append(joined.strip().strip('"'))
        elif any(c.strip() for c in r) and not first.lower().startswith('total'):
            data.append((j + 1, r))  # 1-based line number in the file
    return header, data, '\n'.join(footer)


def col(header, *patterns, exclude=()):
    for k, h in enumerate(header):
        hl = h.lower()
        if all(re.search(p, hl) for p in patterns) and not any(re.search(e, hl) for e in exclude):
            return k
    return None


def num(s):
    s = s.strip().strip('"').replace(',', '')
    try:
        return float(s)
    except ValueError:
        return None


def check_footer(path, footer):
    if not footer.strip():
        raise Fail(f'{path}: query-parameter footer missing; save the export with its footer intact')
    f = footer.lower()
    probs = []
    if '2019' not in f or '2023' not in f:
        probs.append('years 2019 and 2023 not both found')
    if not re.search(r'c00', f) or not re.search(r'c14', f):
        probs.append('ICD-10 C00-C14 not found')
    if '2000' not in f:
        probs.append('2000 US standard population not found')
    if 'single race' not in f and 'race' not in f:
        probs.append('race selection not found')
    if probs:
        raise Fail(f'{path}: footer check failed: ' + '; '.join(probs))


def race_of(race, hisp):
    r, h = race.lower(), hisp.lower()
    nh = 'not hispanic' in h or 'non-hispanic' in h or 'non hispanic' in h
    if not nh:
        return None
    if r.startswith('black'):
        return 'B'
    if r.startswith('white'):
        return 'W'
    return None


def parse(path, by_state, allow_unreliable):
    header, data, footer = read_export(path)
    check_footer(path, footer)
    c_state = col(header, r'^state$', exclude=('code',)) if by_state else None
    if by_state and c_state is None:
        c_state = col(header, r'state', exclude=('code',))
    c_race = col(header, r'race', exclude=('code',))
    c_hisp = col(header, r'hispanic', exclude=('code',))
    c_deaths = col(header, r'^deaths$')
    c_pop = col(header, r'^population$')
    c_rate = col(header, r'^age adjusted rate$', exclude=('standard', 'lower', 'upper', 'confidence'))
    if c_rate is None:
        c_rate = col(header, r'age adjusted rate', exclude=('standard', 'lower', 'upper', 'confidence', 'error'))
    c_se = col(header, r'age adjusted rate', r'(standard error|std)')
    c_lo = col(header, r'age adjusted rate', r'lower')
    c_hi = col(header, r'age adjusted rate', r'upper')
    missing = [n for n, c in [('race', c_race), ('Hispanic origin', c_hisp), ('Deaths', c_deaths),
                              ('Age Adjusted Rate', c_rate)] if c is None]
    if by_state and c_state is None:
        missing.append('State')
    if missing:
        raise Fail(f'{path}: required columns not found: {missing}; header = {header}')
    if c_se is None and (c_lo is None or c_hi is None):
        raise Fail(f'{path}: neither "Age Adjusted Rate Standard Error" nor WONDER 95% CI columns exported; '
                   're-export with the standard error (or CI) option. CIs will not be approximated from deaths.')
    out = {}
    for lineno, r in data:
        get = lambda c: r[c] if c is not None and c < len(r) else ''
        race = race_of(get(c_race), get(c_hisp))
        if race is None:
            continue
        if by_state:
            st = get(c_state).strip().strip('"')
            if st not in STATES:
                if st == '' or st.lower() == 'total':
                    continue
                raise Fail(f'{path} line {lineno}: unexpected state "{st}" (expected {list(STATES)})')
            area = STATES[st]
        else:
            area = 'AREA'
        key = (area, race)
        if key in out:
            raise Fail(f'{path} line {lineno}: duplicate row for {key}')
        cells = {n: get(c).strip().strip('"') for n, c in [('Deaths', c_deaths), ('Population', c_pop), ('Age Adjusted Rate', c_rate),
                                                         ('SE', c_se), ('CI lower', c_lo), ('CI upper', c_hi)] if c is not None}
        for n in ('Deaths', 'Age Adjusted Rate') + (('Population',) if c_pop is not None else ()):
            v = cells.get(n, '')
            if num(v) is None:
                raise Fail(f'{path} line {lineno}: {area} {race}: {n} is "{v}" (suppressed, missing or non-numeric). '
                           'Not imputed; fix the query or report the cell as unavailable.')
        flagtext = ' '.join(cells.values()).lower()
        deaths = num(cells['Deaths'])
        if 'unreliable' in flagtext and not allow_unreliable:
            raise Fail(f'{path} line {lineno}: {area} {race}: rate flagged Unreliable')
        if deaths < 11:
            raise Fail(f'{path} line {lineno}: {area} {race}: deaths < 11 (project rule); not usable')
        if deaths < 20 and not allow_unreliable:
            raise Fail(f'{path} line {lineno}: {area} {race}: deaths = {deaths:.0f} (<20, unreliable)')
        rec = dict(line=lineno, deaths=deaths, pop=num(cells.get('Population', '')) if c_pop is not None else None,
                   rate=num(cells['Age Adjusted Rate']), se=num(cells.get('SE', '')) if c_se is not None else None,
                   lo=num(cells.get('CI lower', '')) if c_lo is not None else None,
                   hi=num(cells.get('CI upper', '')) if c_hi is not None else None, src=f'{path}:{lineno}')
        if rec['se'] is None and (rec['lo'] is None or rec['hi'] is None):
            raise Fail(f'{path} line {lineno}: {area} {race}: standard error / CI missing')
        out[key] = rec
    need = [(a, g) for a in (list(STATES.values()) if by_state else ['AREA']) for g in 'BW']
    miss = [k for k in need if k not in out]
    if miss:
        raise Fail(f'{path}: missing Black/White non-Hispanic rows for {miss}')
    return out


def gamma_ci(rate, se):
    """Fay-Feuer gamma interval from the age-adjusted rate and its standard error. The Tiwari et al. 2006
    modification needs the largest age-specific weight, which WONDER does not export, so it is not applied."""
    v = se ** 2
    lo = v / (2 * rate) * chi2.ppf(0.025, 2 * rate * rate / v)
    hi = v / (2 * rate) * chi2.ppf(0.975, 2 * rate * rate / v + 2)
    return lo, hi


def rate_ci(rec):
    if rec['se'] is not None:
        lo, hi = gamma_ci(rec['rate'], rec['se'])
        return lo, hi, 'gamma (Fay-Feuer) from exported SE; Tiwari modification not applied'
    return rec['lo'], rec['hi'], 'WONDER published 95% CI'


def logse(rec):
    if rec['se'] is not None:
        return rec['se'] / rec['rate'], 'SE'
    return (math.log(rec['hi']) - math.log(rec['lo'])) / (2 * Z), 'CI'


def rr(B, W):
    v = B['rate'] / W['rate']
    s = math.sqrt(logse(B)[0] ** 2 + logse(W)[0] ** 2)
    return v, s


def ci(v, s):
    return math.exp(math.log(v) - Z * s), math.exp(math.log(v) + Z * s)


def pval(v, s):
    return 2 * norm.sf(abs(math.log(v) / s))


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    adj = [0.0] * len(ps)
    run = 0.0
    for k, i in enumerate(order):
        run = max(run, min(1.0, (len(ps) - k) * ps[i]))
        adj[i] = run
    return adj


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--states', required=True, help='WONDER export grouped by state: MS, AL, AR, LA, TN')
    ap.add_argument('--us', required=True, help='WONDER export for the whole US')
    ap.add_argument('--us-ex-ms', help='WONDER export for the US excluding Mississippi')
    ap.add_argument('--outdir', default='processed')
    ap.add_argument('--report', default='reports/c04_wonder_output.md')
    ap.add_argument('--allow-unreliable', action='store_true', help='do not stop on Unreliable flags / deaths < 20 (deaths < 11 still stop)')
    a = ap.parse_args()
    try:
        S = parse(a.states, True, a.allow_unreliable)
        U = parse(a.us, False, a.allow_unreliable)
        X = parse(a.us_ex_ms, False, a.allow_unreliable) if a.us_ex_ms else None
    except Fail as e:
        die(str(e))
    R = []

    def add(i, q, v, lo=np.nan, hi=np.nan, p=np.nan, padj=np.nan, trace='', note=''):
        R.append(dict(id=i, quantity=q, value=v, ci_lo=lo, ci_hi=hi, p=p, p_holm=padj, inputs=trace, note=note))

    areas = {s: {g: S[(s, g)] for g in 'BW'} for s in STATES.values()}
    areas['US'] = {g: U[('AREA', g)] for g in 'BW'}
    if X:
        areas['US_ex_MS'] = {g: X[('AREA', g)] for g in 'BW'}
    rrs = {}
    for area, d in areas.items():
        for g, lab in (('B', 'Black NH'), ('W', 'White NH')):
            rec = d[g]
            lo, hi, how = rate_ci(rec)
            add(f'{area}_mort_{g}', f'{area} mortality, {lab}, age-adjusted per 100,000, 2019-2023 (WONDER); deaths {rec["deaths"]:.0f}',
                rec['rate'], lo, hi, trace=rec['src'], note=how)
        v, s = rr(d['B'], d['W'])
        rrs[area] = (v, s)
        lo, hi = ci(v, s)
        add(f'{area}_mort_RR', f'{area} Black/White mortality RR, 2019-2023', v, lo, hi, p=pval(v, s),
            trace=f'{d["B"]["src"]}; {d["W"]["src"]}', note='approximate (log-normal, delta method)')

    def ratio(comp, label):
        a_, sa = rrs['MS']
        b_, sb = rrs[comp]
        v = a_ / b_
        s = math.sqrt(sa ** 2 + sb ** 2)
        return v, s, pval(v, s)

    comps = (['US_ex_MS'] if X else []) + ['US']
    for comp in comps:
        v, s, p = ratio(comp, comp)
        lo, hi = ci(v, s)
        tag = 'PRIMARY' if comp == 'US_ex_MS' else ('PRIMARY (whole US; US-excluding-MS file not supplied)' if not X else 'secondary reference')
        note = 'approximate CI' + ('; MS is part of comparator (covariance ignored, conservative)' if comp == 'US' else '')
        add(f'ROR_{comp}', f'{tag}: MS/{comp} ratio of Black/White mortality RRs, 2019-2023', v, lo, hi, p=p, note=note,
            trace='see rows above')
    st = [ratio(c, c) for c in NEIGHBORS]
    adj = holm([x[2] for x in st])
    for c, (v, s, p), pa in zip(NEIGHBORS, st, adj):
        lo, hi = ci(v, s)
        add(f'ROR_{c}', f'Secondary: MS/{c} ratio of Black/White mortality RRs, 2019-2023', v, lo, hi, p=p, padj=pa,
            note='approximate CI; Holm across 4 states', trace='see rows above')

    os.makedirs(a.outdir, exist_ok=True)
    outcsv = os.path.join(a.outdir, 'wonder_mortality_2019_2023.csv')
    cols = ['id', 'quantity', 'value', 'ci_lo', 'ci_hi', 'p', 'p_holm', 'inputs', 'note']
    with open(outcsv, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=cols, lineterminator='\n')
        w.writeheader()
        for r in R:
            w.writerow({k: (f'{r[k]:.4f}' if isinstance(r[k], float) and not math.isnan(r[k]) else ('' if isinstance(r[k], float) else r[k])) for k in cols})
    L = ['# c04: WONDER 2019-2023 mortality (Paper 02 conference)', '',
         f'Run {datetime.now().astimezone().isoformat(timespec="seconds")}. Inputs (SHA-256):']
    for p in [a.states, a.us] + ([a.us_ex_ms] if a.us_ex_ms else []):
        L.append(f'- `{p}` {sha256(p)}')
    L += ['', '| Line | id | Quantity | Value | 95% CI | p | Holm p | Note |', '|---|---|---|---|---|---|---|---|']
    fmt = lambda x, n=3: '' if isinstance(x, float) and math.isnan(x) else (f'{x:.{n}f}' if isinstance(x, float) else str(x))
    for k, r in enumerate(R):
        c = '' if isinstance(r['ci_lo'], float) and math.isnan(r['ci_lo']) else f'{r["ci_lo"]:.3f}-{r["ci_hi"]:.3f}'
        L.append(f'| {k+2} | {r["id"]} | {r["quantity"]} | {r["value"]:.3f} | {c} | {fmt(r["p"], 4)} | {fmt(r["p_holm"], 4)} | {r["note"]} |')
    os.makedirs(os.path.dirname(a.report) or '.', exist_ok=True)
    open(a.report, 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
