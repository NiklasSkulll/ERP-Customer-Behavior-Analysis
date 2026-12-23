#!/usr/bin/env python
# coding: utf-8

# # Phase 3 - Uncover and characterise changes
#
# ## 1 Purpose and context
#
# This notebook implements [FUUCCE Phase 3](docs/framework/fuucce_framework.md#phase-3---uncover-and-characterise-changes) and P3.01-P3.19 for **example data in the documented ERP schema**. It supports SQ1 and supplies candidate evidence for the taxonomy work in SQ2. The unit is a change event within a customer-currency history, not a permanent customer label.
#
# **Researcher-adopted design:** separate ORDERCOUNT and TOTALORDERNETVALUE comparisons; either qualifying dimension can trigger. AVGORDERNETVALUE is mandatory descriptive evidence and is not an independent trigger. Use adjacent six-month windows, monthly movement, local reference mean absolute deviation (AAD), magnitude and evidence gates, and bounded consolidation. Monetary values remain currency-specific. Combined changes are linked observations, not independent confirmations.
#
# **Data basis:** As documented in the [data description](docs/project/data_description.md#overview), these example data resemble ERP structures. Identifiers are consistently replaced and monetary amounts are randomized while preserving zeros, signs and missingness; monetary rankings and trends are not preserved. Findings describe the analysed example data and do not establish purchasing behaviour outside the transformed examples. Independently invented software fixtures and pilot scenarios remain distinct from these example data.
#
# **Research boundary:** no final taxonomy, automatic type assignment, final rule-based descriptions or final evaluation. The persisted ROLE=development identifies the subset of example-data customers available for method specification, calibration and case review; ROLE=evaluation identifies the separately reserved subset for later evaluation. These are evidence roles within the same example-data analysis. All exploratory, calibration and review outputs use the development subset. No analytical notebook execution is authorised for agents; the researcher manually runs this notebook.
#
# Meeting the operational criteria identifies a candidate, not hypothesis-test significance, a cause, churn, acquisition or realised revenue. Pure variance/rhythm/seasonality changes and average-only shifts may be missed.
#

# ## 2 Inputs and prerequisites
#
# Load the approved Phase 2 run `20261209T185626Z-c75173e1` with original Phase 1 run `20261208T224414Z-318f2659`. The declared interval is 2024-10-01 inclusive to 2026-10-01 exclusive. Input hashes, schemas, CSV/Parquet agreement, current artifact integrity, preparation source and unchanged evidence reservation are verified before exploration.
#
# | CONFIG.data_dir-relative input | Meaning / key |
# | --- | --- |
# | processed/001_customer_monthly_profiles.parquet | Eight canonical columns; CUSTOMER_ID, PERIODSTART, TRANSACTIONCURRENCY |
# | processed/phase2_quality/current/monthly_quality.parquet | Same monthly key; coverage, measure flags, B and unresolved contributions |
# | processed/phase2_quality/current/order_eligibility.parquet | SALESORDER; eligibility, reasons and evidence roles |
# | interim/001_order_header_data.parquet | Unique SALESORDER; exact header amounts and customer/date/currency |
# | interim/phase1_evidence/current/ | Original customer reservation; no resampling or rewriting |
#
# CSV/schema companions are verified, not regenerated. Phase 1/2 current run records and Phase 2 manifest live under CONFIG.output_dir. Missing or changed prerequisites stop before publication; archive is never an automatic fallback. Entire-population checks are restricted to structure/integrity; behavioural validation, summaries and review filter development first.
#
# **Upstream review provenance:** Some Phase 2 approval prose refers to `20261209T170718Z-e505bb02`, the earlier run inspected when accepting its rules. The canonical publication consumed here is `20261209T185626Z-c75173e1`, as identified by its run record and verified artifact fingerprints. The older narrative identifier is a historical review reference, not the current publication identifier. Phase 2 is left unchanged; current identity is never inferred from its review prose. Literature notes discussing products or algorithm comparisons do not extend the project plan or this phase's scope.
#
# **Preserved policy:** OR/A and OR/B included using stored amounts; C excluded. Unknown eligibility withholds complete affected measures. Missing eligible amounts preserve counts and withhold complete money. B semantics and extraction timestamp remain unknown. Covered zero-order months have zero count/total and undefined average. Industry is optional snapshot context. Phase 6 separately reports complete B exclusion.
#

# ## 3 Configuration
#
# Use the explicit example profile and the project Python kernel. In a private user-managed copy, deliberately change the discovery filename, configuration import and SOURCE_NOTEBOOK; do not use automatic environment switching.
#
# ### Parameter status and rationale
#
# The method and numerical settings below were **accepted on 2026-12-10** after the limited checks on the example data and separate invented pilot scenarios. Their rationale, case observations and researcher acceptance are recorded in Section 3. They are study-specific operational choices, not statistically established critical values, an empirical optimum or validated business materiality thresholds. The generated completion checklist evaluates the configured review and publication state; changes to data, methods or selected cases require the relevant checks and review again.
#
# | Parameter | Accepted setting | Rationale and limits |
# | --- | --- | --- |
# | Reference/comparison windows | 6 + 6 complete calendar months | Local support versus resolution; 3 + 3 checked on the method-development subset |
# | AAD multiplier | 2 | Retained operating point after checks at 1.5 and 2.5; no sigma/p-value meaning |
# | Absolute count difference | 0.50 orders/month | Three orders per six-month window; operational protection against tiny absolute differences |
# | Relative difference | 50% | Operational substantial-change requirement, applied at or above a valid positive reference floor |
# | Absolute money difference | 100 EUR/month; 100 GBP/month | Separate nominal operational bounds, 600 per six-month window; not FX-equivalent or business-validated |
# | Relative reference floors | 0.50 orders/month; 100 EUR/month or GBP/month | Below floor use absolute-only magnitude and mark ratios unstable; check selection effects |
# | Reference support | 3 active months; 3 count-orders / 6 money-orders | Conservative local support over half of six-month reference; adopted evidence minima, no precision guarantee |
# | Descriptive average relative floor | 1 EUR/order; 1 GBP/order | Separate units from monthly detection floors; below this, suppress relative average change |
# | Merge radius | 5 months around representative (window length minus one) | Allow the rolling-window footprint of one isolated step without unlimited chaining; close changes remain review-sensitive |
# | Follow-up | 3 complete months after comparison | Disjoint window contrast; no continuous duration inferred |
#
# No minimum orders are required in the subsequent window: a decline to genuine zero remains assessable. Zero/sparse references below support remain unassessable, with activation observations available through history review. Short-window sensitivity retains the same active-month minimum and therefore has stricter proportional support. Known blind spots and applicability restrictions must accompany findings.
#
# For valid positive references: candidate = evidence AND absolute difference > multiplier * reference AAD AND absolute difference >= absolute bound AND relative difference >= relative bound. At zero or negative references, or below the positive reference floor, percentage output is unavailable and magnitude uses the absolute bound. Constant adequately supported references have AAD zero without an artificial epsilon. Variability equality fails; magnitude equality passes.
#
# AAD is an established descriptive scale measure ([NIST](https://www.itl.nist.gov/div898/handbook/eda/section3/eda356.htm)); these detection gates are project-specific. Adjacent-window/peak principles follow [Truong et al., author version, section 5.2.1](https://arxiv.org/html/1801.00718v2). Pilot/scenario separation follows [Morris et al. (2019)](https://doi.org/10.1002/sim.8086). Six local observations do not establish stable long-run behaviour or remove seasonality.
#

# In[1]:


from pathlib import Path
import sys

cwd = Path.cwd()
for folder in (cwd, *cwd.parents):
    if (folder / "src" / "config" / "example.py").is_file():
        src_path = folder / "src"
        break
else:
    raise FileNotFoundError("src/config/example.py was not found from the working directory or its parents.")
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))
from config.example import CONFIG

repository_root = CONFIG.data_dir.parent.parent


# ### Definition-only helpers
#
# Tagged library cells contain imports and function definitions only. Software tests may extract these definitions and call them on invented fixtures. They never execute analytical orchestration cells. Arithmetic retains Decimal values; binary floats are used only for plotting. Authored source fingerprints exclude saved outputs and execution counters.
#

# In[2]:


import csv

import hashlib

import json

from decimal import Decimal, localcontext

from pathlib import Path

from tempfile import TemporaryDirectory

import shutil

import uuid

import pandas as pd

import pyarrow as pa

import pyarrow.csv as pacsv

import pyarrow.parquet as pq

import matplotlib.pyplot as plt

def default_detection_config():
    # Accepted study-specific settings; rationale and acceptance are recorded in Section 3.
    return dict(version='phase3-window-aad-v1', window_months=6,
                variability_multiplier=Decimal('2'), relative=Decimal('0.50'),
                count_absolute=Decimal('0.50'), money_absolute={'EUR': Decimal('100'), 'GBP': Decimal('100')},
                relative_floor={'ORDERCOUNT': Decimal('0.50'), 'EUR': Decimal('100'), 'GBP': Decimal('100')},
                average_relative_floor={'EUR': Decimal('1'), 'GBP': Decimal('1')},
                reference_active_months=3, reference_orders_count=3, reference_orders_money=6,
                merge_radius=5, followup_months=3, review_cases=12, max_cases_per_customer=2)

def exact_sum(values):
    with localcontext() as context:
        context.prec = 76
        return sum((Decimal(v) for v in values), Decimal(0))

def divide(value, denominator):
    if denominator == 0:
        return None
    with localcontext() as context:
        context.prec = 50
        return Decimal(value) / Decimal(denominator)

def stable_id(prefix, material):
    encoded = json.dumps(material, sort_keys=True, default=str, ensure_ascii=False).encode()
    return prefix + hashlib.sha256(encoded).hexdigest()[:24]

def config_id(config):
    return stable_id('cfg-', config)

def validate_config(config):
    for key in ('window_months', 'reference_active_months', 'reference_orders_count',
                'reference_orders_money', 'followup_months', 'review_cases', 'max_cases_per_customer'):
        if type(config[key]) is not int or config[key] < 1:
            raise ValueError('Positive integer parameter required: ' + key)
    if config['window_months'] < 3 or config['reference_active_months'] > config['window_months']:
        raise ValueError('Invalid reference window/support')
    if type(config['merge_radius']) is not int or not 0 <= config['merge_radius'] < config['window_months']:
        raise ValueError('Invalid bounded merge radius')
    values = [config['variability_multiplier'], config['relative'], config['count_absolute'],
              *config['money_absolute'].values(), *config['relative_floor'].values(), *config['average_relative_floor'].values()]
    if any(not isinstance(v, Decimal) or not v.is_finite() or v <= 0 for v in values):
        raise ValueError('Finite positive Decimal thresholds required')

def prepare_development(profiles, quality, manifest, start, end):
    key = ['CUSTOMER_ID', 'PERIODSTART', 'TRANSACTIONCURRENCY']
    if manifest.CUSTOMER_ID.isna().any() or not manifest.CUSTOMER_ID.is_unique:
        raise ValueError('Evidence customer keys must be unique and nonmissing')
    if any(not isinstance(v, str) or not v for v in manifest.CUSTOMER_ID):
        raise ValueError('Original evidence IDs must be strings')
    if manifest.ROLE.isna().any() or not set(manifest.ROLE).issubset({'development', 'evaluation'}):
        raise ValueError('Invalid evidence roles')
    for frame in (profiles, quality):
        if not set(key).issubset(frame) or frame[key].isna().any().any() or frame.duplicated(key).any():
            raise ValueError('Invalid or duplicate monthly keys')
        if any(not isinstance(v, str) or not v for v in frame.CUSTOMER_ID):
            raise ValueError('Original profile IDs must be strings')
    left = pd.MultiIndex.from_frame(profiles[key])
    right = pd.MultiIndex.from_frame(quality[key])
    if set(left) != set(right):
        raise ValueError('Profile/quality keys differ')
    roles = manifest[['CUSTOMER_ID', 'ROLE']].astype('string')
    if not set(profiles.CUSTOMER_ID).issubset(set(roles.CUSTOMER_ID)):
        raise ValueError('Profile customer missing from persisted reservation')
    # Membership and structural keys first; filter before behavioural checks/summaries.
    ids = set(roles.loc[roles.ROLE.eq('development'), 'CUSTOMER_ID'])
    p = profiles.loc[profiles.CUSTOMER_ID.isin(ids)].copy()
    q = quality.loc[quality.CUSTOMER_ID.isin(ids)].copy()
    for frame in (p, q):
        frame['CUSTOMER_ID'] = frame.CUSTOMER_ID.astype('string')
        frame['TRANSACTIONCURRENCY'] = frame.TRANSACTIONCURRENCY.astype('string')
        frame['PERIODSTART'] = pd.to_datetime(frame.PERIODSTART).astype('datetime64[ns]')
    if 'ROLE' in q:
        if not q.ROLE.eq('development').all():
            raise ValueError('Quality/evidence development role mismatch')
        q = q.drop(columns='ROLE')
    result = p.merge(q, on=key, validate='one_to_one').merge(roles, on='CUSTOMER_ID', validate='many_to_one')
    expected = set(pd.date_range(start, end, freq='MS', inclusive='left'))
    for _, group in result.groupby(['CUSTOMER_ID', 'TRANSACTIONCURRENCY'], sort=True):
        if len(group) != len(expected) or set(group.PERIODSTART) != expected:
            raise ValueError('Development history must retain the complete monthly grid; missing months are not skipped')
    for row in result.itertuples():
        if row.COVERAGE not in {'covered', 'unknown', 'uncovered', 'incomplete'}:
            raise ValueError('Unrecognised coverage declaration')
        if pd.isna(row.COUNT_ASSESSABLE) or pd.isna(row.MONEY_ASSESSABLE):
            raise ValueError('Quality assessability flags must be explicit')
        count, total, avg = row.ORDERCOUNT, row.TOTALORDERNETVALUE, row.AVGORDERNETVALUE
        if bool(row.COUNT_ASSESSABLE) != bool(pd.notna(count)):
            raise ValueError('Count availability differs from quality')
        if bool(row.MONEY_ASSESSABLE) != bool(pd.notna(total)):
            raise ValueError('Money availability differs from quality')
        if row.COVERAGE != 'covered' and (pd.notna(count) or pd.notna(total)):
            raise ValueError('Unknown coverage cannot carry complete measures')
        if row.UNRESOLVED_ORDERCOUNT and (pd.notna(count) or pd.notna(total)):
            raise ValueError('Unresolved eligibility cannot carry complete measures')
        if pd.notna(count) and (count < 0 or int(count) != count):
            raise ValueError('Counts must be nonnegative integers')
        if pd.notna(total) and (not isinstance(total, Decimal) or not total.is_finite()):
            raise ValueError('Money must retain finite Decimal precision')
        if pd.notna(count) and count == 0 and pd.notna(total) and total != 0:
            raise ValueError('Zero count must have zero complete total')
        expected_avg = divide(total, int(count)) if pd.notna(total) and pd.notna(count) and count > 0 else None
        if expected_avg is None:
            if pd.notna(avg):
                raise ValueError('Undefined average must remain missing')
        elif pd.isna(avg) or not isinstance(avg, Decimal) or avg != expected_avg:
            raise ValueError('Average formula/precision differs from total/count')
    return result.sort_values(key).reset_index(drop=True)

