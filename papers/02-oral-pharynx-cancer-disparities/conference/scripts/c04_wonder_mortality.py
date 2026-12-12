"""Paper 02 conference: common-period 2019-2023 mortality from CDC WONDER tab-delimited exports.

Usage:
  python scripts/c04_wonder_mortality.py --states q1_states_precise.txt --us q2_us_precise.txt \
      --us-ex-ms q3_us_excl_ms_precise.txt [--outdir processed] [--report reports/c04_wonder_output.md] \
      [--check-states q1_states.txt --check-us q2_us.txt --check-us-ex-ms q3_us_excl_ms.txt] [--allow-unreliable]

Inputs are standard CDC WONDER "Underlying Cause of Death" exports (tab-delimited text, query footer intact),
grouped by Single Race 6 (and by State for --states), Hispanic origin Not Hispanic or Latino (read from the
footer when there is no Hispanic column). Columns are found by name, so order and extra columns do not matter.
Rows for other states and for races other than Black or White are ignored; the 4 neighbors, MS and the US
files are checked strictly.

Fails loudly (exit 2, nothing written) if, for any Black or White row used:
  Deaths or Age Adjusted Rate is Suppressed, Missing, Not Available or non-numeric; the standard error and
  both CI limits are missing; the row is flagged Unreliable or has Deaths < 20 (unless --allow-unreliable);
  Deaths < 11 (never usable); a row is missing or duplicated; the footer lacks 2019-2023, ICD-10 C00-C14,
  the 2000 US standard population, or Not Hispanic or Latino; the US-excluding-MS footer lists Mississippi;
  MS + US-excluding-MS deaths differ from US deaths. Population and Crude Rate may be "Not Available"
  (multi-state selections); they are not used. Nothing is imputed or back-calculated.

--check-* files (a separate 1-decimal pull) must agree on deaths exactly and on rounded rates and CIs.

Estimates: rate ratios use the exported age-adjusted rate and standard error (SE of log RR =
sqrt((se_B/r_B)^2 + (se_W/r_W)^2)); ratios of RRs add the variances (log-normal, delta method; labeled
approximate). The CI derived from WONDER's own gamma CI widths is computed as a check. MS is part of the US,
so the MS/US CI ignores that dependence (conservative); MS vs US excluding MS uses independent populations.
Holm over the 4 MS-vs-neighbor tests. "Bonferroni-20" is min(1, 20 x p), the multiplier used in the earlier
Phase 1 analysis of 20 tests, applied to these p-values for transparency.
"""
import argparse, csv, hashlib, math, os, re, sys
from datetime import datetime
import numpy as np
from scipy.stats import norm

Z = norm.ppf(0.975)
STATES = {'Mississippi': 'MS', 'Alabama': 'AL', 'Arkansas': 'AR', 'Louisiana': 'LA', 'Tennessee': 'TN'}
NEIGHBORS = ['AL', 'AR', 'LA', 'TN']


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
        raise Fail(f'{path}: could not decode as tab-delimited text')
    rows = [ln.split('\t') for ln in text.replace('\r\n', '\n').replace('\r', '\n').split('\n')]
    hi = None
    for i, r in enumerate(rows[:20]):
        cells = [c.strip().strip('"').lower() for c in r]
        if 'deaths' in cells and any(c.startswith('age adjusted rate') for c in cells):
            hi = i
            break
    if hi is None:
        raise Fail(f'{path}: no header row with "Deaths" and "Age Adjusted Rate" in the first 20 lines')
    header = [c.strip().strip('"') for c in rows[hi]]
    data, footer, in_footer = [], [], False
    for j in range(hi + 1, len(rows)):
        r = rows[j]
        first = r[0].strip().strip('"') if r else ''
        if first.startswith('---'):
            in_footer = True
        if in_footer:
            footer.append('\t'.join(r).strip())
        elif any(c.strip() for c in r):
            data.append((j + 1, r))
    return header, data, '\n'.join(footer)


def col(header, *patterns, exclude=()):
    for k, h in enumerate(header):
        hl = h.lower()
        if all(re.search(p, hl) for p in patterns) and not any(re.search(e, hl) for e in exclude):
            return k
    return None


def num(s):
    try:
        return float(s.strip().strip('"').replace(',', ''))
    except ValueError:
        return None