def window_summary(group):
    covered = group.COVERAGE.eq('covered').all()
    count_ok = covered and group.COUNT_ASSESSABLE.eq(True).all() and group.ORDERCOUNT.notna().all()
    money_ok = count_ok and group.MONEY_ASSESSABLE.eq(True).all() and group.TOTALORDERNETVALUE.notna().all()
    count = int(group.ORDERCOUNT.sum()) if count_ok else None
    total = exact_sum(group.TOTALORDERNETVALUE) if money_ok else None
    return dict(count=count, total=total, average=divide(total, count) if total is not None and count else None,
                active=int(group.ORDERCOUNT.gt(0).fillna(False).sum()),
                count_ok=bool(count_ok), money_ok=bool(money_ok),
                b_count=int(group.B_ORDERCOUNT.sum()), unresolved=int(group.UNRESOLVED_ORDERCOUNT.sum()),
                b_total=exact_sum(group.B_RECORDED_TOTAL) if group.B_RECORDED_TOTAL.notna().all() else None,
                restrictions='; '.join(sorted(set(str(v) for v in group.RESTRICTION.dropna() if v and v != 'None'))))

def comparison_columns():
    return ['DETECTION_ID', 'CONFIG_ID', 'CUSTOMER_ID', 'TRANSACTIONCURRENCY', 'METRIC', 'UNIT',
            'REFERENCE_START', 'BOUNDARY', 'COMPARISON_END', 'REFERENCE_MONTHS', 'COMPARISON_MONTHS',
            'REFERENCE_ORDERS', 'COMPARISON_ORDERS', 'REFERENCE_ACTIVE_MONTHS', 'COMPARISON_ACTIVE_MONTHS',
            'REFERENCE_TOTAL', 'COMPARISON_TOTAL', 'REFERENCE_AVERAGE', 'COMPARISON_AVERAGE',
            'REFERENCE_MEAN', 'COMPARISON_MEAN', 'REFERENCE_AAD', 'REFERENCE_ABSOLUTE_DEVIATION_NUMERATOR', 'ABSOLUTE_CHANGE', 'RELATIVE_CHANGE',
            'RELATIVE_STATUS', 'DIRECTION', 'ABSOLUTE_THRESHOLD', 'RELATIVE_THRESHOLD', 'VARIABILITY_MULTIPLIER',
            'EVIDENCE_MET', 'VARIABILITY_MET', 'MAGNITUDE_MET', 'STATUS', 'REASON', 'B_ORDERS',
            'B_RECORDED_TOTAL', 'UNRESOLVED_ORDERS', 'QUALITY_RESTRICTION']


# In[3]:


def compare_history(group, config):
    validate_config(config)
    if not group.ROLE.eq('development').all():
        raise ValueError('Detection accepts development histories only')
    if len(group[['CUSTOMER_ID', 'TRANSACTIONCURRENCY']].drop_duplicates()) != 1:
        raise ValueError('One customer-currency history is required')
    group = group.sort_values('PERIODSTART').reset_index(drop=True)
    if group.PERIODSTART.duplicated().any() or list(group.PERIODSTART) != list(pd.date_range(group.PERIODSTART.min(), periods=len(group), freq='MS')):
        raise ValueError('Incomplete monthly grid')
    h, rows = config['window_months'], []
    customer, currency = str(group.CUSTOMER_ID.iloc[0]), str(group.TRANSACTIONCURRENCY.iloc[0])
    if currency not in config['money_absolute']:
        raise ValueError('No explicit monetary threshold for currency: ' + currency)
    for index in range(h, len(group) - h + 1):
        reference, comparison = group.iloc[index-h:index], group.iloc[index:index+h]
        ref, comp = window_summary(reference), window_summary(comparison)
        boundary = group.PERIODSTART.iloc[index]
        for metric in ('ORDERCOUNT', 'TOTALORDERNETVALUE'):
            money = metric == 'TOTALORDERNETVALUE'
            available = ref['money_ok'] and comp['money_ok'] if money else ref['count_ok'] and comp['count_ok']
            reasons = []
            if not available:
                reasons.append('incomplete_coverage_or_required_measure')
            if ref['active'] < config['reference_active_months']:
                reasons.append('insufficient_active_reference_months')
            minimum = config['reference_orders_money' if money else 'reference_orders_count']
            if ref['count'] is None or ref['count'] < minimum:
                reasons.append('insufficient_reference_orders')
            a = config['money_absolute'][currency] if money else config['count_absolute']
            floor = config['relative_floor'][currency if money else 'ORDERCOUNT']
            x, y = (ref['total'], comp['total']) if money else (ref['count'], comp['count'])
            before = divide(x, h) if x is not None else None
            after = divide(y, h) if y is not None else None
            aad = delta = relative = centered_numerator = None
            variability_met = magnitude_met = False
            ratio_status = 'unavailable'
            if available:
                with localcontext() as context:
                    context.prec = 50
                    centered_numerator = exact_sum(abs(Decimal(v)*h - Decimal(x)) for v in reference[metric])
                    aad = divide(centered_numerator, h*h)
                    difference_sum = Decimal(y)-Decimal(x)
                    delta = divide(difference_sum,h)
                    if before <= 0:
                        ratio_status = 'nonpositive_reference'
                    elif before < floor:
                        ratio_status = 'small_reference'
                    else:
                        relative = delta / before
                        ratio_status = 'defined'
                    # Cross multiplication avoids a rounded AAD changing exact threshold equality.
                    variability_met = abs(difference_sum)*h > config['variability_multiplier'] * centered_numerator
                    magnitude_met = abs(difference_sum) >= a*h and (relative is None or abs(difference_sum) >= config['relative']*Decimal(x))
            evidence = not reasons
            status = 'unassessable' if not evidence else ('detected' if variability_met and magnitude_met else 'no_detection')
            rows.append(dict(DETECTION_ID=stable_id('det-', [config_id(config), customer, currency, metric, boundary]),
                CONFIG_ID=config_id(config), CUSTOMER_ID=customer, TRANSACTIONCURRENCY=currency,
                METRIC=metric, UNIT='orders/month' if not money else currency+'/month',
                REFERENCE_START=reference.PERIODSTART.iloc[0], BOUNDARY=boundary,
                COMPARISON_END=boundary + pd.DateOffset(months=h), REFERENCE_MONTHS=h, COMPARISON_MONTHS=h,
                REFERENCE_ORDERS=ref['count'], COMPARISON_ORDERS=comp['count'],
                REFERENCE_ACTIVE_MONTHS=ref['active'], COMPARISON_ACTIVE_MONTHS=comp['active'],
                REFERENCE_TOTAL=ref['total'], COMPARISON_TOTAL=comp['total'],
                REFERENCE_AVERAGE=ref['average'], COMPARISON_AVERAGE=comp['average'],
                REFERENCE_MEAN=before, COMPARISON_MEAN=after, REFERENCE_AAD=aad,
                REFERENCE_ABSOLUTE_DEVIATION_NUMERATOR=centered_numerator,
                ABSOLUTE_CHANGE=delta, RELATIVE_CHANGE=relative, RELATIVE_STATUS=ratio_status,
                DIRECTION='unknown' if delta is None else ('increase' if delta>0 else 'decrease' if delta<0 else 'unchanged'),
                ABSOLUTE_THRESHOLD=a, RELATIVE_THRESHOLD=config['relative'], VARIABILITY_MULTIPLIER=config['variability_multiplier'],
                EVIDENCE_MET=evidence, VARIABILITY_MET=variability_met, MAGNITUDE_MET=magnitude_met,
                STATUS=status, REASON='; '.join(reasons) or 'criteria_met' if status=='detected' else '; '.join(reasons) or 'criteria_not_met',
                B_ORDERS=ref['b_count']+comp['b_count'], B_RECORDED_TOTAL=exact_sum([ref['b_total'],comp['b_total']]) if ref['b_total'] is not None and comp['b_total'] is not None else None,
                UNRESOLVED_ORDERS=ref['unresolved']+comp['unresolved'],
                QUALITY_RESTRICTION='; '.join(filter(None, [ref['restrictions'], comp['restrictions']]))))
    return pd.DataFrame(rows, columns=comparison_columns())

def month_distance(a, b):
    return (a.year-b.year)*12+a.month-b.month

def consolidate(comparisons, config):
    event_fields = ['EVENT_ID', 'CONFIG_ID', 'CUSTOMER_ID', 'TRANSACTIONCURRENCY', 'ANCHOR_DETECTION_ID',
                    'REFERENCE_START', 'BOUNDARY', 'COMPARISON_END', 'FIRST_BOUNDARY', 'LAST_BOUNDARY',
                    'METRICS', 'DIRECTIONS', 'RAW_DETECTIONS', 'REVIEW_STATUS', 'CONSOLIDATION_LIMITATION']
    events, links = [], []
    detected = comparisons.loc[comparisons.STATUS.eq('detected')].copy()
    for (customer, currency), history in detected.groupby(['CUSTOMER_ID', 'TRANSACTIONCURRENCY'], sort=True):
        pending = history.copy()
        while not pending.empty:
            # Count-first is a declared tie convention, not a cross-unit combined score.
            priority = pending.loc[pending.METRIC.eq('ORDERCOUNT')]
            if priority.empty:
                priority = pending
            anchor = priority.assign(_contrast=priority.ABSOLUTE_CHANGE.map(abs)).sort_values(
                ['_contrast', 'BOUNDARY', 'DETECTION_ID'], ascending=[False, True, True]).iloc[0]
            nearby = pending.loc[pending.BOUNDARY.map(lambda t: abs(month_distance(t, anchor.BOUNDARY)) <= config['merge_radius'])]
            directions = {anchor.METRIC: anchor.DIRECTION}
            for metric, candidates in nearby.groupby('METRIC', sort=True):
                if metric not in directions:
                    representative = candidates.assign(_contrast=candidates.ABSOLUTE_CHANGE.map(abs)).sort_values(
                        ['_contrast', 'BOUNDARY', 'DETECTION_ID'], ascending=[False, True, True]).iloc[0]
                    directions[metric] = representative.DIRECTION
            opposing = any(row.DIRECTION != directions[row.METRIC] for row in nearby.itertuples())
            chosen = []
            for row in nearby.sort_values(['BOUNDARY', 'METRIC']).itertuples():
                if row.METRIC in directions and directions[row.METRIC] != row.DIRECTION:
                    continue
                directions[row.METRIC] = row.DIRECTION
                chosen.append(row.DETECTION_ID)
            members = pending.loc[pending.DETECTION_ID.isin(chosen)]
            event_id = stable_id('evt-', [config_id(config), customer, currency, sorted(chosen)])
            events.append(dict(EVENT_ID=event_id, CONFIG_ID=config_id(config), CUSTOMER_ID=customer,
                TRANSACTIONCURRENCY=currency, ANCHOR_DETECTION_ID=anchor.DETECTION_ID,
                REFERENCE_START=anchor.REFERENCE_START, BOUNDARY=anchor.BOUNDARY, COMPARISON_END=anchor.COMPARISON_END,
                FIRST_BOUNDARY=members.BOUNDARY.min(), LAST_BOUNDARY=members.BOUNDARY.max(),
                METRICS=';'.join(sorted(directions)), DIRECTIONS=';'.join(k+':'+directions[k] for k in sorted(directions)),
                RAW_DETECTIONS=len(members), REVIEW_STATUS='unreviewed',
                CONSOLIDATION_LIMITATION=('Observed opposing directions nearby; review event separation' if opposing else 'Bounded operational grouping; nearby distinct changes may remain ambiguous')))
            links.extend(dict(EVENT_ID=event_id, DETECTION_ID=value) for value in chosen)
            pending = pending.loc[~pending.DETECTION_ID.isin(chosen)]
    return pd.DataFrame(events, columns=event_fields), pd.DataFrame(links, columns=['EVENT_ID', 'DETECTION_ID'])


# In[4]:


def feature_evidence(events, comparisons, development, config, links):
    with localcontext() as context:
        context.prec = 50
        fields = ['EVENT_ID', 'DETECTION_ID', 'CUSTOMER_ID', 'TRANSACTIONCURRENCY', 'METRIC', 'UNIT',
                  'REFERENCE_START','BOUNDARY','COMPARISON_END','REFERENCE_VALUE',
                  'COMPARISON_VALUE', 'ABSOLUTE_CHANGE', 'RELATIVE_CHANGE', 'RELATIVE_STATUS',
                  'ANCHOR_STATUS', 'FOLLOWUP_START', 'FOLLOWUP_END', 'FOLLOWUP_VALUE', 'FOLLOWUP_STATUS',
                  'FOLLOWUP_MONTHS', 'FOLLOWUP_REASON', 'FOLLOWUP_B_ORDERS', 'FOLLOWUP_QUALITY_RESTRICTION', 'B_ORDERS', 'QUALITY_RESTRICTION']
        rows = []
        for event in events.itertuples():
            pair = comparisons.loc[comparisons.CUSTOMER_ID.eq(event.CUSTOMER_ID) & comparisons.TRANSACTIONCURRENCY.eq(event.TRANSACTIONCURRENCY) & comparisons.BOUNDARY.eq(event.BOUNDARY)]
            history = development.loc[development.CUSTOMER_ID.eq(event.CUSTOMER_ID) & development.TRANSACTIONCURRENCY.eq(event.TRANSACTIONCURRENCY)]
            member_ids = set(links.loc[links.EVENT_ID.eq(event.EVENT_ID),'DETECTION_ID'])
            for metric in ('ORDERCOUNT', 'TOTALORDERNETVALUE', 'AVGORDERNETVALUE'):
                source = pair.loc[pair.METRIC.eq('ORDERCOUNT' if metric=='AVGORDERNETVALUE' else metric)].iloc[0]
                members = comparisons.loc[comparisons.DETECTION_ID.isin(member_ids) & comparisons.METRIC.eq(metric)]
                if not members.empty:
                    source = members.assign(_contrast=members.ABSOLUTE_CHANGE.map(abs)).sort_values(
                        ['_contrast','BOUNDARY','DETECTION_ID'],ascending=[False,True,True]).iloc[0]
                follow_end = source.COMPARISON_END + pd.DateOffset(months=config['followup_months'])
                follow = history.loc[history.PERIODSTART.ge(source.COMPARISON_END) & history.PERIODSTART.lt(follow_end)]
                follow_summary = window_summary(follow) if len(follow)==config['followup_months'] else None
                before = source.REFERENCE_AVERAGE if metric=='AVGORDERNETVALUE' else source.REFERENCE_MEAN
                after = source.COMPARISON_AVERAGE if metric=='AVGORDERNETVALUE' else source.COMPARISON_MEAN
                change = after-before if before is not None and after is not None else None
                floor = config['average_relative_floor'][event.TRANSACTIONCURRENCY] if metric=='AVGORDERNETVALUE' else config['relative_floor'].get(metric, config['relative_floor'][event.TRANSACTIONCURRENCY])
                relative = divide(change, before) if change is not None and before>0 and before>=floor else None
                ratio_status = 'defined' if relative is not None else 'unavailable_or_small_nonpositive_reference'
                value, follow_status = None, 'not_assessable'
                qualified = metric!='AVGORDERNETVALUE' and not members.empty and source.STATUS=='detected'
                follow_reason = 'descriptive_or_not_event_member_qualified' if not qualified else 'incomplete_followup_window_or_measure'
                if follow_summary is not None and qualified:
                    raw = follow_summary['count' if metric=='ORDERCOUNT' else 'total']
                    if raw is not None:
                        value = divide(raw, len(follow))
                        baseline_sum = Decimal(int(source.REFERENCE_ORDERS)) if metric=='ORDERCOUNT' else source.REFERENCE_TOTAL
                        ref_h, follow_h = int(source.REFERENCE_MONTHS),len(follow)
                        delta_numerator = Decimal(raw)*ref_h-baseline_sum*follow_h
                        variability = abs(delta_numerator)*ref_h > config['variability_multiplier']*source.REFERENCE_ABSOLUTE_DEVIATION_NUMERATOR*follow_h
                        magnitude = abs(delta_numerator)>=source.ABSOLUTE_THRESHOLD*ref_h*follow_h and (before<=0 or before<floor or abs(delta_numerator)>=config['relative']*baseline_sum*follow_h)
                        direction = delta_numerator>0 if source.DIRECTION=='increase' else delta_numerator<0
                        follow_reason = 'complete_disjoint_window; aggregate_contrast_only'
                        follow_status = 'supported_in_followup_window' if direction and variability and magnitude else 'not_supported_in_followup_window'
                rows.append(dict(EVENT_ID=event.EVENT_ID, DETECTION_ID=source.DETECTION_ID,
                    REFERENCE_START=source.REFERENCE_START,BOUNDARY=source.BOUNDARY,COMPARISON_END=source.COMPARISON_END, CUSTOMER_ID=event.CUSTOMER_ID, TRANSACTIONCURRENCY=event.TRANSACTIONCURRENCY,
                    METRIC=metric, UNIT=event.TRANSACTIONCURRENCY+'/order' if metric=='AVGORDERNETVALUE' else source.UNIT,
                    REFERENCE_VALUE=before, COMPARISON_VALUE=after, ABSOLUTE_CHANGE=change, RELATIVE_CHANGE=relative,
                    RELATIVE_STATUS=ratio_status, ANCHOR_STATUS=('descriptive_only' if metric=='AVGORDERNETVALUE' else
                        'detected_other_event' if source.STATUS=='detected' and not qualified else source.STATUS),
                    FOLLOWUP_START=source.COMPARISON_END, FOLLOWUP_END=follow_end, FOLLOWUP_VALUE=value,
                    FOLLOWUP_STATUS=follow_status, FOLLOWUP_MONTHS=len(follow),FOLLOWUP_REASON=follow_reason,
                    FOLLOWUP_B_ORDERS=follow_summary['b_count'] if follow_summary else None,
                    FOLLOWUP_QUALITY_RESTRICTION=follow_summary['restrictions'] if follow_summary else 'Follow-up incomplete at observation boundary', B_ORDERS=source.B_ORDERS,
                    QUALITY_RESTRICTION=source.QUALITY_RESTRICTION))
        return pd.DataFrame(rows, columns=fields)