def check_footer(path, footer, role):
    if not footer.strip():
        raise Fail(f'{path}: query-parameter footer missing; save the export with its footer intact')
    f = footer.lower()
    probs = []
    if not re.search(r'year/month:\s*2019;\s*2020;\s*2021;\s*2022;\s*2023"?\s*$', f, re.M):
        probs.append('Year/Month is not exactly 2019-2023')
    if 'c00' not in f or 'c14' not in f:
        probs.append('ICD-10 C00-C14 not found')
    if '2000 u.s. std' not in f:
        probs.append('2000 US standard population not found')
    if 'hispanic origin: not hispanic or latino' not in f:
        probs.append('Hispanic origin is not "Not Hispanic or Latino"')
    m = re.search(r'^"?states:(.*?)(?=^"?(?:year/month|group by))', footer, re.I | re.S | re.M)
    states_line = m.group(1) if m else ''
    if role == 'us_ex_ms' and 'mississippi' in states_line.lower():
        probs.append('footer state list includes Mississippi')
    if role == 'us_ex_ms' and 'mississippi' not in states_line.lower() and not states_line.strip():
        probs.append('no state list; cannot confirm Mississippi is excluded')
    if role == 'us' and states_line.strip() and 'mississippi' not in states_line.lower():
        probs.append('footer state list excludes Mississippi')
    if probs:
        raise Fail(f'{path}: footer check failed: ' + '; '.join(probs))


def race_of(race):
    r = race.strip().strip('"').lower()
    return 'B' if r.startswith('black') else ('W' if r == 'white' else None)


def parse(path, role, allow_unreliable):
    """role: 'states', 'us' or 'us_ex_ms'. Returns {(area, race): record}."""
    by_state = role == 'states'
    header, data, footer = read_export(path)
    check_footer(path, footer, role)
    c_state = col(header, r'^state$')
    c_race = col(header, r'^single race', exclude=('code',)) or col(header, r'race', exclude=('code',))
    c_deaths = col(header, r'^deaths$')
    c_rate = col(header, r'^age adjusted rate$')
    c_se = col(header, r'^age adjusted rate standard error$')
    c_lo = col(header, r'^age adjusted rate lower')
    c_hi = col(header, r'^age adjusted rate upper')
    missing = [n for n, c in [('race', c_race), ('Deaths', c_deaths), ('Age Adjusted Rate', c_rate)] if c is None]
    if by_state and c_state is None:
        missing.append('State')
    if missing:
        raise Fail(f'{path}: required columns not found: {missing}; header = {header}')
    if c_se is None and (c_lo is None or c_hi is None):
        raise Fail(f'{path}: neither the age-adjusted standard error nor both 95% CI columns are exported. CIs will not be approximated.')
    out = {}
    for lineno, r in data:
        get = lambda c: r[c].strip().strip('"') if c is not None and c < len(r) else ''
        race = race_of(get(c_race))
        if race is None:
            continue
        if by_state:
            st = get(c_state)
            if st not in STATES:
                continue
            area = STATES[st]
        else:
            area = 'AREA'
        key = (area, race)
        if key in out:
            raise Fail(f'{path} line {lineno}: duplicate row for {key}')
        cells = {'Deaths': get(c_deaths), 'Age Adjusted Rate': get(c_rate)}
        for n, c in (('SE', c_se), ('CI lower', c_lo), ('CI upper', c_hi)):
            if c is not None:
                cells[n] = get(c)
        for n in ('Deaths', 'Age Adjusted Rate'):
            if num(cells[n]) is None:
                raise Fail(f'{path} line {lineno}: {area} {race}: {n} is "{cells[n]}" (suppressed, missing or non-numeric). Not imputed.')
        deaths = num(cells['Deaths'])
        if re.search('unreliable', ' '.join(r).lower()) and not allow_unreliable:
            raise Fail(f'{path} line {lineno}: {area} {race}: flagged Unreliable')
        if deaths < 11:
            raise Fail(f'{path} line {lineno}: {area} {race}: deaths < 11; not usable')
        if deaths < 20 and not allow_unreliable:
            raise Fail(f'{path} line {lineno}: {area} {race}: deaths = {deaths:.0f} (<20, unreliable)')
        rec = dict(deaths=deaths, rate=num(cells['Age Adjusted Rate']), se=num(cells.get('SE', '')),
                   lo=num(cells.get('CI lower', '')), hi=num(cells.get('CI upper', '')), line=lineno, src=f'{path}:{lineno}')
        if rec['se'] is None and (rec['lo'] is None or rec['hi'] is None):
            raise Fail(f'{path} line {lineno}: {area} {race}: standard error and CI both missing or non-numeric')
        out[key] = rec
    need = [(a, g) for a in (list(STATES.values()) if by_state else ['AREA']) for g in 'BW']
    miss = [k for k in need if k not in out]
    if miss:
        raise Fail(f'{path}: missing usable Black/White rows for {miss}')
    return out