def detect_changes(development, config):
    validate_config(config)
    frames = [compare_history(g, config) for _, g in development.groupby(['CUSTOMER_ID', 'TRANSACTIONCURRENCY'], sort=True)]
    comparisons = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(columns=comparison_columns())
    events, links = consolidate(comparisons, config)
    features = feature_evidence(events, comparisons, development, config, links)
    result = dict(comparisons=comparisons, events=events, event_links=links, feature_evidence=features)
    validate_results(result)
    return result

def validate_results(result):
    comparisons, events, links = result['comparisons'], result['events'], result['event_links']
    if not comparisons.DETECTION_ID.is_unique or not events.EVENT_ID.is_unique:
        raise ValueError('Nonunique comparison/event IDs')
    if not links.DETECTION_ID.is_unique or set(links.DETECTION_ID)!=set(comparisons.loc[comparisons.STATUS.eq('detected'), 'DETECTION_ID']):
        raise ValueError('Every qualifying detection must link to exactly one event')
    if not set(links.EVENT_ID).issubset(set(events.EVENT_ID)):
        raise ValueError('Invalid event link')
    if len(result['feature_evidence']) != 3*len(events):
        raise ValueError('Three descriptive feature records per event required')
    for event in events.itertuples():
        member_ids = set(links.loc[links.EVENT_ID.eq(event.EVENT_ID),'DETECTION_ID'])
        members = comparisons.loc[comparisons.DETECTION_ID.isin(member_ids)]
        if event.ANCHOR_DETECTION_ID not in member_ids:
            raise ValueError('Event anchor must be an original member detection')
        if not members.CUSTOMER_ID.eq(event.CUSTOMER_ID).all() or not members.TRANSACTIONCURRENCY.eq(event.TRANSACTIONCURRENCY).all():
            raise ValueError('Event link customer/currency scope mismatch')
        features = result['feature_evidence'].loc[result['feature_evidence'].EVENT_ID.eq(event.EVENT_ID)]
        if set(features.METRIC)!={'ORDERCOUNT','TOTALORDERNETVALUE','AVGORDERNETVALUE'} or len(features)!=3:
            raise ValueError('Feature metric coverage differs')
        if not features.CUSTOMER_ID.eq(event.CUSTOMER_ID).all() or not features.TRANSACTIONCURRENCY.eq(event.TRANSACTIONCURRENCY).all():
            raise ValueError('Feature event scope mismatch')

def select_cases(result, development, maximum, per_customer, orders=None):
    candidates = []
    for row in result['events'].sort_values(['BOUNDARY', 'EVENT_ID']).itertuples():
        candidates.append(dict(CUSTOMER_ID=row.CUSTOMER_ID, TRANSACTIONCURRENCY=row.TRANSACTIONCURRENCY,
            EVENT_ID=row.EVENT_ID, SELECTION_REASON='automatic:'+row.DIRECTIONS, SOURCE='automatic',
            SELECTION_GROUP='automatic_combined' if ';' in row.METRICS else 'automatic_count' if row.METRICS=='ORDERCOUNT' else 'automatic_money'))
    event_pairs = set(zip(result['events'].CUSTOMER_ID, result['events'].TRANSACTIONCURRENCY))
    for pair, group in development.groupby(['CUSTOMER_ID', 'TRANSACTIONCURRENCY'], sort=True):
        if pair not in event_pairs:
            status = result['comparisons'].loc[result['comparisons'].CUSTOMER_ID.eq(pair[0]) & result['comparisons'].TRANSACTIONCURRENCY.eq(pair[1]), 'STATUS']
            reason = 'insufficient_evidence' if len(status)==0 or status.eq('unassessable').all() else 'no_automatic_detection'
            candidates.append(dict(CUSTOMER_ID=pair[0], TRANSACTIONCURRENCY=pair[1], EVENT_ID=None, SELECTION_REASON=reason, SOURCE='history_review',SELECTION_GROUP=reason))
    # Case-selection strata are review prompts, never detector criteria or taxonomy labels.
    for item in candidates:
        history = development.loc[development.CUSTOMER_ID.eq(item['CUSTOMER_ID']) & development.TRANSACTIONCURRENCY.eq(item['TRANSACTIONCURRENCY'])]
        markers = []
        if history.B_ORDERCOUNT.sum(): markers.append('B_contribution')
        if not history.MONEY_ASSESSABLE.eq(True).all(): markers.append('money_restriction')
        if history.UNRESOLVED_ORDERCOUNT.sum(): markers.append('unresolved_eligibility')
        if item['EVENT_ID'] is not None:
            event = result['events'].loc[result['events'].EVENT_ID.eq(item['EVENT_ID'])].iloc[0]
            linked_ids = set(result['event_links'].loc[result['event_links'].EVENT_ID.eq(item['EVENT_ID']),'DETECTION_ID'])
            linked = result['comparisons'].loc[result['comparisons'].DETECTION_ID.isin(linked_ids)]
            if any(abs(v)>=1 for v in linked.RELATIVE_CHANGE.dropna()): markers.append('at_least_doubling_or_full_decline')
            if 'opposing' in event.CONSOLIDATION_LIMITATION: markers.append('opposing_nearby_detections')
            feature = result['feature_evidence'].loc[result['feature_evidence'].EVENT_ID.eq(item['EVENT_ID']) & result['feature_evidence'].METRIC.ne('AVGORDERNETVALUE')]
            if (feature.ANCHOR_STATUS.eq('detected') & feature.FOLLOWUP_STATUS.eq('not_assessable')).any(): markers.append('limited_followup')
        if orders is not None:
            eligible = orders.loc[orders.SOLDTOPARTY.eq(item['CUSTOMER_ID']) & orders.TRANSACTIONCURRENCY.eq(item['TRANSACTIONCURRENCY']) & orders.ELIGIBILITY.eq('eligible')]
            amounts = eligible.TOTALNETAMOUNT.dropna().map(abs)
            if len(amounts) and divide(max(amounts),exact_sum(amounts)) is not None and divide(max(amounts),exact_sum(amounts))>=Decimal('0.5'):
                markers.append('concentrated_order_values')
        if markers:
            item['SELECTION_REASON'] += ';'+ ';'.join(markers)
    # First cover broad evidence groups, then finer reasons, then remaining cases.
    # Lexical automatic reasons must not consume capacity before non-detection histories.
    candidates.sort(key=lambda r: (r['SELECTION_REASON'], stable_id('', [r['CUSTOMER_ID'], r['TRANSACTIONCURRENCY'], r['EVENT_ID']])))
    selected, counts, reasons, groups = [], {}, set(), set()
    for diversity_pass in ('group', 'reason', 'fill'):
        for item in candidates:
            identity = (item['CUSTOMER_ID'], item['TRANSACTIONCURRENCY'], item['EVENT_ID'])
            if any((r['CUSTOMER_ID'], r['TRANSACTIONCURRENCY'], r['EVENT_ID'])==identity for r in selected):
                continue
            if len(selected)>=maximum or counts.get(item['CUSTOMER_ID'],0)>=per_customer:
                continue
            if diversity_pass=='group' and item['SELECTION_GROUP'] in groups:
                continue
            if diversity_pass=='reason' and item['SELECTION_REASON'] in reasons:
                continue
            selected.append(item); reasons.add(item['SELECTION_REASON']); groups.add(item['SELECTION_GROUP'])
            counts[item['CUSTOMER_ID']] = counts.get(item['CUSTOMER_ID'],0)+1
    for item in selected:
        item.update(CASE_ID=stable_id('case-', [result['comparisons'].CONFIG_ID.iloc[0] if not result['comparisons'].empty else 'no-comparison', item['CUSTOMER_ID'], item['TRANSACTIONCURRENCY'], item['EVENT_ID']]),
                    REVIEW_STATUS='unreviewed', REVIEW_NOTES='', MANUAL_OBSERVATION='')
    return pd.DataFrame(selected, columns=['CASE_ID','CUSTOMER_ID','TRANSACTIONCURRENCY','EVENT_ID','SELECTION_GROUP','SELECTION_REASON','SOURCE','REVIEW_STATUS','REVIEW_NOTES','MANUAL_OBSERVATION'])

def reconcile_case_reviews(cases, reviews):
    fields = ['CASE_ID','SELECTION_STATUS','REVIEW_STATUS','REVIEW_NOTES','MANUAL_OBSERVATION']
    allowed = {'reviewed','ambiguous','insufficient_evidence','suspected_artifact'}
    if cases.CASE_ID.isna().any() or not cases.CASE_ID.is_unique:
        raise ValueError('Selected case IDs must be unique and nonmissing')
    if any(not isinstance(key,str) or not key for key in reviews):
        raise ValueError('Review case IDs must be nonempty strings')
    for key,review in reviews.items():
        if review.get('status') not in allowed or not isinstance(review.get('notes'),str) or not review['notes'].strip():
            raise ValueError('Explicit review status and substantive notes required: '+key)
        if not isinstance(review.get('manual_observation',''),str):
            raise ValueError('Manual observation must be text: '+key)
    selected = set(cases.CASE_ID)
    updated = cases.copy()
    # Only an exact current CASE_ID match can transfer a recorded review.
    updated['REVIEW_STATUS'] = 'unreviewed'
    updated['REVIEW_NOTES'] = ''
    updated['MANUAL_OBSERVATION'] = ''
    for index,case in updated.iterrows():
        if case.CASE_ID in reviews:
            review = reviews[case.CASE_ID]
            updated.loc[index,['REVIEW_STATUS','REVIEW_NOTES','MANUAL_OBSERVATION']] = [
                review['status'],review['notes'],review.get('manual_observation','')]
    rows = []
    for key in sorted(selected | set(reviews)):
        review = reviews.get(key,{})
        state = 'not_selected' if key not in selected else 'selected_reviewed' if review else 'selected_unreviewed'
        rows.append(dict(CASE_ID=key,SELECTION_STATUS=state,REVIEW_STATUS=review.get('status','unreviewed'),
            REVIEW_NOTES=review.get('notes',''),MANUAL_OBSERVATION=review.get('manual_observation','')))
    return updated,pd.DataFrame(rows,columns=fields)

def schema_description(schema):
    description = []
    for field in schema:
        item = dict(field=field.name, arrow_type=str(field.type), nullable=field.nullable)
        if field.metadata:
            item['metadata'] = {key.decode('utf-8'): value.decode('utf-8')
                                for key, value in sorted(field.metadata.items())}
        description.append(item)
    return description