def logse_se(rec):
    return rec['se'] / rec['rate']


def logse_ci(rec):
    return (math.log(rec['hi']) - math.log(rec['lo'])) / (2 * Z)


def rr(B, W, f=logse_se):
    return B['rate'] / W['rate'], math.sqrt(f(B) ** 2 + f(W) ** 2)


def ci(v, s):
    return math.exp(math.log(v) - Z * s), math.exp(math.log(v) + Z * s)


def pval(v, s):
    return 2 * norm.sf(abs(math.log(v) / s))


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    adj, run = [0.0] * len(ps), 0.0
    for k, i in enumerate(order):
        run = max(run, min(1.0, (len(ps) - k) * ps[i]))
        adj[i] = run
    return adj


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--states', required=True)
    ap.add_argument('--us', required=True)
    ap.add_argument('--us-ex-ms', required=True)
    ap.add_argument('--check-states')
    ap.add_argument('--check-us')
    ap.add_argument('--check-us-ex-ms')
    ap.add_argument('--outdir', default='processed')
    ap.add_argument('--report', default='reports/c04_wonder_output.md')
    ap.add_argument('--allow-unreliable', action='store_true')
    a = ap.parse_args()
    try:
        S = parse(a.states, 'states', a.allow_unreliable)
        U = parse(a.us, 'us', a.allow_unreliable)
        X = parse(a.us_ex_ms, 'us_ex_ms', a.allow_unreliable)
        for g in 'BW':
            if S[('MS', g)]['deaths'] + X[('AREA', g)]['deaths'] != U[('AREA', g)]['deaths']:
                raise Fail(f'deaths do not add up for {g}: MS {S[("MS", g)]["deaths"]:.0f} + US-ex-MS {X[("AREA", g)]["deaths"]:.0f} != US {U[("AREA", g)]["deaths"]:.0f}')
        checks = []
        for role, main_d, chk in (('states', S, a.check_states), ('us', U, a.check_us), ('us_ex_ms', X, a.check_us_ex_ms)):
            if not chk:
                continue
            C = parse(chk, role, a.allow_unreliable)
            for k, m in main_d.items():
                c = C[k]
                bad = []
                if c['deaths'] != m['deaths']:
                    bad.append(f'deaths {c["deaths"]:.0f} vs {m["deaths"]:.0f}')
                for f in ('rate', 'lo', 'hi'):
                    if c[f] is not None and m[f] is not None and round(m[f] + 1e-12, 1) != round(c[f], 1):
                        bad.append(f'{f} {c[f]} vs {m[f]:.9f}')
                if bad:
                    raise Fail(f'cross-check {chk} vs main file, {k}: ' + '; '.join(bad))
                checks.append((chk, k, 'deaths and 1-decimal rate/CI agree', c['src'], m['src']))
    except Fail as e:
        die(str(e))

    R = []

    def add(i, q, v, lo=float('nan'), hi=float('nan'), p=float('nan'), padj=float('nan'), pb=float('nan'), trace='', note=''):
        R.append(dict(id=i, quantity=q, value=v, ci_lo=lo, ci_hi=hi, p=p, p_holm=padj, p_bonf20=pb, inputs=trace, note=note))

    areas = {s: {g: S[(s, g)] for g in 'BW'} for s in STATES.values()}
    areas['US'] = {g: U[('AREA', g)] for g in 'BW'}
    areas['US_ex_MS'] = {g: X[('AREA', g)] for g in 'BW'}
    rrs, rrs_ci = {}, {}
    for area, d in areas.items():
        for g, lab in (('B', 'Black NH'), ('W', 'White NH')):
            r = d[g]
            add(f'{area}_mort_{g}', f'{area} mortality, {lab}, age-adjusted per 100,000, 2019-2023 (WONDER); deaths {r["deaths"]:.0f}',
                r['rate'], r['lo'], r['hi'], trace=r['src'], note='WONDER age-adjusted rate and published 95% CI')
        tr = f'{d["B"]["src"]}; {d["W"]["src"]}'
        v, s = rr(d['B'], d['W'])
        rrs[area] = (v, s)
        rrs_ci[area] = rr(d['B'], d['W'], logse_ci)
        lo, hi = ci(v, s)
        add(f'{area}_mort_RR', f'{area} Black/White mortality RR, 2019-2023', v, lo, hi, p=pval(v, s), trace=tr,
            note='approximate (log-normal, delta method from exported SEs)')

    def ratio(comp, f=0):
        a_, sa = (rrs if f == 0 else rrs_ci)['MS']
        b_, sb = (rrs if f == 0 else rrs_ci)[comp]
        v, s = a_ / b_, math.sqrt(sa ** 2 + sb ** 2)
        return v, s, pval(v, s)

    for comp, tag, note in (('US_ex_MS', 'PRIMARY', 'approximate CI; independent populations'),
                            ('US', 'Sensitivity (all US)', 'approximate CI; MS is part of the US, dependence ignored, conservative')):
        v, s, p = ratio(comp)
        lo, hi = ci(v, s)
        v2, s2, _ = ratio(comp, 1)
        lo2, hi2 = ci(v2, s2)
        add(f'ROR_{comp}', f'{tag}: MS/{comp} ratio of Black/White mortality RRs, 2019-2023', v, lo, hi, p=p, pb=min(1.0, 20 * p), note=note,
            trace='MS_mort_RR and ' + f'{comp}_mort_RR rows')
        add(f'ROR_{comp}_ciwidth', f'Check: same ratio using SEs implied by WONDER CI widths', v2, lo2, hi2, p=pval(v2, s2),
            note='check only', trace='same inputs')
    st = [ratio(c) for c in NEIGHBORS]
    adj = holm([x[2] for x in st])
    for c, (v, s, p), pa in zip(NEIGHBORS, st, adj):
        lo, hi = ci(v, s)
        add(f'ROR_{c}', f'Secondary: MS/{c} ratio of Black/White mortality RRs, 2019-2023', v, lo, hi, p=p, padj=pa, pb=min(1.0, 20 * p),
            note='approximate CI; Holm across 4 states; Bonferroni-20 = min(1, 20p)', trace=f'MS_mort_RR and {c}_mort_RR rows')

    os.makedirs(a.outdir, exist_ok=True)
    cols = ['id', 'quantity', 'value', 'ci_lo', 'ci_hi', 'p', 'p_holm', 'p_bonf20', 'inputs', 'note']
    isnan = lambda x: isinstance(x, float) and math.isnan(x)
    with open(os.path.join(a.outdir, 'wonder_mortality_2019_2023.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=cols, lineterminator='\n')
        w.writeheader()
        for r in R:
            w.writerow({k: ('' if isnan(r[k]) else (f'{r[k]:.6f}' if isinstance(r[k], float) else r[k])) for k in cols})
    L = ['# c04: WONDER 2019-2023 mortality (Paper 02 conference)', '', f'Run {datetime.now().astimezone().isoformat(timespec="seconds")}. Inputs (SHA-256):']
    for p in [a.states, a.us, a.us_ex_ms]:
        L.append(f'- `{p}` {sha256(p)}')
    for p in [a.check_states, a.check_us, a.check_us_ex_ms]:
        if p:
            L.append(f'- check `{p}` {sha256(p)}')
    L += ['', f'Deaths add up: MS + US excluding MS = US for Black ({S[("MS","B")]["deaths"]:.0f} + {X[("AREA","B")]["deaths"]:.0f} = {U[("AREA","B")]["deaths"]:.0f}) and White ({S[("MS","W")]["deaths"]:.0f} + {X[("AREA","W")]["deaths"]:.0f} = {U[("AREA","W")]["deaths"]:.0f}).',
          f'Cross-check against the 1-decimal pull: {len(checks)} rows compared, all agree.' if checks else 'No cross-check files supplied.', '',
          '| Line | id | Quantity | Value | 95% CI | p | Holm p | Bonferroni-20 p | Note |', '|---|---|---|---|---|---|---|---|---|']
    fm = lambda x, n=4: '' if isnan(x) else f'{x:.{n}f}'
    for k, r in enumerate(R):
        c = '' if isnan(r['ci_lo']) else f'{r["ci_lo"]:.3f}-{r["ci_hi"]:.3f}'
        L.append(f'| {k+2} | {r["id"]} | {r["quantity"]} | {r["value"]:.4f} | {c} | {fm(r["p"])} | {fm(r["p_holm"])} | {fm(r["p_bonf20"])} | {r["note"]} |')
    os.makedirs(os.path.dirname(a.report) or '.', exist_ok=True)
    open(a.report, 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