def export_typed(frame, stem, schema):
    stem = Path(stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    if set(frame.columns)!=set(schema.names):
        raise ValueError('Export schema columns differ')
    frame = frame[schema.names].copy()
    # decimal256 has a 76-digit fixed-scale limit across the entire column.
    # Preserve out-of-range logical decimals as exact text, never floats or rounded values.
    for field in schema:
        if pa.types.is_integer(field.type):
            # As in Phase 2, align CSV representation with the explicit Arrow type.
            # int/None rows otherwise become pandas floats and serialize as e.g. 6.0.
            # Nullable integers preserve blanks and reject fractional values without rounding.
            dtype = ('Int' if pa.types.is_signed_integer(field.type) else 'UInt') + str(field.type.bit_width)
            frame[field.name] = pd.array(frame[field.name], dtype=dtype)
        if (field.metadata or {}).get(b'logical_type') == b'decimal-text':
            values = frame[field.name].dropna()
            if any(not isinstance(value, Decimal) or not value.is_finite() for value in values):
                raise TypeError('Finite Decimal values required: '+field.name)
            frame[field.name] = frame[field.name].map(lambda value: None if pd.isna(value) else str(value))
    table = pa.Table.from_pandas(frame, schema=schema, preserve_index=False).replace_schema_metadata(None)
    frame.to_csv(stem.with_suffix('.csv'), sep=';', index=False, encoding='utf-8', na_rep='', date_format='%Y-%m-%d')
    column_types = {f.name: pa.string() if pa.types.is_decimal256(f.type) else f.type for f in schema}
    csv_table = pacsv.read_csv(stem.with_suffix('.csv'), parse_options=pacsv.ParseOptions(delimiter=';'),
        convert_options=pacsv.ConvertOptions(column_types=column_types, null_values=[''], strings_can_be_null=True, quoted_strings_can_be_null=True)).cast(schema)
    if not table.equals(csv_table):
        raise ValueError('CSV round trip changed values/schema/nulls: '+stem.name)
    pq.write_table(csv_table, stem.with_suffix('.parquet'), compression='zstd')
    if not table.equals(pq.read_table(stem.with_suffix('.parquet'))):
        raise ValueError('Parquet round trip changed values/schema/nulls: '+stem.name)
    stem.with_suffix('.schema.json').write_text(json.dumps(schema_description(schema), indent=2)+'\n')
    return dict(TABLE=stem.name, ROWS=len(frame), ROUNDTRIP_VERIFIED=True,
                CSV_SHA256=sha256_file(stem.with_suffix('.csv')), PARQUET_SHA256=sha256_file(stem.with_suffix('.parquet')))


# In[5]:


def sha256_file(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


# In[6]:


def reject_symlink_path(path):
    path = Path(path)
    if '..' in path.parts:
        raise ValueError('Parent traversal is not supported')
    if any(p.is_symlink() for p in (path, *path.parents)):
        raise ValueError('Symlink paths are not supported')

def verify_fingerprints(root, entries):
    from config.publication_integrity import file_identity_matches
    for entry in entries:
        relative = Path(entry['FILE'])
        if relative.is_absolute() or '..' in relative.parts:
            raise ValueError('Invalid input fingerprint path')
        path = Path(root) / relative
        reject_symlink_path(path)
        if not path.is_file() or not file_identity_matches(root, path, entry['SHA256']):
            raise ValueError('Input fingerprint mismatch: '+relative.as_posix())

def verify_manifest(directory):
    directory = Path(directory)
    reject_symlink_path(directory)
    with (directory/'artifacts/artifact_manifest.csv').open(encoding='utf-8', newline='') as stream:
        entries = list(csv.DictReader(stream, delimiter=';'))
    if not entries or len({r['FILE'] for r in entries}) != len(entries):
        raise ValueError('Empty or duplicate artifact manifest')
    for entry in entries:
        relative = Path(entry['FILE'])
        if relative.is_absolute() or '..' in relative.parts:
            raise ValueError('Invalid artifact path')
        path = directory/relative
        reject_symlink_path(path)
        if not path.is_file() or path.stat().st_size != int(entry['BYTES']) or sha256_file(path) != entry['SHA256']:
            raise ValueError('Artifact integrity mismatch: '+relative.as_posix())
    return entries

def read_typed(stem):
    stem = Path(stem)
    for suffix in ('.csv', '.parquet', '.schema.json'):
        reject_symlink_path(stem.with_suffix(suffix))
    table = pq.read_table(stem.with_suffix('.parquet'))
    expected = schema_description(table.schema)
    if json.loads(stem.with_suffix('.schema.json').read_text()) != expected:
        raise ValueError('Stored schema mismatch: '+stem.name)
    types = {f.name: pa.string() if pa.types.is_decimal256(f.type) else f.type for f in table.schema}
    csv_table = pacsv.read_csv(stem.with_suffix('.csv'), parse_options=pacsv.ParseOptions(delimiter=';'),
        convert_options=pacsv.ConvertOptions(column_types=types, null_values=[''], strings_can_be_null=True, quoted_strings_can_be_null=True)).cast(table.schema)
    if not table.equals(csv_table, check_metadata=False):
        raise ValueError('Stored CSV/Parquet mismatch: '+stem.name)
    frame = table.to_pandas()
    for field in table.schema:
        if (field.metadata or {}).get(b'logical_type') == b'decimal-text':
            frame[field.name] = frame[field.name].map(lambda value: None if pd.isna(value) else Decimal(value))
            if any(not value.is_finite() for value in frame[field.name].dropna()):
                raise ValueError('Nonfinite logical decimal: '+field.name)
    return frame

def source_fingerprint(path):
    notebook = json.loads(Path(path).read_text(encoding='utf-8'))
    material = [dict(cell_type=c['cell_type'], source=''.join(c['source'])) for c in notebook['cells']]
    return hashlib.sha256(json.dumps(material, sort_keys=True, ensure_ascii=False).encode()).hexdigest()

def load_phase2_inputs(data_dir, output_dir, expected_run):
    data_dir, output_dir = Path(data_dir), Path(output_dir)
    root = data_dir.parent.parent
    current = output_dir/'phase2/current'
    verify_manifest(current)
    record = json.loads((current/'run_record.json').read_text())
    if record.get('run_id') != expected_run or not all(record.get(k) for k in ('phase_complete','review_confirmed','roundtrip_verified')):
        raise ValueError('Configured completed/reviewed Phase 2 run required')
    if record.get('policy_version') != 'phase2-recorded-nonfully-rejected-v1' or record.get('primary_rejection_statuses') != ['A','B']:
        raise ValueError('Unexpected Phase 2 preparation policy')
    start, end = pd.Timestamp(record['observation_start']), pd.Timestamp(record['observation_end_exclusive'])
    if start.day!=1 or end.day!=1 or start+pd.DateOffset(months=24)!=end:
        raise ValueError('Expected confirmed 24 complete months')
    if set(record.get('coverage',{})) != set(pd.date_range(start,end,freq='MS',inclusive='left').strftime('%Y-%m-%d')) or set(record['coverage'].values())!={'covered'}:
        raise ValueError('Phase 2 coverage declaration changed')
    allowed = {
        f'data/data-example/{prefix}{suffix}'
        for prefix in ('interim/001_order_header_data','processed/001_customer_monthly_profiles',
                       'processed/phase2_quality/current/order_eligibility','processed/phase2_quality/current/monthly_quality')
        for suffix in ('.csv','.parquet','.schema.json')}
    # Private copies use their deliberate CONFIG root; no profile auto-detection.
    allowed = {p.replace('data/data-example', data_dir.relative_to(root).as_posix(), 1) for p in allowed}
    entries = record['reusable_artifacts']
    if {r['FILE'] for r in entries} != allowed or len(entries)!=12:
        raise ValueError('Unexpected canonical Phase 2 artifact set')
    verify_fingerprints(root, entries)
    fingerprints = [dict(FILE=r['FILE'], SHA256=r['SHA256']) for r in entries]
    evidence = data_dir/'interim/phase1_evidence/current'
    expected_evidence = {'evidence_manifest.csv','evidence_manifest.parquet','evidence_manifest.schema.json','evidence_record.json'}
    if set(record['evidence_file_sha256'])!=expected_evidence:
        raise ValueError('Unexpected evidence artifact set')
    for name in sorted(expected_evidence):
        fingerprints.append(dict(FILE=(evidence/name).relative_to(root).as_posix(), SHA256=record['evidence_file_sha256'][name]))
    for phase in ('phase1','phase2'):
        fingerprints.append(dict(FILE=(output_dir/phase/'current/run_record.json').relative_to(root).as_posix(),
                                 SHA256=sha256_file(output_dir/phase/'current/run_record.json')))
    verify_fingerprints(root, fingerprints)
    phase1 = json.loads((output_dir/'phase1/current/run_record.json').read_text())
    if phase1['run_id']!=record['phase1_run_id'] or sha256_file(output_dir/'phase1/current/run_record.json')!=record['phase1_run_record_sha256']:
        raise ValueError('Original Phase 1 run reference changed')
    evidence_record = json.loads((evidence/'evidence_record.json').read_text())
    if evidence_record!=record['evidence_record'] or evidence_record!=phase1['evidence_record']:
        raise ValueError('Original evidence reservation changed')
    manifest = read_typed(evidence/'evidence_manifest')
    approved = read_typed(output_dir/'phase1/current/tables/evidence_manifest')
    pd.testing.assert_frame_equal(manifest, approved, check_dtype=False)
    if (manifest.PRIOR_EXPOSURE_RECORDED & manifest.ROLE.eq('evaluation')).any():
        raise ValueError('Previously exposed customer cannot be untouched evaluation evidence')
    profiles = read_typed(data_dir/'processed/001_customer_monthly_profiles')
    quality = read_typed(data_dir/'processed/phase2_quality/current/monthly_quality')
    development = prepare_development(profiles, quality, manifest, start, end)
    orders = read_typed(data_dir/'interim/001_order_header_data')
    eligibility = read_typed(data_dir/'processed/phase2_quality/current/order_eligibility')
    if not orders.SALESORDER.is_unique or orders.SALESORDER.isna().any() or not eligibility.SALESORDER.is_unique or set(orders.SALESORDER)!=set(eligibility.SALESORDER):
        raise ValueError('Order/eligibility keys differ')
    ids = set(manifest.loc[manifest.ROLE.eq('development'),'CUSTOMER_ID'])
    orders = orders.loc[orders.SOLDTOPARTY.isin(ids)].copy()
    eligibility = eligibility.loc[eligibility.CUSTOMER_ID.isin(ids)].copy()
    if not eligibility.ROLE.eq('development').all():
        raise ValueError('Order eligibility evidence role mismatch')
    for frame, field in ((orders,'SOLDTOPARTY'),(eligibility,'CUSTOMER_ID')):
        frame[field] = frame[field].astype('string')
        frame['SALESORDER'] = frame.SALESORDER.astype('string')
    orders = orders.merge(eligibility.drop(columns='CUSTOMER_ID'), on='SALESORDER', validate='one_to_one')
    orders = orders.loc[orders.SALESORDERDATE.ge(start) & orders.SALESORDERDATE.lt(end)].copy()
    # Bind current code/specifications to this preparation version. Never rerun Phase 2.
    source = root/record['source_notebook']
    reject_symlink_path(source)
    if source_fingerprint(source)!=record['source_notebook_sha256']:
        raise ValueError('Phase 2 authored source changed since reviewed preparation')
    for name, fingerprint in record['specification_sha256'].items():
        fingerprints.append(dict(FILE=name, SHA256=fingerprint))
    verify_fingerprints(root, fingerprints)
    return dict(development=development, orders=orders, manifest=manifest[['CUSTOMER_ID','ROLE']],
                phase2_record=record, start=start, end=end, input_files=fingerprints)

def schema_for(frame):
    dates = {'PERIODSTART','SALESORDERDATE','REFERENCE_START','BOUNDARY','COMPARISON_END','FIRST_BOUNDARY','LAST_BOUNDARY','FOLLOWUP_START','FOLLOWUP_END'}
    decimals = {'REFERENCE_TOTAL','COMPARISON_TOTAL','REFERENCE_AVERAGE','COMPARISON_AVERAGE','REFERENCE_MEAN','COMPARISON_MEAN',
                'REFERENCE_AAD','ABSOLUTE_CHANGE','RELATIVE_CHANGE','ABSOLUTE_THRESHOLD','RELATIVE_THRESHOLD','VARIABILITY_MULTIPLIER',
                'B_RECORDED_TOTAL','REFERENCE_VALUE','COMPARISON_VALUE','FOLLOWUP_VALUE','TOTALNETAMOUNT','TOTALORDERNETVALUE',
                'AVGORDERNETVALUE','OBSERVED_ELIGIBLE_TOTAL','REFERENCE_ABSOLUTE_DEVIATION_NUMERATOR','LARGEST_ABSOLUTE_AMOUNT_SHARE','LARGEST_ABSOLUTE_AMOUNT','ABSOLUTE_AMOUNT_SUM'}
    integers = {'REFERENCE_MONTHS','COMPARISON_MONTHS','REFERENCE_ORDERS','COMPARISON_ORDERS','REFERENCE_ACTIVE_MONTHS',
                'COMPARISON_ACTIVE_MONTHS','B_ORDERS','UNRESOLVED_ORDERS','RAW_DETECTIONS','FOLLOWUP_MONTHS','COUNT','ROWS','BYTES',
                'FOLLOWUP_B_ORDERS','ORDERCOUNT','B_ORDERCOUNT','UNRESOLVED_ORDERCOUNT','MISSING_AMOUNT_ORDERS','RECORDED_ORDERCOUNT','ELIGIBLE_ORDERCOUNT',
                'EXCLUDED_ORDERCOUNT','SOURCE_ROWS','CONTRIBUTING_ROWS'}
    booleans = {'EVIDENCE_MET','VARIABILITY_MET','MAGNITUDE_MET','ROUNDTRIP_VERIFIED','PASSED','SUPPORTED','REVIEWED_AND_SUPPORTED',
                'COUNT_ASSESSABLE','MONEY_ASSESSABLE','IS_B','IN_OBSERVATION_WINDOW','REVIEWED','PRIOR_EXPOSURE_RECORDED'}
    fields = []
    for name in frame:
        if name in dates:
            kind = pa.timestamp('ns')
        elif name in decimals:
            values = list(frame[name].dropna())
            if any(not isinstance(v,Decimal) or not v.is_finite() for v in values):
                raise TypeError('Decimal field lost precision: '+name)
            scale = max([max(0,-v.as_tuple().exponent) for v in values] or [50])
            integer_digits = max([max(0, v.adjusted()+1) for v in values] or [1])
            precision = max(1, scale+integer_digits)
            if precision>76:
                # A mixed magnitude/exponent range may exceed Arrow capacity even
                # when every individual Decimal has only 50 significant digits.
                fields.append(pa.field(name,pa.string(),metadata={
                    b'logical_type':b'decimal-text',
                    b'encoding':b'python-decimal-string',
                    b'reason':b'fixed-scale precision exceeds decimal256 capacity'}))
                continue
            kind = pa.decimal256(precision,scale)
        elif name in integers:
            kind = pa.int64()
        elif name in booleans:
            kind = pa.bool_()
        else:
            kind = pa.string()
        fields.append(pa.field(name,kind))
    return pa.schema(fields)

def publish_targets(targets):
    token = uuid.uuid4().hex
    stages, backups, installed = [], [], []
    try:
        for source,target in targets:
            source,target = Path(source),Path(target)
            reject_symlink_path(target)
            target.parent.mkdir(parents=True,exist_ok=True)
            stage = target.parent/('.phase3-stage-'+token+'-'+target.name)
            backup = target.parent/('.phase3-backup-'+token+'-'+target.name)
            stages.append((stage,target,backup))
            shutil.copytree(source,stage)
        for stage,target,backup in stages:
            if target.exists():
                target.replace(backup); backups.append((backup,target))
            stage.replace(target); installed.append(target)
    except BaseException:
        for target in reversed(installed):
            shutil.rmtree(target)
        for backup,target in reversed(backups):
            backup.replace(target)
        raise
    finally:
        for stage,_,_ in stages:
            if stage.exists():
                shutil.rmtree(stage)
    for backup,_ in backups:
        shutil.rmtree(backup)


# In[7]:


def processing_summary(result, development):
    comparisons = result['comparisons']
    items = [('customers',development.CUSTOMER_ID.nunique(),'development customers represented in profiles'),
             ('customer_currency_histories',len(development[['CUSTOMER_ID','TRANSACTIONCURRENCY']].drop_duplicates()),'development histories'),
             ('metric_comparisons',len(comparisons),'two primary metric comparisons per full window pair'),
             ('original_detections',int(comparisons.STATUS.eq('detected').sum()),'qualifying metric comparisons'),
             ('events',len(result['events']),'bounded consolidated candidates')]
    counts = dict(window_pairs=0,detected_pairs=0,fully_assessable_no_detection_pairs=0,
                  partially_assessable_no_detection_pairs=0,unassessable_pairs=0)
    for _,pair in comparisons.groupby(['CUSTOMER_ID','TRANSACTIONCURRENCY','BOUNDARY'],sort=True):
        counts['window_pairs']+=1
        if pair.STATUS.eq('detected').any():
            counts['detected_pairs']+=1
        elif pair.STATUS.eq('no_detection').all():
            counts['fully_assessable_no_detection_pairs']+=1
        elif pair.STATUS.eq('unassessable').all():
            counts['unassessable_pairs']+=1
        else:
            counts['partially_assessable_no_detection_pairs']+=1
    h = int(comparisons.REFERENCE_MONTHS.iloc[0]) if not comparisons.empty else 6
    possible = sum(max(0,len(group)-2*h+1) for _,group in development.groupby(['CUSTOMER_ID','TRANSACTIONCURRENCY']))
    items.append(('possible_full_window_pairs',possible,'calendar-grid support before metric/evidence gates'))
    items.append(('boundary_positions_without_full_windows',sum(max(0,len(group)-1) for _,group in development.groupby(['CUSTOMER_ID','TRANSACTIONCURRENCY']))-possible,'monthly split positions outside full-window support'))
    items += [(key,value,'full adjacent window pairs; mutually exclusive outcome categories') for key,value in counts.items()]
    for (metric,status),group in comparisons.groupby(['METRIC','STATUS']):
        items.append((metric+':'+status,len(group),'metric comparisons'))
    return pd.DataFrame(items,columns=['ITEM','COUNT','DENOMINATOR'])

def order_review_evidence(cases, events, orders):
    rows = []
    for case in cases.itertuples():
        group = orders.loc[orders.SOLDTOPARTY.eq(case.CUSTOMER_ID) & orders.TRANSACTIONCURRENCY.eq(case.TRANSACTIONCURRENCY)]
        if pd.notna(case.EVENT_ID):
            event = events.loc[events.EVENT_ID.eq(case.EVENT_ID)].iloc[0]
            group = group.loc[group.SALESORDERDATE.ge(event.REFERENCE_START) & group.SALESORDERDATE.lt(event.COMPARISON_END)]
        eligible = group.loc[group.ELIGIBILITY.eq('eligible')]
        amounts = eligible.TOTALNETAMOUNT.dropna().map(abs)
        total = exact_sum(amounts)
        largest = max(amounts,default=Decimal(0))
        rows.append(dict(CASE_ID=case.CASE_ID,EVENT_ID=case.EVENT_ID,CUSTOMER_ID=case.CUSTOMER_ID,
            TRANSACTIONCURRENCY=case.TRANSACTIONCURRENCY,COUNT=len(group),B_ORDERS=int(eligible.IS_B.sum()),
            ABSOLUTE_AMOUNT_SUM=total,LARGEST_ABSOLUTE_AMOUNT=largest,
            LARGEST_ABSOLUTE_AMOUNT_SHARE=divide(largest,total),
            REVIEW_NOTE='Review concentration, excluded/unresolved orders and B semantics; no automatic removal of large orders'))
    return pd.DataFrame(rows,columns=['CASE_ID','EVENT_ID','CUSTOMER_ID','TRANSACTIONCURRENCY','COUNT','B_ORDERS',
        'ABSOLUTE_AMOUNT_SUM','LARGEST_ABSOLUTE_AMOUNT','LARGEST_ABSOLUTE_AMOUNT_SHARE','REVIEW_NOTE'])

def plot_case(case, development, events, start, end):
    group = development.loc[development.CUSTOMER_ID.eq(case.CUSTOMER_ID) & development.TRANSACTIONCURRENCY.eq(case.TRANSACTIONCURRENCY)].sort_values('PERIODSTART')
    figure, axes = plt.subplots(3,1,figsize=(11,8),sharex=True)
    for axis,metric in zip(axes,('ORDERCOUNT','TOTALORDERNETVALUE','AVGORDERNETVALUE')):
        values = [float(v) if pd.notna(v) else float('nan') for v in group[metric]]
        axis.plot(group.PERIODSTART,values,marker='o',markersize=3)
        axis.set_ylabel(metric+'\n'+('orders' if metric=='ORDERCOUNT' else
            case.TRANSACTIONCURRENCY+'/order' if metric=='AVGORDERNETVALUE' else case.TRANSACTIONCURRENCY))
        axis.set_xlim(start,end)
        axis.grid(alpha=.2)
        if all(pd.isna(v) for v in group[metric]):
            axis.text(.02,.8,'Complete measure unavailable',transform=axis.transAxes)
        if pd.notna(case.EVENT_ID):
            event = events.loc[events.EVENT_ID.eq(case.EVENT_ID)].iloc[0]
            axis.axvspan(event.REFERENCE_START,event.BOUNDARY,color='tab:blue',alpha=.12,label='reference (event anchor)')
            axis.axvspan(event.BOUNDARY,event.COMPARISON_END,color='tab:orange',alpha=.12,label='comparison (event anchor)')
            axis.axvline(event.BOUNDARY,color='black',linestyle=':',label='estimated monthly boundary')
    if axes[0].get_legend_handles_labels()[0]:
        axes[0].legend(loc='upper left',fontsize=8)
    axes[0].set_title('Example data '+str(case.CUSTOMER_ID)+' / '+case.TRANSACTIONCURRENCY+' / '+case.SELECTION_REASON)
    axes[-1].set_xlabel('Calendar month; gaps remain missing; windows do not prove persistence')
    figure.tight_layout()
    return figure

def completion_phase3(record, checks, cases, exports_ok):
    verified = not checks.empty and bool(checks.PASSED.all())
    reviews = record.get('researcher_review',{})
    review_keys = ('design','calibration','event_review','taxonomy_readiness')
    summaries_ok = all(bool(str(reviews.get(k,'')).strip()) for k in review_keys)
    cases_ok = cases.empty or (cases.REVIEW_STATUS.isin(['reviewed','ambiguous','insufficient_evidence','suspected_artifact']).all() and cases.REVIEW_NOTES.fillna('').str.strip().ne('').all())
    calibration = record.get('parameter_status')=='calibrated' and bool(str(reviews.get('calibration','')).strip())
    criteria = [
        ('Comparison and operational significance rules explicit',True,'detection_specification.json, configuration'),
        ('Reproducible development execution',verified,'validation_results, input fingerprints'),
        ('Unavailable comparisons and repeated detections handled',verified,'comparisons, event_links, processing_summary'),
        ('Traceable candidate measurements and limitations',verified,'feature_evidence, order_review_evidence'),
        ('Consequential development checks documented',verified and calibration,'calibration_summary, researcher_review'),
        ('Usable or explicitly restricted taxonomy evidence',verified and cases_ok and bool(str(reviews.get('taxonomy_readiness','')).strip()),'cases, researcher_review')]
    frame = pd.DataFrame(criteria,columns=['CRITERION','SUPPORTED','EVIDENCE'])
    frame['REVIEWED_AND_SUPPORTED'] = frame.SUPPORTED & bool(record.get('review_confirmed') and summaries_ok and exports_ok)
    return frame

def publish_phase3(data_dir, output_dir, tables, figures, record, report_text, config):
    data_dir, output_dir = Path(data_dir),Path(output_dir)
    root = data_dir.parent.parent
    parent = output_dir/'phase3'
    reject_symlink_path(parent)
    parent.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(prefix='.phase3-run-',dir=parent) as temporary:
        stage = Path(temporary)
        current, reusable = stage/'current',stage/'reusable'
        current.mkdir(); reusable.mkdir()
        roundtrips = []
        for name,frame in tables.items():
            # Empty review text is represented as null in both formats.
            clean = frame.copy().replace({'':None})
            roundtrips.append(export_typed(clean,current/'tables'/name,schema_for(clean)))
        export_typed(pd.DataFrame(roundtrips),current/'tables/roundtrip_validation',schema_for(pd.DataFrame(roundtrips)))
        checks = tables.get('validation_results',pd.DataFrame(columns=['CHECK','PASSED']))
        cases = tables.get('cases',pd.DataFrame(columns=['REVIEW_STATUS','REVIEW_NOTES']))
        completion = completion_phase3(record,checks,cases,True)
        export_typed(completion,current/'tables/completion_checklist',schema_for(completion))
        for name,figure in figures.items():
            target = current/'figures'/f'{name}.png'
            target.parent.mkdir(exist_ok=True)
            figure.savefig(target,dpi=160,bbox_inches='tight')
        specification = dict(configuration=config,config_id=config_id(config),parameter_status=record['parameter_status'],
            inputs=['ORDERCOUNT','TOTALORDERNETVALUE'],descriptive=['AVGORDERNETVALUE'],
            variability='Reference monthly mean absolute deviation (AAD); strict exceedance',
            magnitude='Inclusive absolute AND relative if reference is positive and at or above floor; absolute-only otherwise',
            data_basis='ERP-structured example data; identifiers and monetary amounts randomized; monetary rankings and trends not preserved',
            evidence='Complete windows; reference activity/order minima; zero reference unassessable',
            consolidation='Count-first largest absolute contrast, earliest tie, bounded radius, compatible directions, no chaining',
            followup='Complete disjoint follow-up window assessed against same baseline; no continuous duration inferred',
            limitations=['Operational significance, no p-values','24 months; local descriptive variability',
                         'Seasonality not adjusted','Recorded nominal values; B semantics unknown','Count/total dependence',
                         'Sparse/zero references restricted','Average-only changes may be missed','Overlapping comparisons dependent',
                         'Randomized example amounts do not preserve original monetary rankings or trends'])
        (current/'detection_specification.json').write_text(json.dumps(specification,indent=2,default=str)+'\n')
        published = {**record,'roundtrip_verified':True,'phase_complete':bool(completion.REVIEWED_AND_SUPPORTED.all()),
                     'config_id':config_id(config),'configuration':config}
        # Reusable evidence has one authoritative payload, linked from the report bundle.
        for name in ('comparisons','events','event_links','feature_evidence','cases'):
            for suffix in ('.csv','.parquet','.schema.json'):
                shutil.copy2((current/'tables'/name).with_suffix(suffix),reusable/(name+suffix))
        (reusable/'detection_specification.json').write_text((current/'detection_specification.json').read_text())
        reference = dict(run_id=published['run_id'],config_id=config_id(config),phase_complete=published['phase_complete'],
                         source_notebook_sha256=published['source_notebook_sha256'],
                         report_run_id=published['run_id'],report_bundle='phase3')
        (reusable/'run_reference.json').write_text(json.dumps(reference,indent=2)+'\n')
        published['reusable_artifacts'] = [dict(FILE=(data_dir/'processed/phase3_evidence/current'/p.name).relative_to(root).as_posix(),
            BYTES=p.stat().st_size,SHA256=sha256_file(p)) for p in sorted(reusable.iterdir())]
        (current/'run_record.json').write_text(json.dumps(published,indent=2,default=str)+'\n')
        report_text += '\n## Completion checklist\n```\n'+completion.to_string(index=False)+'\n```\n'
        report_text += '\nPhase completion supported: '+str(published['phase_complete'])+'. Empirical calibration and researcher review remain distinct from technical checks.\n'
        (current/'phase3_report.md').write_text(report_text,encoding='utf-8')
        manifest = pd.DataFrame([dict(FILE=p.relative_to(current).as_posix(),KIND=p.suffix.lstrip('.'),BYTES=p.stat().st_size,SHA256=sha256_file(p)) for p in sorted(current.rglob('*')) if p.is_file()])
        export_typed(manifest,current/'artifacts/artifact_manifest',schema_for(manifest))
        verify_manifest(current)
        verify_fingerprints(root,record['input_files'])
        if record.get('source_notebook') and source_fingerprint(root/record['source_notebook'])!=record['source_notebook_sha256']:
            raise ValueError('Phase 3 authored source changed during execution; restart and rerun')
        publish_targets([(reusable,data_dir/'processed/phase3_evidence/current'),(current,parent/'current')])
    return parent/'current', published


# In[8]:


def show_table(frame, maximum=8):
    from IPython.display import display, Markdown
    display(Markdown(f'Showing {min(len(frame),maximum)} of {len(frame)} rows; full table is exported.'))
    display(frame.head(maximum))

def technical_checks():
    # Entirely invented software contracts, separate from development pilot calibration.
    start,end = pd.Timestamp('2024-01-01'),pd.Timestamp('2026-01-01')
    rows = []
    for i,month in enumerate(pd.date_range(start,end,freq='MS',inclusive='left')):
        count = 2 if i<12 else 8
        total = Decimal(count)*Decimal('10.25')
        rows.append(dict(CUSTOMER_ID='invented-0001',PERIODSTART=month,TRANSACTIONCURRENCY='EUR',
                         INDUSTRY=None,INDUSTRY_TEXT=None,ORDERCOUNT=count,TOTALORDERNETVALUE=total,
                         AVGORDERNETVALUE=divide(total,count),COVERAGE='covered',COUNT_ASSESSABLE=True,
                         MONEY_ASSESSABLE=True,B_ORDERCOUNT=0,B_RECORDED_TOTAL=Decimal(0),
                         UNRESOLVED_ORDERCOUNT=0,MISSING_AMOUNT_ORDERS=0,RESTRICTION='None',ROLE='development'))
    fixture = pd.DataFrame(rows)
    config = default_detection_config()
    results = []
    def check(name,condition):
        results.append(dict(CHECK=name,PASSED=bool(condition)))
        if not condition:
            raise AssertionError('Invented-fixture contract failed: '+name)
    result = detect_changes(fixture,config)
    check('13 complete pairs, 26 metric comparisons',len(result['comparisons'])==26)
    check('Frequency step detected',result['comparisons'].query("METRIC == 'ORDERCOUNT'").STATUS.eq('detected').any())
    check('Every detection linked once',len(result['event_links'])==result['comparisons'].STATUS.eq('detected').sum())
    check('Three feature records per event',len(result['feature_evidence'])==3*len(result['events']))
    second = detect_changes(fixture.sample(frac=1,random_state=42),config)
    check('Order-independent IDs',set(result['events'].EVENT_ID)==set(second['events'].EVENT_ID))
    constant = fixture.copy()
    constant['ORDERCOUNT']=2; constant['TOTALORDERNETVALUE']=Decimal('20.50')
    stable = detect_changes(constant,config)
    check('Constant case has no automatic candidates',stable['events'].empty)
    check('Empty register retains schema','EVENT_ID' in stable['events'])
    zero = fixture.copy()
    zero.loc[6:,'ORDERCOUNT']=0; zero.loc[6:,'TOTALORDERNETVALUE']=Decimal(0); zero.loc[6:,'AVGORDERNETVALUE']=None
    check('Cessation can qualify without later orders',compare_history(zero,config).iloc[0].STATUS=='detected')
    with TemporaryDirectory() as temporary:
        frame = pd.DataFrame(dict(CUSTOMER_ID=['0001'],TOTALORDERNETVALUE=[Decimal('0.1234567890123456789')]))
        stem = Path(temporary)/'invented'
        export_typed(frame,stem,schema_for(frame))
        restored = read_typed(stem)
        check('Leading zeros and Decimal round trip',restored.iloc[0].to_dict()==frame.iloc[0].to_dict())
        export_typed(frame.iloc[:0],stem,schema_for(frame.iloc[:0]))
        check('Empty decimal schema survives',pa.types.is_decimal256(pq.read_schema(stem.with_suffix('.parquet')).field('TOTALORDERNETVALUE').type))
    return pd.DataFrame(results)

def pilot_cases(config):
    # Explicit, deterministic development scenarios, never final evaluation evidence.
    scenarios = {
        'constant_no_change':([4]*24,[Decimal('25')]*24),
        'ordinary_alternation_no_level_change':([2,6]*12,[Decimal('25')]*24),
        'frequency_step':([4]*12+[10]*12,[Decimal('25')]*24),
        'money_step':([4]*24,[Decimal('25')]*12+[Decimal('250')]*12),
        'single_large_month':([4]*24,[Decimal('25')]*12+[Decimal('2500')]+[Decimal('25')]*11),
        'sparse_history':([0,0,1,0,0,0]*4,[Decimal('25')]*24),
        'cessation':([4]*12+[0]*12,[Decimal('25')]*24),
        'activation_after_zero_reference':([0]*12+[4]*12,[Decimal('25')]*24),
        'offsetting_count_and_average':([10]*12+[12]*12,[Decimal('100')]*12+[Decimal('75')]*12)}
    rows = []
    for name,(counts,amounts) in scenarios.items():
        records = []
        for month,count,amount in zip(pd.date_range('2024-01-01',periods=24,freq='MS'),counts,amounts):
            records.append(dict(CUSTOMER_ID='pilot-'+name,PERIODSTART=month,TRANSACTIONCURRENCY='EUR',
                INDUSTRY=None,INDUSTRY_TEXT=None,ORDERCOUNT=count,TOTALORDERNETVALUE=Decimal(count)*amount,
                AVGORDERNETVALUE=amount if count else None,COVERAGE='covered',COUNT_ASSESSABLE=True,
                MONEY_ASSESSABLE=True,B_ORDERCOUNT=0,B_RECORDED_TOTAL=Decimal(0),UNRESOLVED_ORDERCOUNT=0,
                MISSING_AMOUNT_ORDERS=0,RESTRICTION='Invented development pilot',ROLE='development'))
        result = detect_changes(pd.DataFrame(records),config)
        rows.append(dict(SCENARIO=name,COUNT=len(result['events']),
            REVIEW_NOTE='Inspect against independently stated scenario; counts are not performance scores or acceptance targets'))
    return pd.DataFrame(rows)

def calibration_checks(development, primary_config):
    variants = [('primary',primary_config.copy())]
    shorter = primary_config.copy(); shorter['window_months']=3; shorter['merge_radius']=2
    variants.append(('three_month_windows',shorter))
    for value in ('1.5','2.5'):
        alternative = primary_config.copy(); alternative['variability_multiplier']=Decimal(value)
        variants.append(('aad_multiplier_'+value,alternative))
    summaries, event_rows = [], []
    for name,config in variants:
        result = detect_changes(development,config)
        summary = processing_summary(result,development)
        summary['VARIANT']=name; summary['CONFIG_ID']=config_id(config)
        summaries.append(summary)
        for event in result['events'].itertuples():
            event_rows.append(dict(VARIANT=name,CONFIG_ID=config_id(config),EVENT_ID=event.EVENT_ID,
                CUSTOMER_ID=event.CUSTOMER_ID,TRANSACTIONCURRENCY=event.TRANSACTIONCURRENCY,
                BOUNDARY=event.BOUNDARY,METRICS=event.METRICS,DIRECTIONS=event.DIRECTIONS))
    return pd.concat(summaries,ignore_index=True),pd.DataFrame(event_rows,columns=[
        'VARIANT','CONFIG_ID','EVENT_ID','CUSTOMER_ID','TRANSACTIONCURRENCY','BOUNDARY','METRICS','DIRECTIONS'])

def review_context(cases, development, orders):
    ids = set(cases.CUSTOMER_ID)
    selected_profiles = development.loc[development.CUSTOMER_ID.isin(ids)].copy()
    selected_orders = orders.loc[orders.SOLDTOPARTY.isin(ids)].copy()
    counts = []
    for (customer,month),group in selected_profiles.groupby(['CUSTOMER_ID','PERIODSTART'],sort=True):
        complete = group.COUNT_ASSESSABLE.eq(True).all() and group.ORDERCOUNT.notna().all()
        counts.append(dict(CUSTOMER_ID=customer,PERIODSTART=month,
            ORDERCOUNT=int(group.ORDERCOUNT.sum()) if complete else None,
            QUALITY_RESTRICTION='Known currency pairs only; not a separate detector; any unknown contribution withholds complete count'))
    return selected_profiles,selected_orders,pd.DataFrame(counts,columns=['CUSTOMER_ID','PERIODSTART','ORDERCOUNT','QUALITY_RESTRICTION'])

def phase3_report(tables,record,config,output_dir,root):
    prefix = (Path(output_dir)/'phase3/current').relative_to(root).as_posix()
    review_ready = bool(completion_phase3(record,
        tables.get('validation_results',pd.DataFrame(columns=['CHECK','PASSED'])),
        tables.get('cases',pd.DataFrame(columns=['REVIEW_STATUS','REVIEW_NOTES'])),True).REVIEWED_AND_SUPPORTED.all())
    lines = ['# Phase 3 detection and characterisation report',
             'Run: `'+record['run_id']+'`; Phase 2: `'+record['phase2_run_id']+'`.',
             'Scope: analysis of ERP-structured example data. Calibration and review use only the persisted development subset; the evaluation subset remains reserved.',
             'Data origin: identifiers are consistently replaced and monetary amounts randomized, preserving zeros, signs and missingness. Original monetary rankings and trends are not preserved. Findings describe these example data.',
             'No final evaluation or taxonomy assignment is performed in this phase.',
             '## Findings from this run','```',tables['processing_summary'].to_string(index=False),'```',
             '## Adopted method',
             'Adjacent complete windows; ORDERCOUNT OR TOTALORDERNETVALUE; AVGORDERNETVALUE descriptive.',
             'Local reference AAD; strict variability exceedance; inclusive magnitude gates; conservative reference support.',
             'Bounded count-priority peak grouping is operational and may leave close changes ambiguous.',
             'Parameter status: '+record['parameter_status']+'. Numerical settings are study-specific operational choices, not statistically established critical values.',
             '## Restrictions',
             'Sparse/zero references may be unassessable. A missing complete metric is never zero. No detection does not prove stability.',
             'Recorded nominal example values; B amount semantics unknown; no revenue, motive, churn or acquisition claims.',
             'Seasonality is not adjusted. A window difference or follow-up aggregate does not establish a continuous duration.',
             'Average-only changes may be missed; selected non-detections and the offsetting invented pilot document this limitation.',
             'Feature rows retain their own comparison windows. Plots and order-review summaries use the event anchor windows; they do not summarise every member-metric window.',
             '## Researcher interpretation and decisions']
    lines += [key+': '+(value or 'Pending researcher review') for key,value in record['researcher_review'].items()]
    lines += ['## Evidence tables']
    lines += [f'- [{name}]({prefix}/tables/{name}.csv): {len(frame)} rows' for name,frame in tables.items()]
    lines += ['## Figures']
    lines += [f'![{name}]({prefix}/figures/{name}.png)' for name in record.get('figure_names',[])]
    lines += ['## Phase 4 handoff',
              'Reusable CSV/Parquet/schema evidence: `'+(Path(record['reusable_directory'])).as_posix()+'`.']
    if review_ready:
        lines += ['## Review status and next phase',
                  'The selected-case review, parameter decisions and documented restrictions are confirmed. Publication appends the verified completion checklist.',
                  'Proceed to Phase 4 using the complete candidate register, original links and reviewed case collection. Unselected candidates retain their actual review status; candidate dimensions are not final taxonomy types.']
    else:
        lines += ['## Review required',
                  'Completion is not supported by the configured checks and review evidence. Inspect missing criteria, reconcile selected case IDs and record case notes, calibration rationale and substantive review summaries before confirmation.']
    lines += ['Keep manual observations distinct from automatic detections and preserve ambiguity and applicability limits.',
              'B-exclusion sensitivity remains predeclared for Phase 6. Reserved evaluation histories remain untouched until the complete method is frozen.']
    return '\n'.join(lines)+'\n'


# In[9]:


from datetime import datetime, timezone
from importlib.metadata import version
from IPython.display import display, Markdown

EXPECTED_PHASE2_RUN_ID = "20261209T185626Z-c75173e1"
SOURCE_NOTEBOOK = src_path / "notebooks" / "003_U_phase_notebook.ipynb"
DETECTION_CONFIG = default_detection_config()
PARAMETER_STATUS = "calibrated"  # Retention accepted in chat 2026-12-10; rationale below.
PREVIEW_ROWS = 8
MAX_CASE_FIGURES = 6
RESEARCHER_REVIEW_CONFIRMED = True  # Accepted settings/restrictions; review was assisted by Codex.
# Analyst-assisted evidence review; researcher accepted settings and documented restrictions in chat 2026-12-10.
RESEARCHER_REVIEW = {'design': 'Researcher accepted settings and documented restrictions in chat on 2026-12-10; evidence review '
           'assisted by Codex. Previously adopted count OR money detection, descriptive average, '
           'customer-currency scope, AAD and 6+6 complete-month comparisons are retained. The researcher '
           'accepted conservative support requirements and restricted applicability in chat on 2026-12-10. '
           'No comparison implies statistical significance; adjacent rolling comparisons are dependent. GBP '
           'remains separate and is not empirically established by the available development evidence.',
 'calibration': 'Researcher accepted settings and documented restrictions in chat on 2026-12-10; evidence '
                'review assisted by Codex. Retain 6+6 months, variability multiplier 2, 50% relative '
                'magnitude above the stated floors, monthly absolute minima 0.5 orders and 100 units of the '
                'respective currency, and reference support of three active months / three count orders / '
                'six money orders. These are operational choices, not estimated optimal or economically '
                'validated cutoffs. Multipliers 1.5/2/2.5 yield 47/30/19 events; event count is not an '
                'objective. The 3+3 configuration changes several coupled requirements and does not '
                'establish superiority. The 100-unit monetary minimum is a pragmatic safeguard combined with '
                'relative magnitude and AAD; no domain-validated financial materiality claim is made. '
                'Retention and its limitations are recorded in CALIBRATION_DECISIONS.',
 'event_review': 'Researcher accepted settings and documented restrictions in chat on 2026-12-10; evidence '
                 'review assisted by Codex. Inspected all 12 selected customers using full 24-month profiles '
                 'and underlying selected orders; available monthly counts/totals reconcile. Reviewed all '
                 'five available broad groups, sparse support, isolated-order concentration, '
                 'excluded/unresolved orders, B contributions, opposite-direction events and follow-up. '
                 'Reviewed saved plots for the newly added money/no-detection/insufficient-evidence cases. '
                 'Case observations are explicitly analyst-authored in CASE_REVIEWS, separate from automatic '
                 'candidates; they establish traceability/plausibility, not detection accuracy. One rebound '
                 'case remains ambiguous. No reserved histories were inspected. The corrected selection in '
                 'run 20261210T134904Z-921f11dd introduced CU602478734397; its full history and ten '
                 'underlying eligible orders were additionally inspected and monthly values reconciled. The '
                 'count-only decline is retained with single-order monetary/average support and unavailable '
                 'follow-up explicitly noted. The retired CU703630681710 review remains historical evidence '
                 'in the reconciliation ledger.',
 'taxonomy_readiness': 'Researcher accepted settings and documented restrictions in chat on 2026-12-10; '
                       'evidence review assisted by Codex. Twelve cases from twelve customers now include '
                       'count-only, money-only and combined detections, both directions, a rebound/ambiguous '
                       'case, assessable non-detection and wholly unassessable histories. The full '
                       '30-candidate register remains unchanged. This is sufficient to start exploratory '
                       'taxonomy construction with explicit restrictions: 178/312 histories wholly '
                       'unassessable, EUR-only selected collection, no established opposite-dimension '
                       'combination, no standalone average trigger, no validated activation rule from zero '
                       'reference, limited follow-up and unknown B amount semantics. Missing diversity is '
                       'not evidence that a type does not exist. Phase 4 must preserve these limits; final '
                       'evaluation remains reserved.'}
# Record OLD_SETTING, NEW_SETTING, REASON, EVIDENCE and EXPECTED_EFFECT; never tune to event count.
CALIBRATION_DECISIONS = [{'OLD_SETTING': '6+6 months; merge radius 5',
  'NEW_SETTING': 'RETAIN: 6+6 months; merge radius 5',
  'REASON': 'Longer aggregation gives the declared ordering-behaviour contrast; bounded consolidation '
            'retains original links. Shorter windows also change relative reference support and '
            'consolidation, so 118 events is not evidence of improvement. Researcher accepted retention and '
            'the documented restrictions in chat on 2026-12-10.',
  'EVIDENCE': 'Saved run 20261210T124413Z-f904f6a1: calibration_summary, pilot_summary, full selected '
              'histories',
  'EXPECTED_EFFECT': 'Keep original temporal resolution and scope; do not increase event count as an '
                     'objective.'},
 {'OLD_SETTING': 'AAD multiplier 2; relative magnitude 0.50; absolute count 0.50/month; absolute money '
                 'EUR100/GBP100 per month',
  'NEW_SETTING': 'RETAIN: unchanged numerical gates',
  'REASON': 'Require both a contrast exceeding twice reference AAD and a substantial relative change when '
            'interpretable; absolute minima guard small reference cases. This operational definition is not '
            'a statistical test or a domain-validated financial materiality boundary. Reviewed cases show '
            'both valid non-detection and one-dimension detection. No evidence justifies choosing another '
            'tested multiplier as more accurate. Researcher accepted retention and the documented '
            'restrictions in chat on 2026-12-10.',
  'EVIDENCE': 'Saved development alternatives: multipliers 1.5/2/2.5 yield 47/30/19 candidates; reviewed '
              'pure money case and non-detection case; no held-out calibration',
  'EXPECTED_EFFECT': 'Retain 30 candidates for the same inputs; report threshold sensitivity and unvalidated '
                     'GBP monetary adequacy.'},
 {'OLD_SETTING': 'Reference >=3 active months; >=3 count orders; >=6 money orders',
  'NEW_SETTING': 'RETAIN SCOPE: researcher accepted conservative evidence requirements in chat 2026-12-10',
  'REASON': 'Avoid presenting a sparse reference as well-described usual behaviour; do not relax support to '
            'increase coverage or detections. Assessability is distinct from stability. Researcher accepted '
            'retention and the documented restrictions in chat on 2026-12-10.',
  'EVIDENCE': '178/312 development histories wholly unassessable; selected sparse and partially assessable '
              'histories inspected against underlying orders',
  'EXPECTED_EFFECT': 'Preserve declared restricted applicability and explicit insufficient-evidence '
                     'outcomes.'}]
# CASE_ID -> {status: reviewed/ambiguous/insufficient_evidence/suspected_artifact, notes: ..., manual_observation: ...}
# Statuses below describe analyst inspection, not researcher acceptance or verified true positives.
CASE_REVIEWS = {'case-f424c07e78dcf7291501a7aa': {'status': 'ambiguous',
                                   'notes': 'Analyst review prepared with Codex, 2026-12-10, from saved '
                                            'development run 20261210T124413Z-f904f6a1; settings and '
                                            'documented restrictions accepted by the researcher in chat on '
                                            '2026-12-10. Count declines from 7 to 2.8333 orders/month; '
                                            'linked money evidence uses its own boundary one month later. '
                                            'Both subsequent follow-up contrasts are unsupported and the '
                                            'full history shows a rebound. Retain the candidate and the '
                                            'later opposite-direction event; do not describe an enduring '
                                            'decline or one exact change date.',
                                   'manual_observation': ''},
 'case-8a1611c407f8d7750ce08385': {'status': 'reviewed',
                                   'notes': 'Analyst review prepared with Codex, 2026-12-10, from saved '
                                            'development run 20261210T124413Z-f904f6a1; settings and '
                                            'documented restrictions accepted by the researcher in chat on '
                                            '2026-12-10. Six reference orders versus zero subsequent orders; '
                                            'count follow-up supports the decline. The money comparison is '
                                            'assessable but does not pass its variability criterion; a '
                                            'monetary decline is descriptive only. Average after zero orders '
                                            'is undefined. Reference activity is clustered, so the detected '
                                            'boundary is a window boundary rather than a precise cessation '
                                            'date.',
                                   'manual_observation': ''},
 'case-ccefddad7c88b234b44c6296': {'status': 'reviewed',
                                   'notes': 'Analyst review prepared with Codex, 2026-12-10, from saved '
                                            'development run 20261210T124413Z-f904f6a1; settings and '
                                            'documented restrictions accepted by the researcher in chat on '
                                            '2026-12-10. Money-only candidate: Jan-Jun 2025 total 419526.12 '
                                            'EUR versus Jul-Dec 51335.96 EUR (-87.76%); seven versus three '
                                            'orders. Count declines too but does not exceed its variability '
                                            'threshold. Average falls from 59932.30 to 17111.99 EUR/order, '
                                            'descriptively. Largest anchor-window order contributes 17.1% of '
                                            'absolute value. The Jan-Mar 2026 follow-up contrast is '
                                            'unsupported; retain the money event without a persistence '
                                            'claim.',
                                   'manual_observation': ''},
 'case-e88424590422e38866ad4013': {'status': 'insufficient_evidence',
                                   'notes': 'Analyst review prepared with Codex, 2026-12-10, from saved '
                                            'development run 20261210T124413Z-f904f6a1; settings and '
                                            'documented restrictions accepted by the researcher in chat on '
                                            '2026-12-10. Five eligible orders in the entire 24-month '
                                            'history. All 13 full window pairs are unassessable in both '
                                            'dimensions because reference activity and order support are '
                                            'insufficient. Three consecutive purchases at the observation '
                                            'end are a manually noticed pattern only, with no supported '
                                            'automatic event and no later observation. Do not label the '
                                            'customer stable or automatically activated.',
                                   'manual_observation': 'Three consecutive eligible order months in Jul-Sep '
                                                         '2026, noticed manually; not an automatic event.'},
 'case-7228e1312868a045f57a7b58': {'status': 'reviewed',
                                   'notes': 'Analyst review prepared with Codex, 2026-12-10, from saved '
                                            'development run 20261210T124413Z-f904f6a1; settings and '
                                            'documented restrictions accepted by the researcher in chat on '
                                            '2026-12-10. Six eligible orders spread over 24 months. Four '
                                            'count comparisons are assessable, but neither variability nor '
                                            'magnitude requirements are met; all money comparisons lack '
                                            'reference order support. No automatic detection therefore '
                                            'establishes neither stability nor absence of monetary change. '
                                            'Long gaps and a later zero-order period are visible '
                                            'observations only; recurring seasonality is not established by '
                                            'this short sparse history.',
                                   'manual_observation': ''},
 'case-277b2f0493e468a839c965b4': {'status': 'reviewed',
                                   'notes': 'Analyst review prepared with Codex, 2026-12-10, from saved '
                                            'development run 20261210T124413Z-f904f6a1; settings and '
                                            'documented restrictions accepted by the researcher in chat on '
                                            '2026-12-10. Both dimensions decrease and both follow-up '
                                            'contrasts support the direction. Count mean 6.6667 to 2.6667; '
                                            'money mean 318295.355 to 122489.2867 EUR/month. Largest '
                                            'anchor-window order share is 3.65%. The history contains a B '
                                            'order outside the anchor windows (anchor B_ORDERS=0); retain '
                                            'the history-level B limitation without attributing this event '
                                            'to that order. Supported aggregate follow-up does not establish '
                                            'uninterrupted persistence.',
                                   'manual_observation': ''},
 'case-f0e35947371b1f9c2bdd8c90': {'status': 'reviewed',
                                   'notes': 'Analyst review prepared with Codex, 2026-12-10, from saved '
                                            'development run 20261210T124413Z-f904f6a1; settings and '
                                            'documented restrictions accepted by the researcher in chat on '
                                            '2026-12-10. Jan-Jun 2025 contains 31 eligible orders; Jul-Dec '
                                            'has zero and all later observed months remain zero. Both '
                                            'detected dimensions have supporting follow-up, and the '
                                            'zero-order average is undefined. One excluded order is retained '
                                            'in order evidence and is not included in the monthly measures. '
                                            'This is observed cessation within the history, not verified '
                                            'churn or a causal explanation.',
                                   'manual_observation': ''},
 'case-30747f3b9eaf50047b623a54': {'status': 'reviewed',
                                   'notes': 'Analyst review prepared with Codex, 2026-12-10, from saved '
                                            'development run 20261210T124413Z-f904f6a1; settings and '
                                            'documented restrictions accepted by the researcher in chat on '
                                            '2026-12-10. Both dimensions decline: count 1.8333 to 0.5 '
                                            'orders/month and money 117303.2117 to 37484.4033 EUR/month. All '
                                            'selected orders are eligible, largest anchor-window order share '
                                            'is 10.34%, and monthly totals reconcile. A full three-month '
                                            'follow-up extends beyond the observation end; persistence is '
                                            'unassessable rather than unsupported.',
                                   'manual_observation': ''},
 'case-0d285290ee385dc1716aa9bd': {'status': 'reviewed',
                                   'notes': 'Analyst review prepared with Codex, 2026-12-10, from saved '
                                            'development run 20261210T124413Z-f904f6a1; settings and '
                                            'documented restrictions accepted by the researcher in chat on '
                                            '2026-12-10. Both dimensions decline in Sep 2025-Feb 2026 versus '
                                            'Mar-Aug 2026. The unresolved order makes Feb 2025 unavailable, '
                                            'outside this event evidence; two excluded orders remain '
                                            'excluded. All available monthly values reconcile to eligible '
                                            'orders. The history-level quality marker must not be mistaken '
                                            'for an unavailable event window. Full follow-up is unavailable '
                                            'at the observation end.',
                                   'manual_observation': ''},
 'case-041f5cd7a331170af3055060': {'status': 'reviewed',
                                   'notes': 'Analyst review prepared with Codex, 2026-12-10, from saved '
                                            'development run 20261210T124413Z-f904f6a1; settings and '
                                            'documented restrictions accepted by the researcher in chat on '
                                            '2026-12-10. Count falls from five reference orders to one '
                                            'subsequent order. Money is unassessable because five reference '
                                            'orders are below its minimum of six, despite the descriptive '
                                            'decline in recorded total. The count follow-up contrast is '
                                            'unsupported; retain the count candidate with sparse-evidence '
                                            'and persistence restrictions. An excluded order remains outside '
                                            'all measures.',
                                   'manual_observation': ''},
 'case-016de95ebdd879bbb4e1f73e': {'status': 'reviewed',
                                   'notes': 'Analyst review prepared with Codex, 2026-12-10, from saved '
                                            'development run 20261210T124413Z-f904f6a1; settings and '
                                            'documented restrictions accepted by the researcher in chat on '
                                            '2026-12-10. Both dimensions increase, with strongest linked '
                                            'count and money evidence at different boundaries (Aug and Jun '
                                            '2025 respectively). Do not combine feature rows as though they '
                                            'shared a window. Neither follow-up contrast supports the '
                                            'detected increase. Largest anchor-window order share is 3.89%; '
                                            'one excluded order is preserved in the order review evidence.',
                                   'manual_observation': ''},
 'case-58ec6029e7116ae02246b6b5': {'status': 'reviewed',
                                   'notes': 'Analyst review prepared with Codex, 2026-12-10, from saved '
                                            'development run 20261210T124413Z-f904f6a1; settings and '
                                            'documented restrictions accepted by the researcher in chat on '
                                            '2026-12-10. Count rises from 7.5 to 20 orders/month and money '
                                            'from 357430.2767 to 950508.42 EUR/month; average recorded value '
                                            'per order is approximately unchanged. One B order contributes '
                                            'to the anchor evidence under the adopted recorded-value policy. '
                                            'Largest anchor-window order share is 1.26%. Both follow-up '
                                            'contrasts are unsupported; do not claim a permanent higher '
                                            'level or realised revenue.',
                                   'manual_observation': ''},
 'case-c50567667645c68aad15e895': {'status': 'reviewed',
                                   'notes': 'Analyst review prepared with Codex, 2026-12-10, from saved '
                                            'example-data run 20261210T134904Z-921f11dd; supplements the '
                                            'previously accepted review procedure and restrictions. Oct '
                                            '2025-Mar 2026 contains six eligible orders in five active '
                                            'months; Apr-Sep 2026 contains one order, so the count mean '
                                            'falls from 1 to 0.1667 orders/month (-83.33%). Reference count '
                                            'AAD is 0.3333, and the contrast exceeds both the variability '
                                            'and magnitude gates. Money is assessable but fails its '
                                            'variability criterion despite a descriptive total decrease from '
                                            '194470.65 to 91230.43 EUR. Average value rises from 32411.775 '
                                            'to 91230.43 EUR/order; the subsequent average is based on one '
                                            'order only and is descriptive. All ten history orders are '
                                            'eligible, with no B orders or missing-quality restrictions, and '
                                            'all 24 monthly counts/totals reconcile. The largest order '
                                            'contributes 31.93% of anchor-window absolute value and 100% of '
                                            'subsequent-window value. Earlier long zero-order gaps limit '
                                            'interpretation as a structural shift. No post-comparison months '
                                            'are observed: follow-up is unavailable, not evidence against '
                                            'continuation. Do not infer churn, a permanent lower level or '
                                            'monetary trends outside the transformed examples.',
                                   'manual_observation': ''}}
validate_config(DETECTION_CONFIG)
show_table(pd.DataFrame([{"PARAMETER":key,"VALUE":str(value),"STATUS":PARAMETER_STATUS}
                         for key,value in DETECTION_CONFIG.items()]), PREVIEW_ROWS)


# ## 4 Execution
#
# ### 4.1 Verify the canonical handoff and development boundary - P3.01
#
# Inputs remain unchanged. Source/specification and reservation mismatches stop for investigation; do not delete/recreate evidence. Nonexistent or incomplete calendar months are not silently removed. The detector also rejects non-development roles at its own boundary.
#

# In[10]:


RUN_ID = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:8]
SOURCE_FINGERPRINT = source_fingerprint(SOURCE_NOTEBOOK)
inputs = load_phase2_inputs(CONFIG.data_dir, CONFIG.output_dir, EXPECTED_PHASE2_RUN_ID)
development, development_orders = inputs["development"], inputs["orders"]
# Bind stable IDs and reviews to the approved upstream data version as well as parameters.
DETECTION_CONFIG["data_version"] = inputs["phase2_record"]["run_id"]
start, end = inputs["start"], inputs["end"]
if development.empty:
    raise ValueError("No development histories; no empirical Phase 3 run can be assessed")
assert development.ROLE.eq("development").all()
assert development_orders.ROLE.eq("development").all()
display(Markdown(f"Verified Phase 2 `{EXPECTED_PHASE2_RUN_ID}`. Development only: "
                 f"{development.CUSTOMER_ID.nunique()} customers, "
                 f"{len(development[['CUSTOMER_ID','TRANSACTIONCURRENCY']].drop_duplicates())} currency histories. "
                 f"Observation: {start.date()} inclusive to {end.date()} exclusive."))


# ### 4.2 Compare and consolidate - P3.02-P3.13
#
# Within a pair, windows are adjacent and disjoint. Only full windows are enumerated. Different roll positions share observations; they are not independent replications. Counts and complete totals are summed; window averages are total/count. Relative change uses a positive, sufficiently large reference only.
#
# Each qualifying metric comparison is retained. Consolidation chooses the largest absolute count contrast first when present, otherwise the largest absolute money contrast; earliest boundary breaks ties. This priority is a convention, not a combined score. Members stay within the configured anchor radius, and shared dimensions cannot reverse direction within a group. Nearby distinct changes may remain ambiguous. Supporting boundary ranges are not confidence intervals or proven start/end dates.
#
# Each primary feature uses its strongest qualifying comparison linked to the event, or the event-anchor comparison as descriptive context when that metric did not qualify for the event. Consequently count and money feature rows can use different windows; their actual comparison IDs and dates are retained. The average, plots and order-review summaries describe the event anchor windows. Do not combine feature values from different windows as one count-total-average identity. ANCHOR_STATUS is a retained field name for the selected feature comparison status: detected means a qualifying member of this event; detected_other_event marks a qualifying comparison linked to a different event and used here only as context.
#
# Follow-up starts after each feature's comparison window. Only a fully observed disjoint window and a qualifying metric comparison linked to this event can support an additional contrast in the same direction. Missing/end-truncated follow-up stays unassessable. No continuous persistence, exact onset, recovery or completed duration is inferred.
#

# In[11]:


result = detect_changes(development, DETECTION_CONFIG)
TABLES = dict(result)
TABLES["processing_summary"] = processing_summary(result, development)
TABLES["unassessable_reasons"] = (result["comparisons"].loc[result["comparisons"].STATUS.eq("unassessable")]
    .groupby(["METRIC","REASON"]).size().rename("COUNT").reset_index())
show_table(TABLES["processing_summary"], 30)
show_table(result["events"], PREVIEW_ROWS)
show_table(result["feature_evidence"], PREVIEW_ROWS)
FIGURES = {}
status_counts = result["comparisons"].groupby(["METRIC","STATUS"]).size().unstack(fill_value=0)
fig, axis = plt.subplots(figsize=(9,4))
status_counts.plot.bar(ax=axis)
axis.set_title("Development assessability: primary metric comparisons")
axis.set_ylabel("Metric comparisons (dependent rolling windows)")
fig.tight_layout()
FIGURES["comparison_assessability"] = fig
display(fig); plt.close(fig)


# ### 4.3 Limited development checks - P3.08/P3.15
#
# The following controlled pilot cases are invented, independently described scenarios. Their event counts are diagnostic outputs, not performance scores or automatic acceptance targets. The offsetting scenario makes average-only omissions visible. Single-large-month cases are retained for review; they need not represent a sustained change.
#
# Only three alternative development settings are run: three-month windows, and AAD multipliers 1.5/2.5. Strongest additional-metric contrasts determine the joined direction; observed opposing detections remain explicitly flagged. Monthly absolute bounds remain in the same units; the shorter window reduces the corresponding window-total bound. Do not select settings by highest/lowest count. Inspect applicability, scenario failures, event timing and selected histories, then record a scientific rationale. The final Phase 6 benchmark and held-out histories remain separate.
#

# In[12]:


TABLES["pilot_summary"] = pilot_cases(DETECTION_CONFIG)
TABLES["calibration_summary"], TABLES["calibration_events"] = calibration_checks(development, DETECTION_CONFIG)
TABLES["calibration_decisions"] = pd.DataFrame(CALIBRATION_DECISIONS,
    columns=["OLD_SETTING","NEW_SETTING","REASON","EVIDENCE","EXPECTED_EFFECT"])
show_table(TABLES["pilot_summary"], 20)
show_table(TABLES["calibration_summary"], PREVIEW_ROWS)
show_table(TABLES["calibration_events"], PREVIEW_ROWS)


# ### 4.4 Taxonomy-development collection and order review - P3.14/P3.16/P3.17
#
# A bounded deterministic selection uses dimension/direction combinations, large relative changes, B/quality restrictions, limited follow-up, opposing detections and histories without automatic events, including insufficient-evidence histories. Concentration of at least half the absolute eligible value in one order is a case-selection prompt, not an exclusion or detection threshold. Customer caps prevent dominance. Full histories, orders and quality are exported for selected customers. The selection is purposive and does not estimate type prevalence or guarantee every relevant pattern is covered. Stable-ID ordering resolves ties deterministically; the initially suggested additional random component was not adopted. The purpose is case diversity rather than representative sampling.
#
# Inspect concentration, sparse activity, missing/unknown eligibility, B contributions, recurrence, borderline thresholds, grouping and currency use. The full candidate register is never filtered to match expected types. Record unsupported diversity or omitted difficult cases in taxonomy_readiness; manual observations remain explicitly manual.
#
# CASE_REVIEWS records analyst-assisted case observations and researcher acceptance in Section 3; its statuses are separate from automatic detection and do not establish verified true positives. A changed configuration may change case IDs and require new review. Monetary concentration uses absolute amounts so cancellation cannot create a misleading share. Its selection marker covers the complete eligible customer-currency history; order_review_evidence and plots use the event anchor windows (the full history for a case without an event). A history-level B/quality or concentration marker need not apply to a particular event window. limited_followup applies only to qualifying member metrics with unassessable follow-up, not to an unqualified descriptive dimension. No leave-one-large-order-out detector sensitivity is claimed; original orders remain in the adopted population, and concentration is a review diagnostic. Cross-currency counts are context only and withhold a complete value if any contributing known currency is unavailable.
#
# Selection first reserves one available case per broad group: count-only, money-only and combined automatic candidates, assessable histories without detection, and wholly unassessable histories. Only then are finer review reasons and remaining slots filled, subject to the customer cap. This prevents detailed automatic reasons from crowding out required comparison cases. Missing groups must be reported as unavailable evidence, not silently interpreted as absent behaviour.
#
# When selection changes, reconcile_case_reviews transfers only exact matching CASE_ID reviews. The case_review_reconciliation table retains reviews for cases no longer selected as not_selected; newly selected cases remain selected_unreviewed. They are exported with their supporting evidence for inspection. Such cases prevent phase completion even if the earlier researcher-confirmation flag remains set. No retired review is reassigned to a new case or silently discarded.
#

# In[13]:


selected_cases = select_cases(result, development, DETECTION_CONFIG["review_cases"], DETECTION_CONFIG["max_cases_per_customer"], development_orders)
TABLES["cases"], TABLES["case_review_reconciliation"] = reconcile_case_reviews(selected_cases, CASE_REVIEWS)
reconciliation = TABLES["case_review_reconciliation"]
new_case_count = int(reconciliation.SELECTION_STATUS.eq("selected_unreviewed").sum())
retired_review_count = int(reconciliation.SELECTION_STATUS.eq("not_selected").sum())
display(Markdown(f"Case-review reconciliation: {new_case_count} selected cases need review; "
                 f"{retired_review_count} recorded reviews belong to cases outside the current selection. "
                 "Previous reviews are preserved in the exported reconciliation table. "
                 "Unreviewed selected cases prevent phase completion, while evidence export remains available."))
for case in TABLES["cases"].itertuples(index=False):
    if pd.notna(case.EVENT_ID):
        result["events"].loc[result["events"].EVENT_ID.eq(case.EVENT_ID),"REVIEW_STATUS"] = case.REVIEW_STATUS
TABLES["order_review_evidence"] = order_review_evidence(TABLES["cases"],result["events"],development_orders)
TABLES["selected_development_profiles"], TABLES["selected_development_orders"], TABLES["selected_customer_activity_context"] = review_context(
    TABLES["cases"],development,development_orders)
for name in ("case_review_reconciliation","cases","order_review_evidence","selected_customer_activity_context"):
    show_table(TABLES[name],PREVIEW_ROWS)
for case in TABLES["cases"].head(MAX_CASE_FIGURES).itertuples(index=False):
    figure = plot_case(case,development,result["events"],start,end)
    FIGURES[case.CASE_ID] = figure
    display(figure); plt.close(figure)


# ## 5 Validation of results
#
# ### P3.09-P3.18 - software, provenance and run invariants
#
# Technical fixtures do not establish empirical method validity. Input agreement, event links, development membership, denominators and complete-window handling are checked separately. No p-values, precision, recall or F1 are computed for unlabeled empirical histories. New analytical decisions require renewed review, even if software checks pass.
#

# In[14]:


TABLES["synthetic_validation"] = technical_checks()
validate_results(result)
summary_counts = dict(zip(TABLES["processing_summary"].ITEM,TABLES["processing_summary"].COUNT))
checks = [
    ("Primary input fingerprints still match",True),
    ("All behavioural inputs are development",development.ROLE.eq("development").all() and development_orders.ROLE.eq("development").all()),
    ("One event link per original qualifying detection",len(result["event_links"])==result["comparisons"].STATUS.eq("detected").sum()),
    ("Every case belongs to development",set(TABLES["cases"].CUSTOMER_ID).issubset(set(development.CUSTOMER_ID))),
    ("Window-pair outcomes reconcile",summary_counts["window_pairs"]==sum(summary_counts[k] for k in (
        "detected_pairs","fully_assessable_no_detection_pairs","partially_assessable_no_detection_pairs","unassessable_pairs"))),
    ("Exactly two primary comparisons per pair",len(result["comparisons"])==2*summary_counts["window_pairs"]),
    ("All possible full pairs examined",summary_counts["possible_full_window_pairs"]==summary_counts["window_pairs"]),
    ("Invented software contracts",TABLES["synthetic_validation"].PASSED.all()),
]
verify_fingerprints(repository_root,inputs["input_files"])
TABLES["validation_results"] = pd.DataFrame(checks,columns=["CHECK","PASSED"])
if not TABLES["validation_results"].PASSED.all():
    raise ValueError("Phase 3 technical validation failed; do not publish")
show_table(TABLES["validation_results"],20)
show_table(TABLES["synthetic_validation"],20)


# ## 6 Findings and decisions
#
# ### Accepted method and review provenance
#
# The researcher accepted the method, numerical settings and documented restrictions on 2026-12-10. Section 3 records three parameter-retention decisions, four substantive review summaries and analyst-authored observations for the selected collection and retained historical cases. Codex inspected the saved example-data evidence; researcher acceptance is documented separately. This was not an independent second review or a detection-accuracy evaluation. The current run identifier and computed completion status are supplied by the generated run record and checklist, not by historical review prose.
#
# The observations below are a reviewed snapshot from run `20261210T130114Z-17419830`; detailed case inspection was based on the unchanged measurements in run `20261210T124413Z-f904f6a1`. They are manually documented findings and must be revisited if inputs, methods or the selected collection change. They describe the ERP-structured example data: monetary randomization does not preserve original monetary ranks or trends, so these changes do not demonstrate purchasing behaviour outside the transformed examples.
#
# ### Findings and applicability
#
# - There were 71 original qualifying metric comparisons and 30 consolidated candidate events in 27 of 312 customers in the method-development subset: 8 count-only, 8 money-only and 14 combined events. These counts do not establish precision, recall or population prevalence.
# - Of 4,056 full window pairs, 53 had a detection, 522 had two assessable dimensions without a detection, 417 had partial assessability without a detection, and 3,064 (75.5%) were wholly unassessable. At history level, 27 had events, 107 had at least one assessable comparison without an event, and 178 were wholly unassessable. Insufficient reference activity/order support dominates the restrictions; unassessable histories must not be labelled stable.
# - AAD multipliers 1.5, 2 and 2.5 with 6+6 months produced 47, 30 and 19 events. This documents consequential sensitivity, not which setting is optimal. The 3+3 configuration produced 118 events but also changes proportional reference support, consolidation radius and the window-total implication of monthly magnitude limits. It is not a one-factor comparison or evidence of better detection. The retained 6+6 design and multiplier 2 are explicit operational choices, supported by the limited checks and accepted with these restrictions. The nominal money minimum is a pragmatic safeguard rather than an economically validated materiality boundary.
# - The reviewed collection contained 12 cases from 12 customers across all five available broad groups: 10 reviewed, one ambiguous and one insufficient-evidence case. Available monthly counts and totals reconciled to selected eligible orders. The remaining 20 register candidates were not individually adjudicated; selected-case review is the declared procedure.
# - Only one history in the method-development subset uses GBP, and all selected cases use EUR. Empirical adequacy of the GBP monetary threshold is unestablished. Sparse/zero-reference restrictions, standalone average-shift omissions, limited follow-up, recurring-pattern uncertainty and unresolved B-amount semantics accompany the handoff.
#
# ### Interpretation of selected cases
#
# The cessation case CU739899618669 has 31 reference orders in Jan-Jun 2025 and zero subsequent orders in Jul-Dec 2025, with no later observed orders. This supports cessation within the observed currency history, not verified churn or a customer motive. For CU559774782528, a detected fall is followed by a rebound and a later opposite-direction candidate; follow-up does not support a sustained lower level.
#
# The pure money candidate CU699179840824 declines from 419526.12 to 51335.96 EUR across its two six-month windows. Count also declines (seven to three orders) but fails its variability criterion. One dimension is sufficient even though the other dimension also changes descriptively. Money follow-up is unsupported. CU842519755465 has five orders in 24 months and no assessable full window pair; its final three consecutive active months are a manually noticed pattern only. CU510459112971 has four assessable count comparisons without qualification and no assessable monetary comparison; it cannot establish stability.
#
# ### Phase 4 handoff and revision rules
#
# Use the complete candidate register, original links, feature evidence and reviewed collection for exploratory taxonomy construction. Preserve candidate timing uncertainty, review status, manually noticed observations and all applicability restrictions. Candidate dimensions are not final taxonomy types; keep candidates that do not fit anticipated types. Missing diversity is not evidence that a type does not exist.
#
# The retained detector is not the full later-phase method freeze. Changes to inputs, numerical settings, detection, consolidation or selected cases require justification, versioning and the relevant verification/review. Record retained or revised settings in CALIBRATION_DECISIONS; reconcile CASE_REVIEWS against the generated collection; unmatched historical reviews remain in case_review_reconciliation and do not approve newly selected cases. Regenerated outputs receive their actual new run record. Do not edit completed export manifests to make them match revised source. Freeze taxonomy, assignment and description rules before final evaluation; the reserved evidence and predeclared B-exclusion sensitivity remain later work.
#
# ### Additional selected-case inspection: run 20261210T134904Z-921f11dd
#
# The corrected selection introduced case-c50567667645c68aad15e895 (CU602478734397) and retired one previously reviewed case from the current collection. Exact-match reviews were retained, the retired review remained in case_review_reconciliation, and the introduced case initially kept the completion criterion false. All 17 code cells completed without error; the source fingerprint, 22 input hashes, 73 manifest entries and 17 reusable-artifact references matched at inspection.
#
# The additional case has six reference orders in Oct 2025-Mar 2026 and one subsequent order in Apr-Sep 2026 (-83.33%). Its count contrast passes the declared gates. The monetary contrast is assessable but does not pass its variability criterion. The subsequent average is based on one order; no later follow-up months exist. All 24 monthly counts and totals reconcile with the ten eligible orders in the full selected history. CASE_REVIEWS now records this analyst inspection without transferring a retired review or changing the accepted detection settings. The unselected historical review is preserved; no new candidate or taxonomy type is introduced by this review.
#

# In[15]:


TABLES["researcher_review"] = pd.DataFrame([dict(TOPIC=key,ASSESSMENT=value or None,
    REVIEWED=bool(RESEARCHER_REVIEW_CONFIRMED and value.strip())) for key,value in RESEARCHER_REVIEW.items()])
show_table(TABLES["researcher_review"],20)
if PARAMETER_STATUS == "calibrated" and not CALIBRATION_DECISIONS:
    raise ValueError("Calibrated status requires a recorded retention/change decision and evidence")
display(Markdown(f"Parameter status: **{PARAMETER_STATUS}**; researcher confirmation: **{RESEARCHER_REVIEW_CONFIRMED}**. "
                 "Quantities above describe the analysed subset of example data only."))


# ## 7 Exports and report
#
# Publish through configured roots only. Reusable linked CSV/Parquet/schema evidence belongs under CONFIG.data_dir / processed/phase3_evidence/current. The complete review/report bundle belongs under CONFIG.output_dir / phase3/current. The candidate tables in both locations have identical bytes. Each reusable run reference identifies its matching report by run ID, so current and archive locations do not create stale report links. The reusable run reference and report run record bind configuration, source fingerprint and upstream versions.
#
# CSV is UTF-8/semicolon with dates, exact Decimal text and empty missing fields. Explicit Arrow schemas preserve empty/all-null columns, identifiers, nulls and monetary precision; every export is reloaded and compared. The entire reusable/current bundles are staged, verified and replaced with rollback for ordinary replacement errors. No filesystem-wide atomicity or concurrent-writer safety is claimed.
#
# No Phase 1/2 files are written. Archive creation is manual, never an automatic fallback. Supported user-run commands after reviewing a run:
#
# ```bash
# .venv/bin/python -B setup/archive_snapshot.py --target phase3-outputs
# .venv/bin/python -B setup/archive_snapshot.py --target phase3-evidence
# ```
#
# Use --overwrite only when deliberately replacing an existing snapshot. Preserve both targets for a coherent review snapshot. Agent execution does not create empirical results, snapshots, docsite output or raw mirrors.
#
# If a decimal column exceeds Arrow decimal256 fixed-scale capacity, it is stored losslessly as text with `logical_type=decimal-text` in Parquet field metadata and the schema sidecar. `read_typed` verifies both formats and restores Decimal values, including their original exponent. Downstream consumers must use this reader or explicitly honour the logical type; a plain Parquet read returns text for such fields. Detection arithmetic and thresholds are unaffected.
#

# In[16]:


record = dict(run_id=RUN_ID,executed_at_utc=datetime.now(timezone.utc).isoformat(),
    phase2_run_id=inputs["phase2_record"]["run_id"],phase1_run_id=inputs["phase2_record"]["phase1_run_id"],
    source_notebook=SOURCE_NOTEBOOK.relative_to(repository_root).as_posix(),source_notebook_sha256=SOURCE_FINGERPRINT,
    source_fingerprint_scope="Ordered authored Markdown/code cells; outputs and execution counters excluded",
    input_files=inputs["input_files"],observation_start=str(start.date()),observation_end_exclusive=str(end.date()),
    policy_version=inputs["phase2_record"]["policy_version"],B_limitation=inputs["phase2_record"]["B_limitation"],
    evidence_directory=inputs["phase2_record"]["evidence_directory"],
    reusable_directory=(CONFIG.data_dir/"processed/phase3_evidence/current").relative_to(repository_root).as_posix(),
    parameter_status=PARAMETER_STATUS,review_confirmed=RESEARCHER_REVIEW_CONFIRMED,researcher_review=RESEARCHER_REVIEW,
    figure_names=list(FIGURES),packages={name:version(name) for name in ("pandas","pyarrow","matplotlib","ipykernel")},
    final_evaluation_released=False)
report_text = phase3_report(TABLES,record,DETECTION_CONFIG,CONFIG.output_dir,repository_root)
artifact_directory,published_record = publish_phase3(CONFIG.data_dir,CONFIG.output_dir,TABLES,FIGURES,record,report_text,DETECTION_CONFIG)
report_link = (artifact_directory/"phase3_report.md").relative_to(repository_root).as_posix()
display(Markdown(f"Output directory: `{artifact_directory.relative_to(repository_root).as_posix()}`. "
                 f"[Open Phase 3 report]({report_link}). Round trips verified: {published_record['roundtrip_verified']}."))


# ## 8 Completion and handoff
#
# ### P3.19 - evidence and researcher confirmation
#
# The six framework criteria are linked below to the checks, calibration documentation and case review. The verified run cited in Section 6 met them and had researcher confirmation. The generated checklist below remains authoritative for each execution: publication alone is insufficient, and zero events are not by themselves a failure. Record usable or explicitly restricted taxonomy evidence without requiring a target event count.
#
# **Execution after revisions:** save the source, choose the project interpreter, restart the kernel and Run All. For unchanged reviewed inputs and cases, retain the recorded acceptance. If selected IDs or evidence change, reconcile the review records and any affected conclusions before confirming that execution. A changed selection does not abort evidence publication: matching reviews are retained, historical unselected reviews are documented in case_review_reconciliation, and new cases remain unreviewed. The completion checklist remains false until the selected cases have substantive review notes; do not copy retired reviews onto new case IDs.
#
# **Phase 4 input:** detection_specification.json, events, event_links, comparisons, feature_evidence and cases, plus selected profile/order/context evidence and the reviewed report. Preserve actual feature-window dates, event links, review provenance and quality limits. Twenty unselected candidates in the reviewed snapshot remain unreviewed without becoming additional Phase 3 review requirements. Taxonomy design and final detection/assignment/description freeze, independent event matching and evaluation remain subsequent work.
#

# In[17]:


completion = read_typed(artifact_directory/"tables/completion_checklist")
display(completion)
display(Markdown(f"**Phase 3 completion supported: {published_record['phase_complete']}**. "
    "Technical verification, empirical calibration, researcher review and final evaluation release are distinct. "
    f"[Open report]({report_link})"))
