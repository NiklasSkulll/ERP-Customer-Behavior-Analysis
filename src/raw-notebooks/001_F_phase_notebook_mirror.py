#!/usr/bin/env python
# coding: utf-8

# # Phase 1 - Familiarise yourself with the data and assess its suitability
# 
# ## 1 Purpose and context
# 
# This notebook implements **[FUUCCE Phase 1](docs/framework/fuucce_framework.md#phase-1---familiarise-yourself-with-the-data-and-assess-its-suitability)** and **[backlog P1.01–P1.18](BACKLOG.md#phase-1---familiarise-yourself-with-the-data-and-assess-its-suitability)**.
# It assesses whether the ERP extracts support customer-level comparisons of ordering
# activity and recorded net order values over 24 months. It produces the six assessment
# outputs and actionable preparation recommendations for Phase 2.
# 
# **Example data and ERP analysis:** This notebook demonstrates the Phase 1 analysis
# using example data in the documented ERP schema. The domain checks and calculations
# follow the intended analysis procedure of the bachelor's thesis. All results refer
# to the dataset loaded for the current run.
# 
# The [main research question](docs/project/bachelor_thesis_project_plan.md#12-research-question) asks which significant purchasing changes can be detected,
# typed and described explainably. Phase 1 establishes data support for the [sub questions](docs/project/bachelor_thesis_project_plan.md#13-sub-questions) **SQ1** (detection),
# development/evaluation boundaries for **SQ2** (taxonomy) and **SQ3** (assignment), and
# traceability and interpretation limits for **SQ4** (descriptions). It does not answer
# those questions empirically, detect events or establish change types.
# 
# > **Authoritative sources:**
# >- [Project plan](docs/project/bachelor_thesis_project_plan.md)
# >- [Framework, Phase 1](docs/framework/fuucce_framework.md#phase-1---familiarise-yourself-with-the-data-and-assess-its-suitability)
# >- [Data description](docs/project/data_description.md)
# >- [Notebook template](docs/project/notebook_template.md)
# >- [Backlog](BACKLOG.md)
# >
# > **Outside the scope:** Product, quantity, assortment, price and discount analyses.
# 
# **Run status:** saved outputs describe the last execution. After source changes or raw
# Parquet updates, restart the kernel and rerun to refresh them. Phase completion requires
# actual findings and researcher review.
# 
# **Assessment scope:** This completed Phase 1 notebook preserves the provisional population used for its suitability assessment. Its provisional treatment of B orders as unresolved and its status recommendations describe that phase, not the subsequently adopted Phase 2 primary policy. [Phase 2](src/notebooks/002_U_phase_notebook.ipynb) includes otherwise eligible B orders using stored amounts with an explicit semantic limitation and preserves unknown-status restrictions. The original reservation remains authoritative for both phases.
# 

# ## 2 Inputs and prerequisites
# 
# Four documented raw Parquet sources are loaded from `CONFIG.data_dir / "raw"`:
# 
# | Source | Row meaning | Expected key / relationship |
# | --- | --- | --- |
# | `001_order_header_pos_data.parquet` | Order item with repeated header attributes | `SALESORDER` + `SALESORDERITEM`; consistent header per order |
# | `002_customer_master_data.parquet` | Customer snapshot with industry | unique non-null `CUSTOMER` |
# | `003_order_sddocumentreason_mapping.parquet` | Order reason description | unique non-null `SDDOCUMENTREASON` |
# | `004_customer_industry_mapping.parquet` | Industry description | unique non-null `INDUSTRY` |
# 
# There is no preceding phase. Source hashes, software versions and specification hashes
# identify each run. Original extracts remain unchanged. Identifiers/codes must already
# be strings in Parquet; numeric conversion can irreversibly lose leading zeros. Decimal
# amounts must be textual, integer or Decimal, with a verified decimal mark and no thousands
# separators. Float amounts are rejected because source precision cannot be recovered.
# Only blank/whitespace strings are normalised to missing; literal `NULL`/`NA` codes remain
# visible and require an explicit source decision.
# 
# **Before a substantive run:** fill the configuration below from extraction evidence.
# Prepare the four raw Parquet files before opening this notebook, using
# `uv run --locked python setup/csv_to_parquet.py --folder raw` from the repository root.
# The notebook loads raw inputs exclusively from Parquet and does not convert or read raw CSVs.
# Conversion success alone does not establish schema preservation; the structural checks
# below validate identifiers and monetary representations before analysis.
# Dates are inclusive start / exclusive end, exactly 24 months. Declare each month's
# coverage independently of purchases. Missing months in the map mean **unknown**.
# Document prior exposure before reserving customers. No behavioural analysis runs until
# the evidence manifest is persisted and the consequential configuration/structural checks pass.
# General structural checks cover all extracts; behavioural tables/plots use development customers only.
# 
# This source notebook uses the example configuration. Private production copies use
# separate protected paths and a separate kernel as described in the notebook template.
# Keep private-run outputs in those paths.
# 
# The analysis interval is October 2024 through September 2026. The user confirmed
# that all orders in these 24 calendar months are included, so these months are marked
# covered. Eligibility and monetary assessability are checked separately; unresolved
# statuses or missing required amounts can still restrict complete comparisons. The user
# confirmed structural-only prior exposure and the documented provisional eligibility
# rules. No customer, sales-order-type or status filters are reported.
# 

# ## 3 Configuration
# 
# Use the explicit public example profile. Start Jupyter from the repository root or a
# subdirectory. In a user-managed private copy, change both the discovery filename and
# import to the production profile and restart the kernel.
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
    raise FileNotFoundError(f"src/config/example.py was not found relative to {cwd}.")
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))
from config.example import CONFIG


# In[2]:


# Supplied extraction information: purchase extrema do not prove complete coverage.
OBSERVATION_START = "2024-10-01"  # inclusive; interval completeness confirmed by user
OBSERVATION_END = "2026-10-01"    # exclusive
OBSERVATION_WINDOW_BASIS = "User confirmed that all orders in 2024-10-01 inclusive to 2026-10-01 exclusive are included; the interval covers 24 complete calendar months."
EXTRACTION = {
    "source_formats": "Observed CSV: UTF-8, semicolon delimiter, DD.MM.YYYY dates, decimal-point amounts with two decimal places, empty missing fields. Raw Parquet preserves text.",
    "filters": "User reports no customer, sales-order-type or status filters.",
    "coverage_evidence": "User confirmed that all orders from 2024-10-01 through 2026-09-30 are included. A customer-month without orders represents no recorded orders, rather than a missing extract period.",
    "snapshot_limitations": "Customer industry and order statuses are extract snapshots, not verified historical assignments.",
}
# Coverage applies only to the explicitly confirmed interval; reassess when inputs/bounds change.
MONTH_COVERAGE = {
    "2024-10-01": "covered",
    "2024-11-01": "covered",
    "2024-12-01": "covered",
    "2025-01-01": "covered",
    "2025-02-01": "covered",
    "2025-03-01": "covered",
    "2025-04-01": "covered",
    "2025-05-01": "covered",
    "2025-06-01": "covered",
    "2025-07-01": "covered",
    "2025-08-01": "covered",
    "2025-09-01": "covered",
    "2025-10-01": "covered",
    "2025-11-01": "covered",
    "2025-12-01": "covered",
    "2026-01-01": "covered",
    "2026-02-01": "covered",
    "2026-03-01": "covered",
    "2026-04-01": "covered",
    "2026-05-01": "covered",
    "2026-06-01": "covered",
    "2026-07-01": "covered",
    "2026-08-01": "covered",
    "2026-09-01": "covered",
}
DATE_FORMAT = "%d.%m.%Y"       # observed raw CSV format; preserved by raw text conversion
DECIMAL_MARK = "."            # "," also supported; no thousands separators
ERP_POLICY_CONFIRMED = True    # user confirmed documented provisional rules; B stays unresolved
VERIFIED_EXCLUDED_REASONS = {} # {"code": "verified out-of-scope business meaning + evidence"}

# Declare all earlier behavioural exposure, including exploration outside this notebook.
PRIOR_EXPOSURE = "User confirmed only structural checks before this assessment; no individual customer histories or purchasing patterns inspected."
PRIOR_EXPOSED_CUSTOMERS = set()# known previously explored IDs; force these into development
ALL_CUSTOMERS_PREVIOUSLY_EXPOSED = False
SPLIT_SEED = 42
EVALUATION_FRACTION = 0.20     # a design choice, not a population performance guarantee
WINDOW_MONTHS = (1, 3, 6)     # support diagnostics only, not adopted detection parameters
MAX_SELECTED_CUSTOMERS = 6
EXPORT_ARTIFACTS = True        # evidence reservation is mandatory even if this is False

# Prepared interpretation of the agreed rules; confirm only after reviewing sections 5–8.
# Confirmation completes an assessment, not proof of complete coverage or Phase 2 readiness.
RESEARCHER_REVIEW_CONFIRMED = True
RESEARCHER_REVIEW = {
    "structure_and_relationships": "Use one consistently represented SALESORDER, with its header amount retained once. Collapse only identical full rows; verify unique mapping keys and left joins. Preserve originals and otherwise usable orders with missing context.",
    "coverage_and_eligibility": "The user reports no customer/type/status filters. The user explicitly confirmed complete inclusion of orders throughout the declared 24-month interval; all 24 months are marked covered on that basis. Apply the agreed OR/A rule, exclude C, keep B and unknown rejection statuses unresolved, and distinguish no recorded orders from zero eligible orders affected by excluded or unresolved statuses.",
    "development_findings": "Use overall/industry summaries and varied selected development histories to assess suitability. Keep sparse customers, including those with at most two eligible orders, and distinguish low activity, excluded-only records and insufficient evidence. Aggregate concentration cannot establish an individual change.",
    "measures_and_comparison_support": "Distinct eligible orders, once-per-order amounts and total/count averages describe the observed inventory. Complete monthly measures and comparisons remain unavailable where coverage or eligibility is unresolved. The three measures are dependent; monetary histories remain currency-specific.",
    "phase2_recommendations_and_blockers": "Adopt the documented parsing, duplicate, join, eligibility and missing-value rules. Carry the user-confirmed coverage into Phase 2, reassess it if the source scope changes, and settle partially rejected amount treatment before primary profiles. Select evidence thresholds/windows on development evidence in Phase 3; do not impose an arbitrary customer-wide activity cutoff now.",
    "evidence_roles_and_independence": "Reuse the persisted customer-level reservation with all currencies together. Development findings must not inspect reserved evaluation behaviour. Freeze preparation, detection, taxonomy and description rules before final evaluation; overlapping comparisons are dependent.",
}


# ### Implementation helpers
# 
# Helpers keep the procedures reusable for Phase 2. They do not load files when defined.
# Money is parsed with `Decimal`: totals preserve source precision, averages use at least
# 50 significant digits, and rounding to binary float is confined to plots.
# Repeated source headers must agree **before** one row per order is retained. Conflicting
# orders are quarantined; complete duplicate reference rows are explicitly collapsed and counted; conflicting assignments for a key still fail.
# All left joins validate cardinality and exclude missing right-side keys.
# 

# In[3]:


import csv
import hashlib
import json
import platform
from os.path import normpath
from urllib.parse import quote
import re
from datetime import date, datetime, timezone
from decimal import Decimal, InvalidOperation, localcontext
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import pyarrow as pa
import pyarrow.csv as pacsv
import pyarrow.parquet as pq
from IPython.display import display, Markdown

SOURCE_SPEC = {
    'orders': ('001_order_header_pos_data', [
        'SALESORDER','SALESORDERTYPE','OVERALLSDPROCESSSTATUS','SDDOCUMENTREASON',
        'OVERALLSDDOCUMENTREJECTIONSTS','SALESORDERDATE','SOLDTOPARTY',
        'TOTALNETAMOUNT','TRANSACTIONCURRENCY','SALESORDERITEM']),
    'customers': ('002_customer_master_data', ['CUSTOMER','INDUSTRY']),
    'reasons': ('003_order_sddocumentreason_mapping', ['SDDOCUMENTREASON','SDDOCUMENTREASON_TEXT']),
    'industries': ('004_customer_industry_mapping', ['INDUSTRY','INDUSTRY_TEXT']),
}
HEADERS = [c for c in SOURCE_SPEC['orders'][1] if c != 'SALESORDERITEM']
PROFILE_KEY = ['CUSTOMER_ID','PERIODSTART','TRANSACTIONCURRENCY']
MEASURES = ['ORDERCOUNT','TOTALORDERNETVALUE','AVGORDERNETVALUE']


def exact_sum(values):
    values = list(values)
    if not values:
        return Decimal(0)
    # Align coefficients at their smallest exponent, allowing carries in the sum.
    exponent = min(v.as_tuple().exponent for v in values)
    digits = max(len(v.as_tuple().digits) + v.as_tuple().exponent - exponent for v in values)
    with localcontext() as ctx:
        ctx.prec = max(50, digits + len(str(len(values))) + 2)
        return sum(values, Decimal(0))


def average(total, count):
    if pd.isna(total) or pd.isna(count) or count == 0:
        return None
    # Non-terminating averages use 50 significant digits; sums retain source precision.
    with localcontext() as ctx:
        ctx.prec = max(50, len(total.as_tuple().digits) + 10)
        return total / Decimal(int(count))


def sha256_file(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def input_inventory(tables):
    records = []
    for name, frame in tables.items():
        for col in frame:
            values = frame[col]
            text = values.astype('string')
            records.append(dict(SOURCE=name, FIELD=col, ROWS=len(frame),
                                OBSERVED_DTYPE=str(values.dtype),
                                NULLS=int(values.isna().sum()),
                                EMPTY_OR_WHITESPACE=int(text.str.fullmatch(r'\s*').fillna(False).sum()),
                                LITERAL_NULL_TOKENS=int(text.isin(['NULL','null','NaN','None','NA']).sum()),
                                DISTINCT_NON_NULL=int(values.nunique())))
    return pd.DataFrame(records)


def safe_left_join(left, right, left_key, right_key):
    # Unlike pandas' default merge, a missing key must not match another missing key.
    right = right[right[right_key].notna()].copy()
    if right[right_key].duplicated().any():
        raise ValueError(f'Non-unique lookup key: {right_key}')
    result = left.merge(right, how='left', left_on=left_key, right_on=right_key,
                        validate='many_to_one', sort=False)
    if len(result) != len(left):
        raise ValueError('Join changed order count')
    return result


def parse_amount(value, decimal_mark):
    if pd.isna(value):
        return None
    if isinstance(value, float):
        raise TypeError('Binary floating money cannot establish original monetary precision')
    if isinstance(value, Decimal):
        return value if value.is_finite() else None
    text = str(value).strip()
    pattern = r'[+-]?\d+(?:' + re.escape(decimal_mark) + r'\d+)?'
    if not re.fullmatch(pattern, text):
        return None
    try:
        result = Decimal(text.replace(decimal_mark, '.'))
    except InvalidOperation:
        return None
    return result if result.is_finite() else None


def prepare_sources(tables, date_format, decimal_mark):
    if decimal_mark not in ('.', ','):
        raise ValueError('Set one explicit decimal mark; thousands separators are unsupported')
    clean = {}
    full_source_rows = {}
    for name, (_, required) in SOURCE_SPEC.items():
        frame = tables[name].copy()
        missing = set(required) - set(frame)
        if missing:
            raise ValueError(f'{name}: missing fields {sorted(missing)}')
        for col in required:
            if col not in ('SALESORDERDATE','TOTALNETAMOUNT'):
                # Refuse to manufacture leading zeros after upstream numeric inference.
                nonnull = frame[col].dropna()
                if any(not isinstance(v,str) for v in nonnull):
                    raise TypeError(f'{name}.{col}: expected string identifiers/codes/text in Parquet')
                frame[col] = frame[col].astype('string').str.strip().replace('',pd.NA)
        full_source_rows[name] = frame
        clean[name] = frame[required]
    # Collapse only complete duplicate reference rows after documented normalisation.
    # Distinct assignments for one key remain an error; source tables are never modified.
    duplicate_counts = {}
    for source in ('customers','reasons','industries'):
        duplicate_mask = full_source_rows[source].duplicated()
        duplicate_counts[source] = int(duplicate_mask.sum())
        clean[source] = clean[source].loc[~duplicate_mask].copy()
    raw = clean['orders']
    duplicate_mask = full_source_rows['orders'].duplicated()
    exact_item_duplicates = int(duplicate_mask.sum())
    working_raw = raw.loc[~duplicate_mask].copy()
    for key, source in [('CUSTOMER','customers'),('SDDOCUMENTREASON','reasons'),('INDUSTRY','industries')]:
        keys = clean[source][key]
        if keys.dropna().duplicated().any():
            raise ValueError(f'{source}: multiple {key} rows remain after exact-row duplicate removal; inspect differing source fields')
    # Compare every source header before parsing; missing versus present is a conflict.
    conflict_rows = []
    for oid, group in working_raw[working_raw.SALESORDER.notna()].groupby('SALESORDER',sort=False):
        for field in HEADERS[1:]:
            if group[field].nunique(dropna=False) > 1:
                conflict_rows.append(dict(SALESORDER=oid,FIELD=field,DISTINCT_VALUES=group[field].nunique(dropna=False)))
    conflicts = pd.DataFrame(conflict_rows, columns=['SALESORDER','FIELD','DISTINCT_VALUES'])
    blocked_ids = set(conflicts.SALESORDER)
    represented = working_raw[working_raw.SALESORDER.notna() & ~working_raw.SALESORDER.isin(blocked_ids)].drop_duplicates('SALESORDER')[HEADERS].copy()
    issues = []
    for field in ('SALESORDERDATE','TOTALNETAMOUNT'):
        parsed = []
        for idx, value in represented[field].items():
            if field == 'SALESORDERDATE':
                result = pd.NaT
                if not pd.isna(value):
                    if isinstance(value,(date,datetime,pd.Timestamp)):
                        result = pd.Timestamp(value)
                        if result.tzinfo is not None or result != result.normalize():
                            result = pd.NaT
                    else:
                        result = pd.to_datetime(str(value).strip(),format=date_format,errors='coerce',exact=True)
            else:
                result = parse_amount(value,decimal_mark)
            if pd.isna(result):
                issues.append(dict(SALESORDER=represented.loc[idx,'SALESORDER'],FIELD=field,
                                   ISSUE='missing' if pd.isna(value) or str(value).strip()=='' else 'invalid'))
            parsed.append(result)
        represented[field] = pd.to_datetime(parsed) if field == 'SALESORDERDATE' else pd.Series(parsed,index=represented.index,dtype=object)
    before = represented.copy()
    orders = safe_left_join(represented,clean['customers'],'SOLDTOPARTY','CUSTOMER')
    orders = safe_left_join(orders,clean['reasons'],'SDDOCUMENTREASON','SDDOCUMENTREASON')
    orders = safe_left_join(orders,clean['industries'],'INDUSTRY','INDUSTRY')
    orders['SALESORDERTYPE_TEXT'] = orders.SALESORDERTYPE.map({'OR':'Auftrag'})
    orders['OVERALLSDPROCESSSTATUS_TEXT'] = orders.OVERALLSDPROCESSSTATUS.map({'A':'Offen','B':'In Bearbeitung','C':'Erledigt'})
    orders['OVERALLSDDOCUMENTREJECTIONSTS_TEXT'] = orders.OVERALLSDDOCUMENTREJECTIONSTS.map({'A':'Nichts abgesagt','B':'Teilweise abgesagt','C':'Alles abgesagt'})
    pd.testing.assert_frame_equal(before[HEADERS].reset_index(drop=True),orders[HEADERS].reset_index(drop=True))
    relationships = pd.DataFrame([
        dict(RELATION='orders → customers', UNMATCHED_ORDERS=int(orders.CUSTOMER.isna().sum()), MISSING_SOURCE_KEYS=int(orders.SOLDTOPARTY.isna().sum())),
        dict(RELATION='orders → reasons', UNMATCHED_ORDERS=int((orders.SDDOCUMENTREASON.isna() | ~orders.SDDOCUMENTREASON.isin(clean['reasons'].SDDOCUMENTREASON.dropna())).sum()), MISSING_SOURCE_KEYS=int(orders.SDDOCUMENTREASON.isna().sum())),
        dict(RELATION='orders → industry', UNMATCHED_ORDERS=int((orders.INDUSTRY.isna() | ~orders.INDUSTRY.isin(clean['industries'].INDUSTRY.dropna())).sum()), MISSING_SOURCE_KEYS=int(orders.INDUSTRY.isna().sum())),
    ])
    structural = pd.DataFrame([
        dict(CHECK='item rows',COUNT=len(raw)),
        dict(CHECK='exact duplicate item rows (surplus)',COUNT=exact_item_duplicates),
        dict(CHECK='item rows after exact duplicate removal',COUNT=len(working_raw)),
        dict(CHECK='distinct identified orders',COUNT=raw.SALESORDER.nunique()),
        dict(CHECK='distinct identified customers',COUNT=raw.SOLDTOPARTY.nunique()),
        dict(CHECK='distinct identified order/item combinations',COUNT=len(raw[['SALESORDER','SALESORDERITEM']].dropna().drop_duplicates())),
        dict(CHECK='duplicate order/item rows (all occurrences)',COUNT=int(raw.duplicated(['SALESORDER','SALESORDERITEM'],keep=False).sum())),
        dict(CHECK='missing order IDs: source rows',COUNT=int(raw.SALESORDER.isna().sum())),
        dict(CHECK='missing item IDs: source rows',COUNT=int(raw.SALESORDERITEM.isna().sum())),
        dict(CHECK='conflicting orders quarantined',COUNT=len(blocked_ids)),
        dict(CHECK='reliably represented orders',COUNT=len(orders)),
    ])
    lookup_quality = pd.DataFrame([
        dict(SOURCE=source,KEY=key,SOURCE_ROWS=len(tables[source]),
             EXACT_DUPLICATE_ROWS_REMOVED=duplicate_counts[source],
             ROWS_AFTER_EXACT_DEDUP=len(clean[source]),MISSING_KEYS=int(clean[source][key].isna().sum()),
             UNIQUE_NON_NULL=clean[source][key].nunique())
        for source,key in [('customers','CUSTOMER'),('reasons','SDDOCUMENTREASON'),('industries','INDUSTRY')]
    ])
    return dict(orders=orders,clean=clean,header_conflicts=conflicts,structural=structural,
                relationships=relationships,lookup_quality=lookup_quality,
                parse_issues=pd.DataFrame(issues,columns=['SALESORDER','FIELD','ISSUE']))


def display_table_preview(name, table, max_rows=8):
    """Show a bounded preview without changing the table used for exports."""
    display(Markdown(f"**{name}** - preview: {min(len(table), max_rows):,} of {len(table):,} rows"),
            table.head(max_rows))


def repository_path(path, root):
    """Format a repository path without exposing the workstation prefix; no file reads."""
    root = Path(normpath(root))
    path = Path(path)
    if not path.is_absolute():
        path = root / path
    try:
        return Path(normpath(path)).relative_to(root).as_posix()
    except ValueError:
        raise ValueError("Cannot publish a path outside the repository root") from None


def repository_error(error, root):
    """Keep a caught error's details while removing its repository-location prefix."""
    root = Path(root)
    return (str(error).replace(str(root) + "/", "")
            .replace(str(root) + "\\", "")
            .replace(str(root), "."))


# In[4]:


def reserve_evidence(customers, seed, fraction):
    if not 0 < fraction < 1:
        raise ValueError('Evaluation fraction must lie between 0 and 1')
    rows = []
    for customer in sorted(set(c for c in customers if not pd.isna(c))):
        digest = hashlib.sha256(f'fuucce-customer-v1:{seed}:{customer}'.encode()).hexdigest()
        role = 'evaluation' if int(digest,16) / 2**256 < fraction else 'development'
        rows.append(dict(CUSTOMER_ID=customer,ROLE=role,ASSIGNMENT_SHA256=digest))
    return pd.DataFrame(rows,columns=['CUSTOMER_ID','ROLE','ASSIGNMENT_SHA256']).astype('string')


def assess_orders(orders, excluded_reasons):
    result = orders.copy()
    statuses,reasons = [],[]
    for row in result.to_dict('records'):
        kind,rejection,process,reason = [row[c] for c in ('SALESORDERTYPE','OVERALLSDDOCUMENTREJECTIONSTS','OVERALLSDPROCESSSTATUS','SDDOCUMENTREASON')]
        if pd.notna(rejection) and rejection == 'C':
            state,why = 'excluded','fully_rejected_C'
        elif pd.notna(reason) and reason in excluded_reasons:
            state,why = 'excluded',f'verified_reason:{reason}: {excluded_reasons[reason]}'
        elif pd.isna(kind) or kind != 'OR':
            state,why = 'unresolved','document_type_not_verified'
        elif pd.isna(rejection) or rejection not in ('A','B','C'):
            state,why = 'unresolved','rejection_status_unknown'
        elif rejection == 'B':
            state,why = 'unresolved','partially_rejected_amount_semantics'
        elif pd.isna(process) or process not in ('A','B','C'):
            state,why = 'unresolved','processing_status_unknown'
        else:
            state,why = 'eligible','provisional_OR_rejection_A'
        statuses.append(state)
        reasons.append(why)
    result['ELIGIBILITY'] = pd.Series(statuses,index=result.index,dtype='string')
    result['ELIGIBILITY_REASON'] = pd.Series(reasons,index=result.index,dtype='string')
    return result


def monthly_profiles(orders, start, end, coverage):
    months = pd.date_range(start.normalize().replace(day=1),end-pd.Timedelta(days=1),freq='MS')
    in_scope = orders[orders.SALESORDERDATE.ge(start) & orders.SALESORDERDATE.lt(end)].copy()
    if in_scope[['SOLDTOPARTY','SALESORDERDATE','TRANSACTIONCURRENCY']].isna().any().any():
        raise ValueError('Unassignable orders cannot be interpreted as zero activity')
    in_scope['PERIODSTART'] = in_scope.SALESORDERDATE.dt.to_period('M').dt.to_timestamp()
    pairs = in_scope[['SOLDTOPARTY','TRANSACTIONCURRENCY']].drop_duplicates()
    groups = {k:g for k,g in in_scope.groupby(['SOLDTOPARTY','TRANSACTIONCURRENCY','PERIODSTART'],dropna=False)}
    rows = []
    for customer,currency in pairs.itertuples(index=False,name=None):
        customer_orders = in_scope[in_scope.SOLDTOPARTY.eq(customer) & in_scope.TRANSACTIONCURRENCY.eq(currency)]
        industry = customer_orders.INDUSTRY.iloc[0]
        industry_text = customer_orders.INDUSTRY_TEXT.iloc[0]
        for month in months:
            group = groups.get((customer,currency,month),in_scope.iloc[:0])
            elig = group[group.ELIGIBILITY.eq('eligible')]
            unresolved = int(group.ELIGIBILITY.eq('unresolved').sum())
            status = coverage.get(month.strftime('%Y-%m-%d'),'unknown')
            if status not in ('covered','incomplete','unknown'):
                raise ValueError(f'Invalid coverage status: {status}')
            if month < start or month + pd.offsets.MonthBegin(1) > end:
                status = 'incomplete'
            observed_total = None if elig.TOTALNETAMOUNT.isna().any() else exact_sum(elig.TOTALNETAMOUNT)
            recorded_total = None if group.TOTALNETAMOUNT.isna().any() else exact_sum(group.TOTALNETAMOUNT)
            assessable = status == 'covered' and unresolved == 0
            total = observed_total if assessable else None
            count = len(elig) if assessable else None
            amounts = list(elig.TOTALNETAMOUNT.dropna())
            absolute = exact_sum([v.copy_abs() for v in amounts])
            dominance = average(max([v.copy_abs() for v in amounts],default=Decimal(0)),1)
            with localcontext() as ctx:
                ctx.prec=50
                share = dominance/absolute if absolute else None
            rows.append(dict(CUSTOMER_ID=customer,PERIODSTART=month,TRANSACTIONCURRENCY=currency,
                             INDUSTRY=industry,INDUSTRY_TEXT=industry_text,COVERAGE=status,
                             RECORDED_ORDERCOUNT=len(group),ELIGIBLE_ORDERCOUNT=len(elig),
                             OBSERVED_RECORDED_TOTALNETAMOUNT=recorded_total,
                             MISSING_RECORDED_AMOUNT_ORDERS=int(group.TOTALNETAMOUNT.isna().sum()),
                             EXCLUDED_ORDERCOUNT=int(group.ELIGIBILITY.eq('excluded').sum()),
                             UNRESOLVED_ORDERCOUNT=unresolved,MISSING_AMOUNT_ORDERS=int(elig.TOTALNETAMOUNT.isna().sum()),
                             OBSERVED_ELIGIBLE_TOTAL=observed_total,
                             OBSERVED_ELIGIBLE_AVERAGE=average(observed_total,len(elig)),ORDERCOUNT=count,
                             TOTALORDERNETVALUE=total,AVGORDERNETVALUE=average(total,count),
                             LARGEST_ABSOLUTE_AMOUNT_SHARE=share))
    columns = PROFILE_KEY+['INDUSTRY','INDUSTRY_TEXT','COVERAGE','RECORDED_ORDERCOUNT','ELIGIBLE_ORDERCOUNT',
                          'EXCLUDED_ORDERCOUNT','UNRESOLVED_ORDERCOUNT','MISSING_AMOUNT_ORDERS',
                          'OBSERVED_ELIGIBLE_TOTAL','OBSERVED_ELIGIBLE_AVERAGE','OBSERVED_RECORDED_TOTALNETAMOUNT','MISSING_RECORDED_AMOUNT_ORDERS']+MEASURES+['LARGEST_ABSOLUTE_AMOUNT_SHARE']
    frame = pd.DataFrame(rows,columns=columns)
    for col in ['ORDERCOUNT','RECORDED_ORDERCOUNT','ELIGIBLE_ORDERCOUNT','EXCLUDED_ORDERCOUNT','UNRESOLVED_ORDERCOUNT','MISSING_AMOUNT_ORDERS','MISSING_RECORDED_AMOUNT_ORDERS']:
        frame[col] = frame[col].astype('Int64')
    return frame


def aggregate_profiles(profiles, keys):
    if 'TRANSACTIONCURRENCY' not in keys:
        raise ValueError('Monetary aggregates require currency in the grouping key')
    rows = []
    for key,group in profiles.groupby(keys,dropna=False,sort=True):
        if not isinstance(key,tuple): key=(key,)
        row = dict(zip(keys,key))
        count = None if group.ORDERCOUNT.isna().any() else int(group.ORDERCOUNT.sum())
        total = None if group.TOTALORDERNETVALUE.isna().any() else exact_sum(group.TOTALORDERNETVALUE)
        recorded_total = None if group.OBSERVED_RECORDED_TOTALNETAMOUNT.isna().any() else exact_sum(group.OBSERVED_RECORDED_TOTALNETAMOUNT)
        observed_total = None if group.OBSERVED_ELIGIBLE_TOTAL.isna().any() else exact_sum(group.OBSERVED_ELIGIBLE_TOTAL)
        observed_average = average(observed_total,int(group.ELIGIBLE_ORDERCOUNT.sum()))
        row.update(ORDERCOUNT=count,TOTALORDERNETVALUE=total,AVGORDERNETVALUE=average(total,count),
                   OBSERVED_RECORDED_TOTALNETAMOUNT=recorded_total,
                   OBSERVED_ELIGIBLE_TOTAL=observed_total,OBSERVED_ELIGIBLE_AVERAGE=observed_average,
                   CUSTOMER_CURRENCY_HISTORIES=len(group),
                   UNASSESSABLE_HISTORIES=int(group.ORDERCOUNT.isna().sum()))
        for col in ['RECORDED_ORDERCOUNT','ELIGIBLE_ORDERCOUNT','EXCLUDED_ORDERCOUNT','UNRESOLVED_ORDERCOUNT','MISSING_AMOUNT_ORDERS','MISSING_RECORDED_AMOUNT_ORDERS']:
            row[col]=int(group[col].sum())
        rows.append(row)
    result = pd.DataFrame(rows)
    return result


def comparison_support(profiles, windows):
    rows=[]
    for (customer,currency), group in profiles.groupby(['CUSTOMER_ID','TRANSACTIONCURRENCY']):
        group=group.sort_values('PERIODSTART')
        for width in windows:
            count_windows=money_windows=zero_reference=0
            for i in range(len(group)-2*width+1):
                pair=group.iloc[i:i+2*width]
                valid=pair.ORDERCOUNT.notna().all()
                count_windows += int(valid)
                money_windows += int(valid and pair.TOTALORDERNETVALUE.notna().all())
                zero_reference += int(valid and pair.iloc[:width].ORDERCOUNT.sum()==0)
            rows.append(dict(CUSTOMER_ID=customer,TRANSACTIONCURRENCY=currency,WINDOW_MONTHS=width,
                             FREQUENCY_WINDOWS=count_windows,MONETARY_WINDOWS=money_windows,
                             ZERO_REFERENCE_WINDOWS=zero_reference))
    return pd.DataFrame(rows)


def history_assessment(profiles, orders):
    rows=[]
    for (customer,currency),group in profiles.groupby(['CUSTOMER_ID','TRANSACTIONCURRENCY']):
        group=group.sort_values('PERIODSTART')
        underlying=orders[orders.SOLDTOPARTY.eq(customer) & orders.TRANSACTIONCURRENCY.eq(currency)]
        active=group.ELIGIBLE_ORDERCOUNT.gt(0)
        longest=current=0
        for value in group.ORDERCOUNT:
            current=current+1 if pd.notna(value) and value==0 else 0
            longest=max(longest,current)
        rows.append(dict(CUSTOMER_ID=customer,TRANSACTIONCURRENCY=currency,
                         ELIGIBLE_ORDERS=int(group.ELIGIBLE_ORDERCOUNT.sum()),
                         ACTIVE_MONTHS=int(active.sum()),LONGEST_COVERED_ZERO_ELIGIBLE_ORDER_GAP_MONTHS=longest if group.ORDERCOUNT.notna().any() else pd.NA,
                         FIRST_RECORDED_ORDER=underlying.SALESORDERDATE.min(),
                         LAST_RECORDED_ORDER=underlying.SALESORDERDATE.max(),
                         COVERED_MONTHS=int(group.COVERAGE.eq('covered').sum()),
                         UNASSESSABLE_MONTHS=int(group.ORDERCOUNT.isna().sum()),
                         MISSING_AMOUNT_ORDERS=int(group.MISSING_AMOUNT_ORDERS.sum()),
                         UNRESOLVED_ORDERS=int(group.UNRESOLVED_ORDERCOUNT.sum()),
                         MAX_ABSOLUTE_AMOUNT_SHARE=max(group.LARGEST_ABSOLUTE_AMOUNT_SHARE.dropna(),default=None)))
    result = pd.DataFrame(rows)
    if not result.empty:
        column = 'LONGEST_COVERED_ZERO_ELIGIBLE_ORDER_GAP_MONTHS'
        result[column] = pd.array(result[column], dtype='Int64')
    return result


def export_table(frame, stem):
    # Export CSV first; read it with an explicit Arrow schema, never inferred ID types.
    stem=Path(stem)
    stem.parent.mkdir(parents=True,exist_ok=True)
    frame=frame.copy()
    for col in frame.select_dtypes(include=['object','string']).columns:
        frame[col]=frame[col].map(lambda v: None if pd.isna(v) or (isinstance(v,str) and v=='') else v)
    # Explicit logical types survive empty/all-null columns, including float-null pandas columns.
    money_fields = {'TOTALNETAMOUNT','TOTALORDERNETVALUE','AVGORDERNETVALUE',
                    'OBSERVED_ELIGIBLE_TOTAL','OBSERVED_ELIGIBLE_AVERAGE','OBSERVED_RECORDED_TOTALNETAMOUNT',
                    'LARGEST_ABSOLUTE_AMOUNT_SHARE','MAX_ABSOLUTE_AMOUNT_SHARE'}
    date_fields = {'SALESORDERDATE','PERIODSTART','FIRST_RECORDED_ORDER','LAST_RECORDED_ORDER'}
    arrays=[]
    for col in frame:
        values=frame[col]
        if col in money_fields:
            nonnull=list(values.dropna())
            if any(not isinstance(v,Decimal) for v in nonnull):
                raise TypeError(f'{col}: monetary exports require Decimal values')
            scale=50 if col in {'AVGORDERNETVALUE','OBSERVED_ELIGIBLE_AVERAGE','LARGEST_ABSOLUTE_AMOUNT_SHARE','MAX_ABSOLUTE_AMOUNT_SHARE'} else 0
            array=pa.array(values,from_pandas=True) if nonnull else pa.array([None]*len(values),type=pa.decimal256(76,scale))
        elif col in date_fields:
            array=pa.array(pd.to_datetime(values),type=pa.timestamp('ns'),from_pandas=True)
            frame[col]=pd.to_datetime(values).astype('datetime64[ns]')
        elif col.endswith('ORDERCOUNT') or col.endswith('_ORDERS') or col in {'ROWS','COLUMNS','CUSTOMERS','CUSTOMER_CURRENCY_HISTORIES','UNASSESSABLE_HISTORIES','LONGEST_COVERED_ZERO_ELIGIBLE_ORDER_GAP_MONTHS'}:
            array=pa.array(values,type=pa.int64(),from_pandas=True)
            frame[col]=pd.array(values,dtype='Int64')
        else:
            array=pa.array(values,from_pandas=True)
            if pa.types.is_timestamp(array.type):
                array=array.cast(pa.timestamp('ns'))
            if pa.types.is_null(array.type):
                array=pa.array([None]*len(values),type=pa.string())
        arrays.append(array)
    table=pa.Table.from_arrays(arrays,names=list(frame.columns))
    csv_path=stem.with_suffix('.csv')
    parquet_path=stem.with_suffix('.parquet')
    # pandas' repr preserves full Decimal precision; all temporal columns are dates.
    frame.to_csv(csv_path,index=False,sep=';',encoding='utf-8',na_rep='',date_format='%Y-%m-%d')
    converted=pacsv.read_csv(csv_path,
        parse_options=pacsv.ParseOptions(delimiter=';'),
        convert_options=pacsv.ConvertOptions(column_types={f.name: pa.string() if pa.types.is_decimal256(f.type) else f.type for f in table.schema},null_values=[''],
            strings_can_be_null=True,quoted_strings_can_be_null=True))
    # Arrow CSV cannot directly parse decimal256; explicit string-to-Decimal casting is lossless.
    converted=converted.cast(table.schema)
    if not table.equals(converted,check_metadata=False):
        raise ValueError(f'CSV conversion changed values/schema/nulls: {stem.name}')
    pq.write_table(converted,parquet_path,compression='zstd')
    if not converted.equals(pq.read_table(parquet_path),check_metadata=False):
        raise ValueError(f'Parquet round trip failed: {stem.name}')
    schema=[{'field':f.name,'arrow_type':str(f.type),'nullable':f.nullable} for f in table.schema]
    stem.with_suffix('.schema.json').write_text(json.dumps(schema,indent=2)+'\n',encoding='utf-8')
    return dict(TABLE=stem.name,ROWS=len(frame),CSV_SHA256=sha256_file(csv_path),
                PARQUET_SHA256=sha256_file(parquet_path),ROUNDTRIP_VERIFIED=True)


def plot_customer_activity(development_orders, start, end):
    from matplotlib.ticker import MaxNLocator, PercentFormatter
    # One customer across all currencies; no money is combined.
    customers = pd.Index(sorted(development_orders.SOLDTOPARTY.dropna().unique()))
    eligible = development_orders[development_orders.ELIGIBILITY.eq('eligible')]
    counts = eligible.groupby('SOLDTOPARTY').SALESORDER.nunique().reindex(customers, fill_value=0)
    labels = ['0', '1', '2', '3–5', '6–10', '11–25', '26–50', '51–100', '101–250', '251+']
    bins = [-.5, .5, 1.5, 2.5, 5.5, 10.5, 25.5, 50.5, 100.5, 250.5, float('inf')]
    distribution = pd.cut(counts, bins=bins, labels=labels).value_counts(sort=False).reindex(labels, fill_value=0)
    fig, axes = plt.subplots(1, 2, figsize=(14, 6.5))
    fig.subplots_adjust(left=.07, right=.97, bottom=.26, top=.82, wspace=.28)
    fig.suptitle('Development customer activity: observed eligible orders', fontsize=15, y=.97)
    bars = axes[0].bar(labels, distribution.to_numpy(), color='#0072B2', edgecolor='white')
    axes[0].bar_label(bars, padding=3, fontsize=9)
    axes[0].set(title=f'Order-count distribution ({len(customers):,} customers)',
                xlabel='Observed eligible orders per customer', ylabel='Customers')
    axes[0].tick_params(axis='x', labelrotation=35)
    axes[0].yaxis.set_major_locator(MaxNLocator(integer=True))
    axes[0].set_ylim(0, max(1, int(distribution.max()) * 1.2))
    axes[1].set(title='Concentration of observed eligible orders',
                xlabel='Customers, highest order counts first (%)', ylabel='Observed eligible orders (%)',
                xlim=(0, 100), ylim=(0, 100))
    axes[1].xaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    axes[1].yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ordered = counts.sort_values(ascending=False)
    total = int(ordered.sum())
    if total:
        customer_share = [0] + [100 * rank / len(ordered) for rank in range(1, len(ordered)+1)]
        order_share = [0] + list(100 * ordered.cumsum() / total)
        axes[1].plot(customer_share, order_share, color='#0072B2', linewidth=2, label='Observed order share')
        axes[1].plot([0, 100], [0, 100], color='gray', linestyle=':', label='Equal order counts')
        axes[1].text(.04, .94, f'Largest customer: {100 * ordered.iloc[0] / total:.1f}% of orders',
                     transform=axes[1].transAxes, va='top', fontsize=10)
        axes[1].legend(loc='lower right', fontsize=9)
    else:
        axes[1].text(.5, .5, 'Concentration unavailable:\nno observed eligible orders',
                     transform=axes[1].transAxes, ha='center', va='center')
    axes[1].grid(alpha=.2)
    caption = (
        'Development customers with recorded in-window orders; excluded/unresolved-only customers have zero eligible orders.\n'
        'Counts combine currencies, with each order counted once. Bins describe the records and are not selection thresholds.\n'
        f'Observed records only: unknown coverage prevents inferring inactivity. Window: {start:%Y-%m-%d} to {end:%Y-%m-%d} (end excluded).')
    fig.text(.07, .035, caption, fontsize=9, va='bottom', linespacing=1.5)
    return fig


def plot_monthly_eligibility(monthly_overall, start, end):
    from matplotlib.ticker import MaxNLocator
    columns = ['RECORDED_ORDERCOUNT', 'ELIGIBLE_ORDERCOUNT', 'EXCLUDED_ORDERCOUNT', 'UNRESOLVED_ORDERCOUNT']
    # Sum counts across currency rows; each order belongs to one currency.
    monthly = monthly_overall.groupby('PERIODSTART', sort=True)[columns].sum()
    if not monthly[columns[1:]].sum(axis=1).eq(monthly.RECORDED_ORDERCOUNT).all():
        raise ValueError('Monthly eligibility counts do not reconcile with recorded orders')
    positions = list(range(len(monthly)))
    labels = [month.strftime('%Y-%m') for month in monthly.index]
    fig, axes = plt.subplots(2, 1, figsize=(14, 8), sharex=True)
    fig.subplots_adjust(left=.07, right=.97, bottom=.23, top=.87, hspace=.3)
    fig.suptitle('Development orders by month and provisional eligibility', fontsize=15, y=.97)
    groups = [('ELIGIBLE_ORDERCOUNT', 'Eligible', '#0072B2', ''),
              ('EXCLUDED_ORDERCOUNT', 'Excluded', '#D55E00', '//'),
              ('UNRESOLVED_ORDERCOUNT', 'Unresolved', '#E69F00', 'xx')]
    bottom = [0] * len(monthly)
    for column, label, color, hatch in groups:
        values = monthly[column].to_numpy(dtype=int)
        axes[0].bar(positions, values, bottom=bottom, color=color, hatch=hatch,
                    edgecolor='white', linewidth=.5, label=label)
        bottom = [previous + int(value) for previous, value in zip(bottom, values)]
    axes[0].set_title('All observed recorded orders')
    axes[0].legend(ncol=3, loc='upper left', fontsize=9)
    for offset, (column, label, color, hatch) in zip([-.18, .18], groups[1:]):
        axes[1].bar([x+offset for x in positions], monthly[column].to_numpy(dtype=int), width=.35,
                    color=color, hatch=hatch, edgecolor='white', linewidth=.5, label=label)
    axes[1].set_title('Detail: excluded and unresolved orders (separate vertical scale)')
    axes[1].legend(ncol=2, loc='upper left', fontsize=9)
    ticks = sorted(set(range(0, len(monthly), 2)) | ({len(monthly)-1} if len(monthly) else set()))
    axes[1].set_xticks(ticks, [labels[i] for i in ticks], rotation=45, ha='right')
    axes[1].set_xlabel('Order month')
    for axis in axes:
        axis.set_ylabel('Observed orders')
        axis.yaxis.set_major_locator(MaxNLocator(integer=True))
        axis.set_axisbelow(True)
        axis.grid(axis='y', alpha=.2)
        axis.set_ylim(0, max(1, axis.get_ylim()[1] * 1.15))
    caption = (
        'Development records only; currencies are combined for order counts, with each order counted once.\n'
        'Eligibility is provisional. No recorded orders does not establish zero activity when coverage is unknown.\n'
        f'Window: {start:%Y-%m-%d} to {end:%Y-%m-%d} (end excluded). Both panels show counts, not monetary values.')
    fig.text(.07, .025, caption, fontsize=9, va='bottom', linespacing=1.5)
    return fig


def reject_symlink_path(path):
    path = Path(path)
    for part in (path, *path.parents):
        if part.is_symlink():
            raise ValueError(f'Symlink paths are not supported: {part.name}')


def publish_directory(stage, destination):
    # Stage and destination share a filesystem. Keep a recoverable predecessor.
    import shutil
    import uuid
    destination = Path(destination)
    reject_symlink_path(destination)
    if destination.exists() and not destination.is_dir():
        raise ValueError(f'Destination is not a directory: {destination.name}')
    backup = destination.with_name(f'.{destination.name}-previous-{uuid.uuid4().hex}')
    had_previous = destination.exists()
    if had_previous:
        destination.replace(backup)
    try:
        Path(stage).replace(destination)
    except BaseException:
        if had_previous:
            backup.replace(destination)
        raise
    if had_previous:
        shutil.rmtree(backup)


def publish_assessment(tables, figures, record, report_text, parent):
    from tempfile import TemporaryDirectory
    parent = Path(parent)
    reject_symlink_path(parent)
    parent.mkdir(parents=True, exist_ok=True)
    destination = parent / 'current'
    with TemporaryDirectory(prefix='.phase1-run-', dir=parent) as temporary:
        stage = Path(temporary) / 'assessment'
        for folder in ('tables', 'figures', 'artifacts'):
            (stage / folder).mkdir(parents=True, exist_ok=True)
        for name, frame in tables.items():
            if len(frame.columns):
                export_table(frame, stage / 'tables' / name)
        for name, figure in figures.items():
            figure.savefig(stage / 'figures' / f'{name}.png', dpi=160)
        (stage / 'run_record.json').write_text(
            json.dumps(record, indent=2, ensure_ascii=False, default=str) + '\n', encoding='utf-8')
        (stage / 'phase1_report.md').write_text(report_text, encoding='utf-8')
        # Inventory every payload file, excluding the manifest's own three files.
        inventory = []
        for file in sorted(stage.rglob('*')):
            if file.is_file():
                relative = file.relative_to(stage)
                inventory.append(dict(FILE=relative.as_posix(),
                                      KIND=relative.parts[0] if len(relative.parts)>1 else 'report_metadata',
                                      BYTES=file.stat().st_size, SHA256=sha256_file(file)))
        export_table(pd.DataFrame(inventory), stage / 'artifacts' / 'artifact_manifest')
        for entry in inventory:
            if sha256_file(stage / entry['FILE']) != entry['SHA256']:
                raise ValueError(f"Artifact changed before publication: {entry['FILE']}")
        publish_directory(stage, destination)
    return destination


def validate_evidence(manifest, record, directory):
    directory = Path(directory)
    reject_symlink_path(directory)
    required = {'evidence_manifest.csv', 'evidence_manifest.parquet',
                'evidence_manifest.schema.json', 'evidence_record.json'}
    if not directory.is_dir() or {p.name for p in directory.iterdir()} != required:
        raise ValueError(f'Incomplete evidence reservation: {directory.name}; review boundaries explicitly')
    for name in required:
        file = directory / name
        if file.is_symlink() or not file.is_file():
            raise ValueError(f'Evidence must contain regular files: {file.name}')
    if json.loads((directory / 'evidence_record.json').read_text(encoding='utf-8')) != record:
        raise ValueError('Existing evidence reservation differs; review boundaries explicitly. Do not reroll the split.')
    table = pq.read_table(directory / 'evidence_manifest.parquet')
    try:
        pd.testing.assert_frame_equal(table.to_pandas(), manifest, check_dtype=False)
    except AssertionError as exc:
        raise ValueError('Existing evidence assignments differ; review boundaries explicitly') from exc
    csv_table = pacsv.read_csv(directory / 'evidence_manifest.csv',
        parse_options=pacsv.ParseOptions(delimiter=';'),
        convert_options=pacsv.ConvertOptions(column_types=table.schema, null_values=[''],
                                            strings_can_be_null=True, quoted_strings_can_be_null=True))
    if not table.equals(csv_table, check_metadata=False):
        raise ValueError('Evidence CSV/Parquet values differ; review boundaries explicitly')
    schema = [{'field': f.name, 'arrow_type': str(f.type), 'nullable': f.nullable} for f in table.schema]
    if json.loads((directory / 'evidence_manifest.schema.json').read_text(encoding='utf-8')) != schema:
        raise ValueError('Evidence schema differs; review boundaries explicitly')


def persist_evidence(manifest, record, directory):
    import shutil
    from tempfile import TemporaryDirectory
    directory = Path(directory)
    reject_symlink_path(directory)
    directory.parent.mkdir(parents=True, exist_ok=True)
    if directory.exists():
        validate_evidence(manifest, record, directory)
        return directory
    legacy = []
    if directory.name == 'current':
        # Migrate only compatible prior reservations; never ignore a conflicting split.
        for candidate in sorted(directory.parent.iterdir()):
            if candidate.name == 'archive' or candidate.name.startswith('.'):
                continue
            if candidate.is_symlink():
                raise ValueError(f'Symlink evidence reservation: {candidate.name}')
            if candidate.is_dir():
                validate_evidence(manifest, record, candidate)
                legacy.append(candidate)
    with TemporaryDirectory(prefix='.phase1-evidence-', dir=directory.parent) as temporary:
        stage = Path(temporary) / 'reservation'
        if legacy:
            shutil.copytree(legacy[0], stage, symlinks=True)
        else:
            stage.mkdir()
            export_table(manifest, stage / 'evidence_manifest')
            (stage / 'evidence_record.json').write_text(
                json.dumps(record, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        validate_evidence(manifest, record, stage)
        # Refuse an unexpected reservation appearing during staging.
        if directory.exists():
            raise FileExistsError(f'Evidence appeared during staging; rerun to validate: {directory.name}')
        stage.replace(directory)
    return directory


# ## 4 Execution
# 
# ### 4.1 Inventory and structural assessment - P1.03–P1.06
# 
# **Reading this notebook:** Detail tables show at most eight rows, with their full row
# counts. Complete tables and technical inventories are exported in section 7. Figures,
# findings, preparation decisions, open issues and the completion checklist remain visible.
# Use the full exported tables when reviewing evidence beyond a preview.
# 
# Facts from the schema remain distinguishable from measured extract properties and
# user-supplied extraction metadata. Source hashes are checked after loading and again
# before exports. Empty files yield an explicit incomplete assessment. Missing sources,
# unsafe types or duplicate lookup keys produce a blocker and a report instead of guessed data.
# 

# In[5]:


from importlib.metadata import version
import uuid

RUN_ID = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:8]
TABLES, FIGURES, BLOCKERS, LOAD_ERRORS = {}, {}, [], []
sources, input_records = {}, []
repository_root = CONFIG.data_dir.parent.parent
for name, (stem, fields) in SOURCE_SPEC.items():
    path = CONFIG.data_dir / "raw" / f"{stem}.parquet"
    try:
        before_hash = sha256_file(path)
        sources[name] = pd.read_parquet(path)
        if sha256_file(path) != before_hash:
            raise ValueError("Source changed while loading")
        input_records.append(dict(SOURCE=name, FILE=path.name, SHA256=before_hash,
                                  ROWS=len(sources[name]), COLUMNS=len(sources[name].columns),
                                  EXTRA_FIELDS=", ".join(sorted(set(sources[name])-set(fields)))))
    except (OSError, ValueError, pa.ArrowException) as exc:
        LOAD_ERRORS.append(f"{name}: {type(exc).__name__}: {repository_error(exc, repository_root)}. Prepare/verify the required raw Parquet file before running this notebook.")
TABLES["input_versions"] = pd.DataFrame(input_records)
TABLES["field_inventory"] = input_inventory(sources)
prepared = None
if not LOAD_ERRORS:
    try:
        prepared = prepare_sources(sources, DATE_FORMAT, DECIMAL_MARK)
    except (ValueError, TypeError) as exc:
        LOAD_ERRORS.append(f"Structural preparation blocked: {exc}")
BLOCKERS.extend(LOAD_ERRORS)
if prepared is not None:
    for name in ("structural", "relationships", "lookup_quality", "header_conflicts", "parse_issues"):
        TABLES[name] = prepared[name]
    orders = assess_orders(prepared["orders"], VERIFIED_EXCLUDED_REASONS)
    if orders.empty:
        BLOCKERS.append("No represented orders: provide populated inputs before empirical completion.")
    if not prepared["header_conflicts"].empty:
        BLOCKERS.append("Conflicting order headers: resolve source contradictions before behavioural summaries.")
    if prepared["clean"]["orders"].SALESORDER.isna().any():
        BLOCKERS.append("Missing source order identities: resolve unrepresentable rows before behavioural summaries.")
    for col in ("SOLDTOPARTY", "SALESORDERDATE", "TRANSACTIONCURRENCY"):
        if orders[col].isna().any():
            BLOCKERS.append(f"Missing/invalid {col}: cannot assign all records to reliable histories.")
    if (~orders.TRANSACTIONCURRENCY.isin(["EUR", "GBP"])).any():
        BLOCKERS.append("Unverified currency codes: clarify before behavioural comparisons.")
    code_rows = []
    for field in ["SALESORDERTYPE", "OVERALLSDPROCESSSTATUS", "OVERALLSDDOCUMENTREJECTIONSTS",
                  "SDDOCUMENTREASON", "TRANSACTIONCURRENCY", "ELIGIBILITY_REASON"]:
        for value, count in orders[field].value_counts(dropna=False).items():
            code_rows.append(dict(FIELD=field, VALUE=value, ORDERS=int(count)))
    TABLES["code_inventory"] = pd.DataFrame(code_rows,columns=["FIELD", "VALUE", "ORDERS"])
    TABLES["date_inventory"] = pd.DataFrame([dict(
        FIRST_RECORDED_ORDER=orders.SALESORDERDATE.min(),
        LAST_RECORDED_ORDER=orders.SALESORDERDATE.max(),
        MISSING_OR_INVALID_DATES=int(orders.SALESORDERDATE.isna().sum()),
        NOTE="Purchase extrema do not establish extraction coverage.")])
    flags=[]
    for currency, group in orders.groupby("TRANSACTIONCURRENCY",dropna=False):
        amounts=list(group.TOTALNETAMOUNT.dropna())
        flags.append(dict(TRANSACTIONCURRENCY=currency,ORDERS=len(group),
                          MISSING_AMOUNTS=int(group.TOTALNETAMOUNT.isna().sum()),
                          ZERO_AMOUNTS=sum(v==0 for v in amounts),
                          NEGATIVE_AMOUNTS=sum(v<0 for v in amounts)))
    TABLES["amount_flags"] = pd.DataFrame(flags,columns=["TRANSACTIONCURRENCY","ORDERS","MISSING_AMOUNTS","ZERO_AMOUNTS","NEGATIVE_AMOUNTS"])
for name in ("structural", "relationships", "lookup_quality", "date_inventory", "amount_flags", "code_inventory"):
    if name in TABLES:
        display_table_preview(name, TABLES[name])
for name in ("header_conflicts", "parse_issues"):
    if name in TABLES and not TABLES[name].empty:
        display_table_preview(name, TABLES[name])
if LOAD_ERRORS:
    display(Markdown("**Loading/structural blockers**"), LOAD_ERRORS)


# ### 4.2 Reserve evaluation evidence - P1.07–P1.08
# 
# Customer IDs receive a stable SHA-256 assignment using a fixed namespace and seed.
# The fraction is probabilistic; no seed search or forced reassignment balances the groups.
# All currency histories of a customer share one role. Known previously explored customers
# are assigned to development and remain recorded. Prior exposure that cannot be mapped
# to IDs must be disclosed in the narrative; it limits any claim of untouched evaluation.
# 
# The persistent CSV/Parquet manifest and evidence-use record are persisted under
# `CONFIG.data_dir / "interim" / "phase1_evidence" / "current"` **before** behavioural output, even
# when general exports are off. Later phases must load this manifest and enforce the same
# boundaries. Structural checks are permitted on the full extract; behavioural rule choices
# use development data only. Repeated comparisons within a customer share observations;
# overlapping window diagnostics are not independent samples.
# 
# Routine reruns validate the existing reservation without rewriting it. Changed inputs,
# exposure or split settings stop execution for explicit boundary review. On first use of
# `current/`, compatible legacy reservation folders are copied and retained; conflicting
# legacy reservations block migration. `archive/` is a manually saved snapshot and is never
# used as an automatic fallback. Do not delete `current/` to obtain a different split.
# 

# In[6]:


evidence_path = None
manifest = pd.DataFrame(columns=["CUSTOMER_ID", "ROLE", "ASSIGNMENT_SHA256"])
evidence_record = {}
if prepared is not None and PRIOR_EXPOSURE and not orders.empty:
    manifest = reserve_evidence(prepared["clean"]["orders"].SOLDTOPARTY, SPLIT_SEED, EVALUATION_FRACTION)
    exposed = manifest.CUSTOMER_ID.isin(PRIOR_EXPOSED_CUSTOMERS)
    if ALL_CUSTOMERS_PREVIOUSLY_EXPOSED:
        exposed = pd.Series(True,index=manifest.index)
    manifest["PRIOR_EXPOSURE_RECORDED"] = exposed
    manifest.loc[exposed,"ROLE"] = "development"
    evidence_record = {
        "assignment_rule": "fuucce-customer-v1", "seed": SPLIT_SEED,
        "evaluation_fraction": EVALUATION_FRACTION, "prior_exposure": PRIOR_EXPOSURE,
        "all_customers_previously_exposed": ALL_CUSTOMERS_PREVIOUSLY_EXPOSED,
        "known_exposed_customers": sorted(PRIOR_EXPOSED_CUSTOMERS),
        "input_hashes": {r["SOURCE"]: r["SHA256"] for r in input_records},
        "roles": "Structural checks: all extracts. Behavioural development: development customers only. Final evaluation: reserved customers after method freeze.",
        "independence_limits": "Currencies of one customer stay together. Shared customer events and overlapping windows are dependent. Prior exposure restricts independence.",
    }
    evidence_path = persist_evidence(manifest, evidence_record,
        CONFIG.data_dir / "interim" / "phase1_evidence" / "current")
    TABLES["evidence_manifest"] = manifest
    TABLES["evidence_role_counts"] = manifest.groupby("ROLE",dropna=False).size().rename("CUSTOMERS").reset_index()
    display(TABLES["evidence_role_counts"], Markdown(f"Evidence manifest persisted: `{repository_path(evidence_path, repository_root)}`"))
elif not PRIOR_EXPOSURE:
    BLOCKERS.append("Declare prior behavioural exposure before persisting development/evaluation boundaries.")
else:
    BLOCKERS.append("Evidence reservation not attempted: resolve source preparation errors first.")
if evidence_path is not None and not {"development", "evaluation"}.issubset(set(manifest.ROLE)):
    BLOCKERS.append("Both development and reserved evaluation customers are needed; do not reroll the seed. Review evidence feasibility/limitations.")


# ### 4.3 Observation, eligibility and provisional monthly views - P1.09–P1.12
# 
# `OR` with rejection `A` is provisionally eligible once the ERP policy is confirmed.
# Rejection `C` is excluded; `B` remains unresolved pending amount clarification. Unknown
# document/rejection/processing codes remain unresolved. Processing `A`/`B`/`C`, missing
# mappings, unusual order values and missing amounts alone do not exclude an order.
# Reasons only exclude when an explicit business meaning and evidence are supplied.
# 
# The same eligible population supplies all measures: distinct order count, header amount
# retained once, total/count average. Missing eligible amounts leave counts available but
# invalidate the complete total and average. These measures are mathematically dependent.
# 
# Provisional grids include each development customer/currency observed in the declared
# interval, extending across that interval including months after the last purchase.
# Covered zero-eligible-order months have zero count/total and undefined average.
# Unknown/incomplete coverage or unresolved orders withhold complete measures; observed
# counts and provisional sums remain separately labelled. Excluded records are still visible.
# Observed recorded net totals include every reliably represented order regardless of provisional eligibility; missing contributing amounts invalidate that recorded total. They describe the extract inventory, not complete activity when coverage is unknown. Zero eligible orders do not establish absence of recorded orders or activity in other currencies.
# These assessment tables do not replace the definitive Phase 2 datasets.
# 

# In[7]:


technical_blockers = list(BLOCKERS)
start = end = None
try:
    if OBSERVATION_START is None or OBSERVATION_END is None:
        raise ValueError("Supply exact observation boundaries from extraction evidence.")
    start, end = pd.Timestamp(OBSERVATION_START), pd.Timestamp(OBSERVATION_END)
    if start.tzinfo is not None or end.tzinfo is not None or start != start.normalize() or end != end.normalize():
        raise ValueError("Observation bounds must be timezone-free calendar dates.")
    if start + pd.DateOffset(months=24) != end:
        raise ValueError("The observation interval must be exactly 24 months.")
    valid_months = set(pd.date_range(start.replace(day=1), end-pd.Timedelta(days=1),freq="MS").strftime("%Y-%m-%d"))
    if set(MONTH_COVERAGE) - valid_months or any(v not in ("covered","incomplete","unknown") for v in MONTH_COVERAGE.values()):
        raise ValueError("Coverage keys must be month starts in the interval, with covered/incomplete/unknown states.")
    if MONTH_COVERAGE and not EXTRACTION["coverage_evidence"]:
        raise ValueError("Supply extraction evidence for the declared month coverage.")
except (ValueError,TypeError) as exc:
    BLOCKERS.append(str(exc))
if not ERP_POLICY_CONFIRMED:
    BLOCKERS.append("Confirm the provisional ERP eligibility policy before behavioural exploration.")
if any(not isinstance(w,int) or isinstance(w,bool) or w<1 or w>12 for w in WINDOW_MONTHS) or not WINDOW_MONTHS:
    BLOCKERS.append("Comparison support windows must be whole months between 1 and 12.")
BEHAVIOUR_READY = not BLOCKERS and prepared is not None and evidence_path is not None
profiles = development_orders = None
if BEHAVIOUR_READY:
    development_ids = set(manifest.loc[manifest.ROLE.eq("development"),"CUSTOMER_ID"])
    evaluation_ids = set(manifest.loc[manifest.ROLE.eq("evaluation"),"CUSTOMER_ID"])
    assert development_ids.isdisjoint(evaluation_ids)
    development_orders = orders[orders.SOLDTOPARTY.isin(development_ids)].copy()
    in_window = development_orders.SALESORDERDATE.ge(start) & development_orders.SALESORDERDATE.lt(end)
    TABLES["development_outside_window"] = pd.DataFrame([dict(ORDERS=int((~in_window).sum()),NOTE="Outside declared interval; not silently reassigned.")])
    development_orders = development_orders[in_window].copy()
    profiles = monthly_profiles(development_orders,start,end,MONTH_COVERAGE)
    if profiles.empty:
        BEHAVIOUR_READY = False
        BLOCKERS.append("No development histories in the declared interval.")
    else:
        TABLES["development_order_assessment"] = development_orders
        TABLES["provisional_monthly_profiles"] = profiles
        TABLES["monthly_overall"] = aggregate_profiles(profiles,["PERIODSTART","TRANSACTIONCURRENCY"])
        TABLES["monthly_industry"] = aggregate_profiles(profiles,["PERIODSTART","TRANSACTIONCURRENCY","INDUSTRY"])
        TABLES["history_assessment"] = history_assessment(profiles,development_orders)
        TABLES["comparison_support"] = comparison_support(profiles,WINDOW_MONTHS)
        for name in ("monthly_overall", "monthly_industry", "history_assessment", "comparison_support"):
            display_table_preview(name, TABLES[name])
if not BEHAVIOUR_READY:
    display(Markdown("**Behavioural exploration withheld.** Resolve the configuration/source blockers below and restart the kernel."),BLOCKERS)


# ### 4.4 Focused development histories and graphics - P1.10–P1.13
# 
# Compare overall and industry context first, retaining unknown-industry customers. Then
# inspect deterministic sparse, ordinary, frequent and difficult histories (missing amounts,
# unresolved orders or large-order dominance), with their underlying order records.
# Selection uses development data only and is purposive; it does not estimate prevalence.
# Industry membership and aggregate changes never decide customer inclusion.
# 
# Window diagnostics count adjacent reference/subsequent pairs for 1, 3 and 6 months
# where complete counts or money are available. They assess computational support, not
# sufficient behavioural evidence or significance. Zero-reference counts require a later
# rule for relative changes. No minimum annual count, recent-purchase requirement or
# fixed detection threshold is adopted here. Ordering gaps count only consecutive covered months with an assessable zero eligible count; unassessable months break the run. First/last
# orders do not establish acquisition, churn or coverage. When no month has an assessable
# complete count, the longest covered zero-eligible-order gap is unavailable, rather than
# zero. With assessable months, zero means no covered zero-eligible-order run was found. Large-order dominance uses the
# largest absolute eligible amount divided by the sum of absolute known amounts; missing
# amounts limit this diagnostic and signed cancellation does not make it exceed one.
# 
# Solid plot lines show complete eligible measures where assessable. Dashed lines show
# observed eligible inventory; dotted lines show all recorded orders. Observed lines describe
# the supplied extract only. A zero observed count under unknown coverage is not evidence
# of complete zero activity. These summaries can inform the assessment while coverage
# limitations remain documented and complete comparisons stay unavailable. All time-series
# axes use the declared observation bounds, including panels with only one valid point.
# Unavailable complete series and recorded-but-excluded customer cases are annotated explicitly.
# 
# The customer activity figure counts distinct eligible orders per development customer
# across currencies, including customers with recorded orders but no eligible orders in the
# window. Its descriptive bins and cumulative concentration curve do not define selection
# rules. Customers without any recorded in-window order are outside this figure's population.
# The monthly eligibility figure combines currency-specific order counts and distinguishes
# eligible, excluded and unresolved records; a detail panel makes smaller groups visible.
# Both figures describe observed records, not complete activity or detected changes.
# 

# In[8]:


selected_ids = []
if BEHAVIOUR_READY:
    histories = TABLES["history_assessment"]
    ranked = histories.sort_values(["ELIGIBLE_ORDERS","CUSTOMER_ID","TRANSACTIONCURRENCY"])
    candidates = [ranked.iloc[i].CUSTOMER_ID for i in [0,len(ranked)//2,len(ranked)-1]]
    for column in ["MISSING_AMOUNT_ORDERS","UNRESOLVED_ORDERS","MAX_ABSOLUTE_AMOUNT_SHARE"]:
        relevant = histories[histories[column].notna()].sort_values([column,"CUSTOMER_ID"],ascending=[False,True])
        if not relevant.empty:
            candidates.append(relevant.iloc[0].CUSTOMER_ID)
    selected_ids = list(dict.fromkeys(candidates))[:MAX_SELECTED_CUSTOMERS]
    TABLES["selected_development_histories"] = profiles[profiles.CUSTOMER_ID.isin(selected_ids)].copy()
    TABLES["selected_development_orders"] = development_orders[development_orders.SOLDTOPARTY.isin(selected_ids)].copy()
    TABLES["development_case_selection"] = histories[histories.CUSTOMER_ID.isin(selected_ids)].copy()
    display(Markdown("**Selected development histories**"), TABLES["development_case_selection"])
    display_table_preview("selected_development_orders", TABLES["selected_development_orders"])
    overall = TABLES["monthly_overall"]
    currencies = sorted(overall.TRANSACTIONCURRENCY.unique())
    fig,axes = plt.subplots(3,len(currencies),figsize=(7*len(currencies),10),squeeze=False,layout="constrained")
    for j,currency in enumerate(currencies):
        group = overall[overall.TRANSACTIONCURRENCY.eq(currency)].sort_values("PERIODSTART")
        for i,measure in enumerate(MEASURES):
            values = [float(v) if pd.notna(v) else float("nan") for v in group[measure]]
            axes[i,j].plot(group.PERIODSTART,values,marker=".",label="Complete eligible assessment")
            observed_column = {"ORDERCOUNT":"ELIGIBLE_ORDERCOUNT", "TOTALORDERNETVALUE":"OBSERVED_ELIGIBLE_TOTAL",
                               "AVGORDERNETVALUE":"OBSERVED_ELIGIBLE_AVERAGE"}[measure]
            observed_values = [float(v) if pd.notna(v) else float("nan") for v in group[observed_column]]
            axes[i,j].plot(group.PERIODSTART,observed_values,linestyle="--",marker=".",label="Observed eligible inventory (coverage may be unknown)")
            if measure in ("ORDERCOUNT","TOTALORDERNETVALUE"):
                recorded_column = "RECORDED_ORDERCOUNT" if measure=="ORDERCOUNT" else "OBSERVED_RECORDED_TOTALNETAMOUNT"
                inventory_values = [float(v) if pd.notna(v) else float("nan") for v in group[recorded_column]]
                axes[i,j].plot(group.PERIODSTART,inventory_values,linestyle=":",marker=".",label="Observed recorded inventory")
            axes[i,j].set_xlim(start, end)
            if group[measure].isna().all():
                axes[i,j].text(0.02, 0.96, "Complete measure unavailable\nSee observed inventory and restrictions.",
                               transform=axes[i,j].transAxes, va="top", fontsize="small",
                               bbox=dict(facecolor="white", alpha=0.85, edgecolor="none"))
            axes[i,j].legend(fontsize="small")
            axes[i,j].set_title(f"Development: {measure} ({currency})")
            axes[i,j].set_ylabel("Orders" if measure=="ORDERCOUNT" else currency)
    FIGURES["monthly_development_measures"] = fig
    display(fig)
    fig2,axes2=plt.subplots(len(selected_ids),1,figsize=(12,3*len(selected_ids)),squeeze=False,layout="constrained")
    for i,customer in enumerate(selected_ids):
        group=profiles[profiles.CUSTOMER_ID.eq(customer)]
        case_notes = []
        for currency,g in group.groupby("TRANSACTIONCURRENCY"):
            g=g.sort_values("PERIODSTART")
            axes2[i,0].plot(g.PERIODSTART,g.ORDERCOUNT.astype(float),marker=".",label=f"{currency}: complete count")
            axes2[i,0].plot(g.PERIODSTART,g.ELIGIBLE_ORDERCOUNT.astype(float),linestyle="--",marker=".",label=f"{currency}: observed eligible inventory")
            if g.ORDERCOUNT.isna().all():
                case_notes.append(f"{currency}: Complete count unavailable; see coverage/status restrictions.")
            if not g.ELIGIBLE_ORDERCOUNT.gt(0).any():
                case_notes.append(
                    f"{currency}: {int(g.RECORDED_ORDERCOUNT.sum())} recorded orders, "
                    f"{int(g.EXCLUDED_ORDERCOUNT.sum())} excluded, {int(g.UNRESOLVED_ORDERCOUNT.sum())} unresolved.\n"
                    "No eligible orders is not absence of recorded orders.")
        axes2[i,0].set_xlim(start, end)
        if case_notes:
            axes2[i,0].text(0.02, 0.96, "\n".join(case_notes), transform=axes2[i,0].transAxes,
                            va="top", fontsize="small",
                            bbox=dict(facecolor="white", alpha=0.85, edgecolor="none"))
        axes2[i,0].set_title(f"Development customer {customer}: complete / observed eligible counts")
        axes2[i,0].set_ylabel("Orders")
        axes2[i,0].legend()
    FIGURES["selected_development_counts"] = fig2
    display(fig2)

    FIGURES["development_customer_activity"] = plot_customer_activity(development_orders, start, end)
    FIGURES["monthly_development_eligibility"] = plot_monthly_eligibility(overall, start, end)
    display(FIGURES["development_customer_activity"], FIGURES["monthly_development_eligibility"])

    # Explicit displays above are sufficient; avoid duplicate automatic cell-end figures.
    for figure in FIGURES.values():
        plt.close(figure)


# ## 5 Validation of results
# 
# ### Synthetic checks and run reconciliation - P1.17
# 
# These wholly invented fixtures check expected outcomes independently of the extracts.
# They verify implementation behaviour, not empirical suitability or methodological validity.
# Reconciliation uses the common eligible population and only development customers in the
# observation interval. Monetary checks compare exact Decimal sums within currency;
# complete totals remain missing wherever any required contribution is unavailable.
# 

# In[9]:


def synthetic_sources():
    # Entirely invented records. Repeated headers are not additional orders.
    def order(oid, customer='0001', date='2024-01-15', amount='10.125',
              currency='EUR', rejection='A', item='000010', kind='OR', process='A'):
        return dict(SALESORDER=oid, SALESORDERTYPE=kind,
                    OVERALLSDPROCESSSTATUS=process, SDDOCUMENTREASON='01',
                    OVERALLSDDOCUMENTREJECTIONSTS=rejection, SALESORDERDATE=date,
                    SOLDTOPARTY=customer, TOTALNETAMOUNT=amount,
                    TRANSACTIONCURRENCY=currency, SALESORDERITEM=item)
    tables = {
        'orders': pd.DataFrame([
            order('000001'), order('000001', item='000020'),
            order('000002', amount=None),
            order('000003', currency='GBP', amount='-2.500'),
            order('000004', customer='0002', rejection='B'),
            order('000005', customer='0002', rejection='C'),
            order('000006', customer='0003', process='B', amount='0'),
        ], dtype='string'),
        'customers': pd.DataFrame({'CUSTOMER':['0001','0002'], 'INDUSTRY':['01',None]}, dtype='string'),
        'reasons': pd.DataFrame({'SDDOCUMENTREASON':['01'], 'SDDOCUMENTREASON_TEXT':['Test reason']}, dtype='string'),
        'industries': pd.DataFrame({'INDUSTRY':['01'], 'INDUSTRY_TEXT':['Invented industry']}, dtype='string'),
    }
    return tables


def run_synthetic_checks():
    # Expected outcomes are specified from the records above, not from analysis output.
    for name in ('prepare_sources','reserve_evidence','assess_orders','monthly_profiles',
                 'aggregate_profiles','comparison_support','export_table'):
        assert callable(globals().get(name)), f'Missing Phase 1 function: {name}'
    checks = []
    def check(name, condition):
        assert condition, name
        checks.append(name)
    def rejected(name, operation):
        try:
            operation()
        except (ValueError, TypeError):
            checks.append(name)
        else:
            raise AssertionError(name)

    src = synthetic_sources()
    prepared = prepare_sources(src, '%Y-%m-%d', '.')
    orders = prepared['orders']
    check('headers retained once; leading zeros preserved',
          len(orders) == 6 and orders.iloc[0]['SALESORDER'] == '000001')
    check('source amounts retain exact decimals',
          orders.loc[orders.SALESORDER.eq('000001'), 'TOTALNETAMOUNT'].iloc[0] == Decimal('10.125'))
    check('missing master/industry retains order',
          orders.SOLDTOPARTY.eq('0003').sum() == 1 and orders.INDUSTRY.isna().sum() == 3)
    check('joins preserve null keys without matching',
          safe_left_join(pd.DataFrame({'K':[None,'01']}), pd.DataFrame({'K':['01'], 'V':['x']}), 'K','K').V.isna().tolist() == [True,False])
    bad = synthetic_sources()
    bad['orders'].loc[1,'TOTALNETAMOUNT'] = '99'
    conflict = prepare_sources(bad, '%Y-%m-%d','.')
    check('conflicting headers quarantined',
          '000001' not in set(conflict['orders'].SALESORDER) and not conflict['header_conflicts'].empty)
    bad = synthetic_sources()
    bad['customers'] = pd.concat([bad['customers'], bad['customers'].iloc[[0]]], ignore_index=True)
    deduplicated = prepare_sources(bad,'%Y-%m-%d','.')
    quality = deduplicated['lookup_quality'].set_index('SOURCE')
    check('exact duplicate master rows are collapsed and reported without changing input',
          len(deduplicated['orders']) == 6 and len(bad['customers']) == 3 and
          quality.loc['customers','EXACT_DUPLICATE_ROWS_REMOVED'] == 1 and
          quality.loc['customers','ROWS_AFTER_EXACT_DEDUP'] == 2)
    bad['customers'].loc[2,'INDUSTRY'] = '02'
    rejected('conflicting duplicate lookup assignments fail', lambda: prepare_sources(bad,'%Y-%m-%d','.'))
    bad = synthetic_sources()
    bad['orders'] = pd.concat([bad['orders'],bad['orders'].iloc[[0]]],ignore_index=True)
    deduplicated = prepare_sources(bad,'%Y-%m-%d','.')
    counts = deduplicated['structural'].set_index('CHECK')['COUNT']
    check('exact duplicate item rows reported separately; order totals retained once',
          counts['exact duplicate item rows (surplus)'] == 1 and
          counts['item rows after exact duplicate removal'] == 7 and
          len(deduplicated['orders']) == 6 and len(bad['orders']) == 8 and
          deduplicated['orders'].set_index('SALESORDER').loc['000001','TOTALNETAMOUNT'] == Decimal('10.125'))
    bad = synthetic_sources()
    bad['customers']['SOURCE_NOTE'] = 'first'
    other = bad['customers'].iloc[[0]].copy()
    other['SOURCE_NOTE'] = 'different'
    bad['customers'] = pd.concat([bad['customers'],other],ignore_index=True)
    rejected('reference rows differing in extra source fields are not exact duplicates',
             lambda: prepare_sources(bad,'%Y-%m-%d','.'))
    bad = synthetic_sources()
    bad['orders']['SOURCE_NOTE'] = 'first'
    other = bad['orders'].iloc[[0]].copy()
    other['SOURCE_NOTE'] = 'different'
    bad['orders'] = pd.concat([bad['orders'],other],ignore_index=True)
    counts = prepare_sources(bad,'%Y-%m-%d','.')['structural'].set_index('CHECK')['COUNT']
    check('full-row duplicate accounting includes extra source fields',
          counts['exact duplicate item rows (surplus)'] == 0 and
          counts['item rows after exact duplicate removal'] == 8)
    bad = synthetic_sources()
    bad['orders']['SALESORDER'] = range(len(bad['orders']))
    rejected('numeric identifiers fail rather than reconstruct zeros', lambda: prepare_sources(bad,'%Y-%m-%d','.'))
    bad = synthetic_sources()
    bad['orders']['TOTALNETAMOUNT'] = 1.25
    rejected('binary floating money fails', lambda: prepare_sources(bad,'%Y-%m-%d','.'))
    bad = synthetic_sources()
    bad['orders'].loc[2,'SALESORDERDATE'] = 'invalid'
    parsed = prepare_sources(bad,'%Y-%m-%d','.')
    check('invalid date remains explicit', parsed['parse_issues'].FIELD.eq('SALESORDERDATE').any())
    p = reserve_evidence(['0001','0002','0003','0001'], 42, 0.25)
    q = reserve_evidence(['0003','0001','0002','0004'], 42, 0.25)
    check('partition deterministic and customer based',
          p.CUSTOMER_ID.is_unique and p.set_index('CUSTOMER_ID').ROLE.to_dict() ==
          q[q.CUSTOMER_ID.isin(p.CUSTOMER_ID)].set_index('CUSTOMER_ID').ROLE.to_dict())
    eligible = assess_orders(orders, {})
    check('partially rejected unresolved; fully rejected excluded',
          eligible.set_index('SALESORDER').loc['000004','ELIGIBILITY'] == 'unresolved' and
          eligible.set_index('SALESORDER').loc['000005','ELIGIBILITY'] == 'excluded')
    check('processing incomplete and missing amounts remain eligible',
          eligible.set_index('SALESORDER').loc['000006','ELIGIBILITY'] == 'eligible' and
          eligible.set_index('SALESORDER').loc['000002','ELIGIBILITY'] == 'eligible')
    start,end = pd.Timestamp('2024-01-01'),pd.Timestamp('2026-01-01')
    coverage = {'2024-01-01':'covered', '2024-02-01':'covered'}
    profiles = monthly_profiles(eligible,start,end,coverage)
    euro = profiles[profiles.CUSTOMER_ID.eq('0001') & profiles.TRANSACTIONCURRENCY.eq('EUR')].set_index('PERIODSTART')
    jan,feb,mar = [euro.loc[pd.Timestamp(d)] for d in ('2024-01-01','2024-02-01','2024-03-01')]
    check('missing amount keeps count but invalidates total/average',
          jan.ORDERCOUNT == 2 and pd.isna(jan.TOTALORDERNETVALUE) and pd.isna(jan.AVGORDERNETVALUE))
    check('covered zero count/total; undefined average',
          feb.ORDERCOUNT == 0 and feb.TOTALORDERNETVALUE == Decimal(0) and pd.isna(feb.AVGORDERNETVALUE))
    check('unknown coverage never zero activity', pd.isna(mar.ORDERCOUNT) and mar.COVERAGE == 'unknown')
    partial = profiles[profiles.CUSTOMER_ID.eq('0002')].iloc[0]
    check('unresolved orders withhold complete measures',
          pd.isna(partial.ORDERCOUNT) and partial.UNRESOLVED_ORDERCOUNT == 1)
    gbp = profiles[profiles.CUSTOMER_ID.eq('0001') & profiles.TRANSACTIONCURRENCY.eq('GBP')].iloc[0]
    check('currency-specific negative amount retained', gbp.TOTALORDERNETVALUE == Decimal('-2.500'))
    check('recorded monthly money includes excluded and unresolved orders separately',
          partial.OBSERVED_RECORDED_TOTALNETAMOUNT == Decimal('20.250') and
          partial.OBSERVED_ELIGIBLE_TOTAL == Decimal(0))
    histories = history_assessment(profiles,eligible)
    check('unknown months break covered zero-activity gaps',
          histories[histories.CUSTOMER_ID.eq('0001') & histories.TRANSACTIONCURRENCY.eq('EUR')].LONGEST_COVERED_ZERO_ELIGIBLE_ORDER_GAP_MONTHS.iloc[0] == 1)
    overall = aggregate_profiles(profiles,['PERIODSTART','TRANSACTIONCURRENCY'])
    observed = overall[overall.PERIODSTART.eq(start) & overall.TRANSACTIONCURRENCY.eq('GBP')].iloc[0]
    check('observed inventory averages remain distinct from coverage-limited measures',
          observed.OBSERVED_ELIGIBLE_TOTAL == Decimal('-2.500') and
          observed.OBSERVED_ELIGIBLE_AVERAGE == Decimal('-2.500') and
          pd.isna(profiles[profiles.PERIODSTART.eq(pd.Timestamp('2024-03-01'))].ORDERCOUNT).all())
    check('missing totals propagate into broader summaries',
          overall[overall.PERIODSTART.eq(start) & overall.TRANSACTIONCURRENCY.eq('EUR')].TOTALORDERNETVALUE.isna().all())
    support = comparison_support(profiles,[1,3])
    row = support[support.CUSTOMER_ID.eq('0001') & support.TRANSACTIONCURRENCY.eq('EUR') & support.WINDOW_MONTHS.eq(1)].iloc[0]
    check('comparison support distinguishes frequency and money', row.FREQUENCY_WINDOWS == 1 and row.MONETARY_WINDOWS == 0)
    check('decimal summation preserves precision beyond context',
          exact_sum([Decimal('99999999999999999999999999.1234'),Decimal('0.0001')]) == Decimal('99999999999999999999999999.1235'))
    from tempfile import TemporaryDirectory
    with TemporaryDirectory(prefix='fuucce-unit-') as tmp:
        frame = pd.DataFrame({'ID':pd.Series(['0001','NULL',None],dtype='string'),
                              'AMOUNT':[Decimal('1.125'),None,Decimal('-2.500')],
                              'DATE':pd.to_datetime(['2024-01-01',None,'2024-02-01'])})
        export_table(frame,Path(tmp)/'roundtrip')
        back = pd.read_parquet(Path(tmp)/'roundtrip.parquet')
        check('CSV/Parquet preserve decimal, null and literal NULL identifiers',
              back.ID.tolist()[:2] == ['0001','NULL'] and pd.isna(back.ID.iloc[2]) and
              back.AMOUNT.iloc[0] == Decimal('1.125') and back.DATE.iloc[0] == pd.Timestamp('2024-01-01'))
        null_frame = pd.DataFrame({'CUSTOMER_ID':pd.Series([],dtype='string'),
                                   'AVGORDERNETVALUE':[], 'TOTALORDERNETVALUE':[],
                                   'PERIODSTART':pd.Series([],dtype='datetime64[s]')})
        export_table(null_frame,Path(tmp)/'nulls')
        schema = pq.read_schema(Path(tmp)/'nulls.parquet')
        check('empty monetary and date columns retain logical types',
              pa.types.is_decimal(schema.field('AVGORDERNETVALUE').type) and
              pa.types.is_decimal(schema.field('TOTALORDERNETVALUE').type) and
              schema.field('PERIODSTART').type == pa.timestamp('ns'))
    empty = {k:v.iloc[:0].copy() for k,v in synthetic_sources().items()}
    check('empty sources have explicit empty assessment', prepare_sources(empty,'%Y-%m-%d','.')['orders'].empty)
    return pd.DataFrame({'SYNTHETIC_CHECK':checks, 'PASSED':True})


# In[10]:


TABLES["synthetic_validation"] = run_synthetic_checks()
validation = [{"CHECK":"embedded synthetic contracts", "PASSED":True,
               "DETAIL":f"{len(TABLES['synthetic_validation'])} checks"}]
if BEHAVIOUR_READY:
    assert not profiles.duplicated(PROFILE_KEY).any()
    assert profiles.PERIODSTART.dt.day.eq(1).all()
    assert set(profiles.CUSTOMER_ID).isdisjoint(evaluation_ids)
    assert set(development_orders.SOLDTOPARTY).isdisjoint(evaluation_ids)
    assert len(development_orders) == int(profiles.RECORDED_ORDERCOUNT.sum())
    assert int(development_orders.ELIGIBILITY.eq("eligible").sum()) == int(profiles.ELIGIBLE_ORDERCOUNT.sum())
    assert (profiles.RECORDED_ORDERCOUNT == profiles.ELIGIBLE_ORDERCOUNT+profiles.EXCLUDED_ORDERCOUNT+profiles.UNRESOLVED_ORDERCOUNT).all()
    for currency,group in development_orders.groupby("TRANSACTIONCURRENCY"):
        elig=group[group.ELIGIBILITY.eq("eligible")]
        p=profiles[profiles.TRANSACTIONCURRENCY.eq(currency)]
        if not elig.TOTALNETAMOUNT.isna().any():
            assert exact_sum(elig.TOTALNETAMOUNT)==exact_sum(p.OBSERVED_ELIGIBLE_TOTAL.dropna())
    for row in profiles.itertuples():
        if pd.notna(row.ORDERCOUNT):
            assert row.COVERAGE=="covered" and row.UNRESOLVED_ORDERCOUNT==0
            if row.ORDERCOUNT==0:
                assert row.TOTALORDERNETVALUE==Decimal(0) and pd.isna(row.AVGORDERNETVALUE)
            if row.MISSING_AMOUNT_ORDERS:
                assert pd.isna(row.TOTALORDERNETVALUE) and pd.isna(row.AVGORDERNETVALUE)
            if pd.notna(row.TOTALORDERNETVALUE) and row.ORDERCOUNT:
                assert row.AVGORDERNETVALUE==average(row.TOTALORDERNETVALUE,row.ORDERCOUNT)
    validation.append(dict(CHECK="development membership, keys, counts, currency sums, zero/missing and formula reconciliation",PASSED=True,DETAIL="Assertions passed"))
else:
    validation.append(dict(CHECK="behavioural reconciliation",PASSED=False,DETAIL="Not run: prerequisites blocked"))
TABLES["validation_results"] = pd.DataFrame(validation)
display(TABLES["validation_results"])


# ## 6 Findings and decisions
# 
# ### 6.1 Assessment basis
# 
# This section records the agreed preparation recommendations and their interpretation.
# The numerical summary below is generated from the current assessment tables; it is not
# an independently updated copy of the results. Structural checks cover the supplied
# example extracts. Behavioural findings use development customers only.
# Source counts, observed inventory, analytical eligibility and complete activity are
# separate concepts. These findings do not establish detected changes or taxonomy types.
# 
# ### 6.2 Adopted preparation recommendations
# 
# Consistent order headers support an enriched table with one row per `SALESORDER`.
# Collapse only completely identical normalized source rows and report their extent;
# retain `TOTALNETAMOUNT` once per order. Do not select an arbitrary row when headers or
# reference assignments conflict. Preserve the original extracts. The cause of repeated
# source rows remains a preparation question, even when order-level representation works.
# 
# Use unique reference keys and validated left joins. Retain otherwise usable orders with
# missing customer context, industry or descriptions; missing context alone is not a
# business exclusion. Industry assignments describe the available snapshot, not verified
# historical membership.
# 
# Apply the agreed working population: `OR` with rejection `A` is eligible when other
# requirements are met; fully rejected `C` is excluded. Keep partially rejected `B` and
# missing/unknown rejection statuses outside the provisional eligible summaries and report
# them as unresolved, rather than silently treating them as fully rejected. Processing
# incompleteness alone is not an exclusion. Reasons remain context unless a verified
# business meaning supports an explicit exclusion. Before primary profiles, settle and
# document the treatment and effects of unresolved statuses; do not infer adjusted amounts.
# 
# Missing eligible amounts remain in the order-count population and make the affected
# complete total and average unavailable. Do not replace missing amounts with zero.
# Retain zero, negative and large amounts as investigation flags; magnitude alone does not
# establish an error or project order. Keep EUR and GBP monetary histories separate.
# 
# ### 6.3 Observation window and coverage
# 
# The user reports no filters on customers, sales-order types or statuses and explicitly
# confirms that all orders from 2024-10-01 through 2026-09-30 are included. The assessment
# therefore uses 2024-10-01 inclusive to 2026-10-01 exclusive as its confirmed 24-calendar-month
# interval, with all 24 months marked covered. This coverage declaration is based on the
# user's source-completeness confirmation, not inferred from first/last purchases.
# Original records outside the interval remain preserved and are reported separately.
# 
# Within this interval, a customer-month without recorded orders can represent zero
# recorded ordering activity. Complete eligible counts/totals still require resolved
# eligibility and the relevant monetary information. An unresolved order does not become
# an eligible zero merely because extraction coverage is confirmed. Covered zero-eligible
# months have zero count/total and an undefined average where all other requirements hold.
# Reassess coverage if the input scope or observation interval changes; future unknown or
# incomplete months must remain distinct from zeros.
# 
# ### 6.4 Customer suitability and exploratory interpretation
# 
# Retain customers with low activity, including those with at most two eligible orders.
# Do not require purchases every month/year, a recent or later purchase, known industry,
# or a conspicuous aggregate industry movement. Determine suitability for each comparison
# using observation support and the requirements of its measure. Distinguish a supported
# comparison with no change from one with insufficient evidence.
# 
# The customer activity distribution and concentration curve describe recorded in-window
# development customers, combining only distinct order counts across currencies. They
# show why overall movements cannot represent every customer. Monthly eligibility and
# selected sparse, frequent and difficult histories reveal how status decisions and
# isolated orders can affect interpretation. A zero eligible count may coexist with recorded
# excluded/unresolved orders. First/last purchases do not establish acquisition, churn or
# coverage. GBP is retained separately; very limited observations do not support broad
# currency-specific conclusions.
# 
# ### 6.5 Core measures and later method choices
# 
# Use one eligible population for `ORDERCOUNT`, `TOTALORDERNETVALUE` and
# `AVGORDERNETVALUE`. Recompute averages from complete totals and counts; do not average
# monthly/customer averages without their weights. The three measures are mathematically
# related, so simultaneous changes are not independent confirmation.
# 
# The current 1/3/6-month diagnostics assess computational comparison support; they do not
# adopt detection windows, minimum evidence thresholds or significance criteria. Develop
# those choices on development evidence in Phase 3 and fix them before final evaluation.
# Unknown coverage or unresolved required contributions must not be interpreted as stability.
# 
# ### 6.6 Evidence boundaries, handoff and review
# 
# Preserve the persisted customer-level development/evaluation reservation, with all
# currencies of each customer together. Previously selected development cases remain
# exploratory evidence. Reserved evaluation histories must not be used to tune rules;
# shared observations and overlapping windows are dependent.
# 
# Phase 2 may implement and verify the enriched order representation and adopted rules.
# Primary monthly profiles require supported coverage and an explicit treatment of
# unresolved eligibility. Keep a linked account of exclusions, missingness and restrictions.
# The decision table below records each recommendation's evidence and concrete next action.
# 
# The six review summaries in section 3 record the reviewed Phase 1 decisions, and the
# saved assessment has researcher confirmation. For a new or materially revised assessment,
# keep `RESEARCHER_REVIEW_CONFIRMED = False` until the researcher has checked the
# updated findings, validation and handoff. Confirming the assessment does not declare
# unknown months covered or settle unresolved ERP semantics. The separate open-issue list
# remains applicable after assessment completion.
# 
# After reviewing sections 5–8 and the six summaries in section 3, set
# `RESEARCHER_REVIEW_CONFIRMED = True` only if they accurately reflect your assessment.
# Restart the kernel and run all cells to regenerate the reviewed report and completion
# checklist. Every completion criterion must be supported; the flag does not override
# failed prerequisites or remove the recorded Phase 2 restrictions.
# 

# In[11]:


decisions = [
    ("Observation/coverage", "Confirmed by user for the declared interval",
     "Use 2024-10-01 through 2026-09-30 with all 24 months covered, based on the user confirmation that every order is included and no customer/type/status filters apply.",
     "P1.09 / provisional_monthly_profiles / explicit user confirmation of interval completeness",
     "Carry this coverage declaration into Phase 2; reassess if inputs or bounds change. Resolve eligibility/missing-value restrictions independently."),
    ("Order representation", "Adopted preparation recommendation",
     "Collapse only identical full normalized source rows; require consistent headers and retain each order/header amount once. Preserve original extracts.",
     "P1.04–05 / structural / header_conflicts",
     "Implement and reconcile the unique Phase 2 order table; investigate repeated rows and resolve any conflicting identities/headers before use."),
    ("Mappings", "Adopted preparation recommendation",
     "Use unique reference keys and validated left joins; never match missing keys. Keep otherwise usable orders with missing industry/text.",
     "P1.05 / relationships / lookup_quality",
     "Report unmatched context and deduplication effects; investigate conflicting assignments without arbitrary selection."),
    ("Document/status/reasons", "Agreed working policy; exceptions remain visible",
     "Use OR/A; exclude C. B and missing/unknown rejection remain unresolved. Processing incompleteness alone does not exclude; reasons are contextual unless verified otherwise.",
     "P1.06 / code_inventory / development_order_assessment / user-confirmed working policy",
     "Apply consistently to the three measures; review new codes and document any verified additional reason exclusions."),
    ("Partially rejected amounts", "Unresolved inclusion; outside provisional measures",
     "Keep B outside eligible summaries and report its extent. Do not reconstruct non-rejected amounts or merge unresolved B with fully rejected C.",
     "P1.14–15 / code_inventory / comparison_support",
     "Clarify TOTALNETAMOUNT semantics with the ERP owner; record the adopted primary-population treatment and effects before generating primary profiles."),
    ("Missing/unusual money", "Adopted measure rule",
     "An eligible missing amount remains counted but invalidates its complete total/average. No zero imputation or blanket exclusion of zero/negative/large values.",
     "P1.11 / amount_flags / selected_development_orders",
     "Carry measure-specific missingness and investigate unusual values; justify corrections using evidence, not magnitude alone."),
    ("Customer/currency histories", "Adopted retention and assessment principle",
     "Retain sparse customers, including at most two eligible orders. Assess each comparison; keep unknown industry, continue justified observation after last purchase and separate monetary currencies.",
     "P1.10–12 / history_assessment / monthly_industry / development_customer_activity",
     "Define covered customer-currency intervals in Phase 2; retain insufficient-evidence outcomes and do not claim meaningful GBP comparisons from isolated records."),
    ("Comparison support", "Diagnostics retained; detection choices deferred",
     "Keep 1/3/6-month support diagnostics; do not adopt a fixed customer activity cutoff. Counts, totals and averages are dependent.",
     "P1.11–13 / comparison_support / monthly_development_eligibility",
     "Develop and justify comparison windows, magnitude/variability criteria and minimum evidence on development data in Phase 3; freeze before evaluation."),
    ("Evidence boundaries", "Adopted persistent reservation",
     "Reuse the existing customer-level manifest, keeping all currencies together; behavioural exploration uses development customers only.",
     "P1.07–08 / evidence_manifest / evidence_record.json",
     "Preserve roles in later phases; freeze preparation, detection, taxonomy and descriptions before reserved evaluation. Report dependence and prior-exposure limits."),
]
TABLES["preparation_decisions"] = pd.DataFrame(decisions,columns=["TOPIC","DECISION_STATUS","RULE_AND_RATIONALE","EVIDENCE_REFERENCE","NEXT_ACTION"])
review_issues=list(dict.fromkeys(BLOCKERS))
for key in ("source_formats","filters","coverage_evidence"):
    if not EXTRACTION[key]:
        review_issues.append(f"Extraction metadata missing: {key}; supply and review its consequences.")
if BEHAVIOUR_READY:
    if profiles.COVERAGE.ne("covered").any():
        review_issues.append("Some months lack complete coverage: verify or explicitly restrict comparisons in Phase 2.")
    if profiles.UNRESOLVED_ORDERCOUNT.sum():
        review_issues.append("Unresolved eligibility affects development months: obtain ERP clarification before primary profiles.")
    if profiles.MISSING_AMOUNT_ORDERS.sum():
        review_issues.append("Missing eligible amounts restrict money measures: resolve parsing/source gaps or carry explicit restrictions.")
TABLES["open_issues"] = pd.DataFrame({"ISSUE":list(dict.fromkeys(review_issues)),"STATUS":"requires researcher review"})
TABLES["researcher_review"] = pd.DataFrame([dict(OUTPUT=key,INTERPRETATION=value,REVIEWED=RESEARCHER_REVIEW_CONFIRMED and bool(value.strip())) for key,value in RESEARCHER_REVIEW.items()])
finding_lines = ["### Observed findings from the current run"]
if prepared is not None:
    structural_counts = TABLES["structural"].set_index("CHECK")["COUNT"]
    finding_lines.append(
        f"- Structure: {int(structural_counts['item rows']):,} source rows, "
        f"{int(structural_counts['exact duplicate item rows (surplus)']):,} identical surplus rows, "
        f"{int(structural_counts['reliably represented orders']):,} represented orders and "
        f"{int(structural_counts['distinct identified customers']):,} ordering customers. "
        "Consistent repeated header amounts are retained once, not summed across items.")
    finding_lines.append(
        f"- Relationships: {int(TABLES['relationships'].UNMATCHED_ORDERS.iloc[0]):,} customer-master misses; "
        f"{len(TABLES['header_conflicts']):,} conflicting header records and "
        f"{len(TABLES['parse_issues']):,} parsing issues. Missing optional context remains visible in the relationship tables.")
if evidence_path is not None:
    role_counts = manifest.ROLE.value_counts()
    finding_lines.append(
        f"- Evidence: {int(role_counts.get('development',0)):,} development customers and "
        f"{int(role_counts.get('evaluation',0)):,} reserved evaluation customers; behavioural findings exclude the latter.")
if BEHAVIOUR_READY:
    eligibility_counts = development_orders.ELIGIBILITY.value_counts()
    customer_index = pd.Index(development_orders.SOLDTOPARTY.unique())
    activity = development_orders[development_orders.ELIGIBILITY.eq("eligible")].groupby("SOLDTOPARTY").SALESORDER.nunique().reindex(customer_index,fill_value=0)
    observed_eligible = int(activity.sum())
    finding_lines.append(
        f"- In-window development inventory: {len(development_orders):,} recorded orders; "
        f"{int(eligibility_counts.get('eligible',0)):,} eligible, "
        f"{int(eligibility_counts.get('excluded',0)):,} excluded and "
        f"{int(eligibility_counts.get('unresolved',0)):,} unresolved. These are observed records under the working policy.")
    finding_lines.append(
        f"- Customer activity: {len(activity):,} customers have recorded in-window orders; "
        f"{int(activity.le(2).sum()):,} have at most two eligible orders. "
        "They remain in the assessment; low activity does not establish stability or inactivity.")
    if observed_eligible:
        finding_lines.append(
            f"- Concentration: the largest customer contributes {100*activity.max()/observed_eligible:.1f}% "
            f"of observed eligible orders; the largest five contribute {100*activity.nlargest(5).sum()/observed_eligible:.1f}%. "
            "Overall movements therefore do not establish a typical customer's change.")
    known_months = profiles.loc[profiles.COVERAGE.eq("covered"),"PERIODSTART"].nunique()
    finding_lines.append(
        f"- Coverage and measures: {known_months:,} month(s) have declared complete coverage. "
        f"Of {len(profiles):,} customer-month-currency rows, complete ORDERCOUNT is available for "
        f"{int(profiles.ORDERCOUNT.notna().sum()):,}, complete TOTALORDERNETVALUE for "
        f"{int(profiles.TOTALORDERNETVALUE.notna().sum()):,}, and complete AVGORDERNETVALUE for "
        f"{int(profiles.AVGORDERNETVALUE.notna().sum()):,}. Covered months follow the declared coverage evidence; unresolved eligibility and missing amounts are assessed separately.")
    support = TABLES["comparison_support"]
    for window, group in support.groupby("WINDOW_MONTHS",sort=True):
        finding_lines.append(
            f"- {window}-month comparison diagnostics: {int(group.FREQUENCY_WINDOWS.sum()):,} complete frequency pairs and "
            f"{int(group.MONETARY_WINDOWS.sum()):,} complete monetary pairs. "
            "Lack of complete pairs is not evidence that no behavioural change exists.")
else:
    finding_lines.append("- Behavioural findings are unavailable for this run; resolve the recorded prerequisites before interpreting histories.")
findings_text = "\n".join(finding_lines) + "\n"
display(Markdown(findings_text), TABLES["preparation_decisions"], TABLES["open_issues"])


# ## 7 Exports and report
# 
# The full report is saved as `phase1_report.md` and linked below; it is not repeated
# inside this notebook. Table previews do not limit exported tables or evidence files.
# Displayed and recorded filesystem paths are relative to the repository root; the
# workstation-specific checkout location is not included in reports or run records.
# Detailed validation contracts, input versions and field inventories remain in the exports.
# 
# Each export stages a complete assessment and replaces `CONFIG.output_dir / "phase1" /
# "current"` only after successful writing and verification. Export failure leaves the prior
# current intact; publication failure restores it. A completed blocked assessment can replace
# current, and its report/run record explicitly identify the blockers. Replacing the whole
# folder removes obsolete tables and figures. Old timestamp folders are left untouched.
# 
# `current/` contains `tables/`, `figures/`, `artifacts/`, `phase1_report.md` and `run_record.json`.
# Tables use UTF-8 semicolon CSV, explicit Arrow schemas and verified Parquet round trips.
# Schema sidecars remain beside their tables. Identifiers remain strings, dates use
# `YYYY-MM-DD` and Decimal precision is retained. The manifest in `artifacts/` records
# relative paths, byte counts and SHA-256 hashes for all tables, sidecars, figures, the report
# and run record. It excludes its own three files to avoid self-referential hashes.
# 
# The report links the six assessment outputs, validation, decisions and selected cases.
# The run record identifies inputs, specifications, software, settings and restrictions.
# These are assessment outputs; definitive Phase 2 interim tables/profiles are not written here.
# General exports can be disabled; evidence reservation remains mandatory before exploration.
# 
# Save one snapshot manually from the repository root:
# 
# ```bash
# uv run --locked python setup/archive_snapshot.py --target phase1-outputs
# uv run --locked python setup/archive_snapshot.py --target phase1-evidence
# ```
# 
# Each command snapshots `current/` into its sibling `archive/` without changing current.
# For output snapshots, report links are rebased to the archive using repository-root paths
# and the report entry in the artifact manifest is updated. Tables, figures and evidence
# are preserved; the report and its manifest intentionally differ from current. Existing
# archives require `--overwrite`; `--prd` selects private production locations for user-run
# commands. Archive replacement limits working-tree size, not committed Git/LFS history.
# Evidence current remains persistent and must be reused by later phases.
# 

# In[12]:


review_complete=RESEARCHER_REVIEW_CONFIRMED and all(bool(v.strip()) for v in RESEARCHER_REVIEW.values())
completion = pd.DataFrame([
    ("Source granularity and relationships understood",prepared is not None and bool(RESEARCHER_REVIEW["structure_and_relationships"].strip()),"structural, relationships, lookup_quality"),
    ("Quality, code meanings and coverage documented",BEHAVIOUR_READY and bool(RESEARCHER_REVIEW["coverage_and_eligibility"].strip()),"code_inventory, date_inventory, run_record, open_issues"),
    ("Three measures assessed",BEHAVIOUR_READY and bool(RESEARCHER_REVIEW["measures_and_comparison_support"].strip()),"provisional_monthly_profiles, validation_results"),
    ("Recorded/eligible/excluded/unresolved distinguishable",BEHAVIOUR_READY,"development_order_assessment, provisional_monthly_profiles"),
    ("Varied development histories reviewed",BEHAVIOUR_READY and bool(selected_ids) and bool(RESEARCHER_REVIEW["development_findings"].strip()),"selected_development_histories, selected_development_orders, comparison_support"),
    ("Evidence roles and prior exposure documented",evidence_path is not None and bool(RESEARCHER_REVIEW["evidence_roles_and_independence"].strip()),"evidence_manifest, evidence_record.json"),
    ("Actionable Phase 2 recommendations reviewed",bool(RESEARCHER_REVIEW["phase2_recommendations_and_blockers"].strip()),"preparation_decisions, open_issues"),
],columns=["CRITERION","REVIEWED_AND_SUPPORTED","EVIDENCE"])
completion["REVIEWED_AND_SUPPORTED"] &= RESEARCHER_REVIEW_CONFIRMED
phase_complete=bool(completion.REVIEWED_AND_SUPPORTED.all() and review_complete)
TABLES["completion_checklist"] = completion
output_groups = {
    "Data inventory and structural assessment": ["input_versions","field_inventory","structural","relationships","lookup_quality","header_conflicts","parse_issues"],
    "Coverage and eligibility assessment": ["date_inventory","code_inventory","amount_flags","development_order_assessment","provisional_monthly_profiles"],
    "Focused exploratory findings": ["monthly_overall","monthly_industry","development_case_selection","selected_development_histories","selected_development_orders"],
    "Measure and suitability assessment": ["history_assessment","comparison_support","validation_results"],
    "Preparation decisions and open issues": ["preparation_decisions","open_issues","researcher_review","completion_checklist"],
    "Evidence-use record": ["evidence_manifest","evidence_role_counts"],
}
specification_paths = ["docs/framework/fuucce_framework.md","docs/project/bachelor_thesis_project_plan.md",
                       "docs/project/data_description.md","docs/project/notebook_template.md"]
spec_hashes={p:sha256_file(src_path.parent/p) for p in specification_paths if (src_path.parent/p).is_file()}
run_record = {
    "run_id":RUN_ID,"executed_at_utc":datetime.now(timezone.utc).isoformat(),
    "python":platform.python_version(),
    "packages":{p:version(p) for p in ("pandas","pyarrow","matplotlib","ipykernel")},
    "specification_sha256":spec_hashes,"inputs":input_records,
    "source_notebook_sha256":sha256_file(src_path/"notebooks"/"001_F_phase_notebook.ipynb") if (src_path/"notebooks"/"001_F_phase_notebook.ipynb").is_file() else None,
    "observation_start":OBSERVATION_START,"observation_end_exclusive":OBSERVATION_END,
    "observation_window_basis":OBSERVATION_WINDOW_BASIS,
    "extraction":EXTRACTION,"coverage":MONTH_COVERAGE,"date_format":DATE_FORMAT,
    "decimal_mark":DECIMAL_MARK,"erp_policy_confirmed":ERP_POLICY_CONFIRMED,
    "verified_excluded_reasons":VERIFIED_EXCLUDED_REASONS,
    "window_months":list(WINDOW_MONTHS),"evidence_record":evidence_record,
    "evidence_manifest_directory":repository_path(evidence_path, repository_root) if evidence_path else None,
    "selected_development_customers":selected_ids,"behaviour_ready":BEHAVIOUR_READY,"phase_complete":phase_complete,
    "blockers":list(dict.fromkeys(BLOCKERS)),
    "review_confirmed":RESEARCHER_REVIEW_CONFIRMED,"review":RESEARCHER_REVIEW,"interpretation_limits":"Recorded order values are not realised revenue; exploration is not detection, taxonomy or causal explanation.",
}
# Refuse to publish results based on a source that changed during this run.
for record in input_records:
    if sha256_file(CONFIG.data_dir/"raw"/record["FILE"]) != record["SHA256"]:
        raise RuntimeError("Input changed during the run; restart from a fixed snapshot.")
report_root = repository_path(CONFIG.output_dir / "phase1" / "current", repository_root)
report_lines=["# Phase 1 assessment report",f"Run: `{RUN_ID}`",f"Behavioural procedures executed: **{BEHAVIOUR_READY}**",
              "This report records an assessment run. Empirical completion additionally requires researcher review.",
              "## Required outputs"]
for output,names in output_groups.items():
    report_lines += [f"### {output}"]
    for name in names:
        report_lines.append(f"- [{name}]({quote(report_root + '/tables/' + name + '.csv', safe='/')}): {len(TABLES[name])} rows" if name in TABLES else f"- {name}: unavailable; prerequisites blocked")
report_lines += ["## Findings and interpretation", findings_text,
                 f"Researcher sign-off recorded: **{RESEARCHER_REVIEW_CONFIRMED}**. Prepared summaries require final review when False."]
report_lines += [f"- {key}: {value or 'Pending researcher interpretation.'}" for key,value in RESEARCHER_REVIEW.items()]
report_lines += ["## Consequential blockers and restrictions"]
report_lines += [f"- {v}" for v in TABLES["open_issues"].ISSUE] or ["- None recorded; confirm during review."]
report_lines += ["## Preparation recommendations", "```", TABLES["preparation_decisions"].to_string(index=False), "```",
                 "## Validation", "```", TABLES["validation_results"].to_string(index=False),"```",
                 "## Evidence and reproducibility",f"Evidence manifest: `{repository_path(evidence_path, repository_root) if evidence_path else 'not reserved'}`",
                 "See run_record.json and artifacts/artifact_manifest.csv for input, specification, software, configuration and artifact references.",
                 "No held-out customer behaviour is used for exploration. Previously exposed evidence is not untouched evaluation evidence.",
                 "## Phase 2 handoff","Confirm source/coverage/eligibility decisions and resolve the listed blockers before constructing primary profiles. Load the reserved evidence manifest and preserve its roles."]
report_lines += ["## Completion checklist", "```", completion.to_string(index=False),"```",f"Phase completion supported: {phase_complete}."]
report_text="\n".join(report_lines)+"\n"
artifact_directory=None
if EXPORT_ARTIFACTS:
    for name in FIGURES:
        report_text += f"\n![{name}]({quote(report_root + '/figures/' + name + '.png', safe='/')})\n"
    artifact_directory = publish_assessment(
        TABLES, FIGURES, run_record, report_text, CONFIG.output_dir / "phase1")
    report_link = quote(repository_path(artifact_directory / "phase1_report.md", repository_root), safe="/")
    display(Markdown(
        f"**Export complete:** {len(TABLES):,} full tables and {len(FIGURES):,} figures. "
        f"[Open Phase 1 report]({report_link})\n\nOutput directory: `{repository_path(artifact_directory, repository_root)}`"))
else:
    display(Markdown("General artifacts disabled. The evidence manifest, if reserved, remains persisted."))
for fig in FIGURES.values():
    plt.close(fig)


# ## 8 Completion and handoff
# 
# ### P1.18 - Phase completion requires evidence and review
# 
# Implementation and synthetic verification establish a usable procedure. They do not
# establish observed findings or complete this research phase. The checklist below is
# deliberately conservative: resolve failed prerequisites, inspect all six outputs and
# record interpretations. Explicit restrictions may be accepted in the thesis only with
# evidence and concrete next actions; unresolved issues must not silently become adopted rules.
# 
# Phase 2 receives source hashes/import rules, technical/header/join checks, declared
# coverage and provisional eligibility, evidence reservation, measure limitations and
# preparation recommendations. It must settle partially rejected amounts and any other
# blockers before writing `001_order_header_data` or `001_customer_monthly_profiles`.
# Monthly storage is fixed; detection windows and significance criteria remain later work.
# 
# Unavailable extraction metadata may remain an explicitly reviewed restriction of the
# suitability assessment. It is not replaced with guessed facts and does not establish
# complete observation. Primary Phase 2 profiles and complete comparisons remain blocked
# where coverage or eligibility evidence is missing, even if the Phase 1 assessment is reviewed.
# 
# Review the substantive findings and decisions in section 6. If they accurately describe
# the assessment, set `RESEARCHER_REVIEW_CONFIRMED = True` in section 3 and rerun. Completion
# means the suitability assessment is reviewed; it does not remove the listed Phase 2
# coverage/eligibility restrictions. Leave the confirmation False if revisions are needed.
# 

# In[13]:


display(completion)
display(Markdown(f"**Phase 1 completion supported by this run: {phase_complete}.** Open issues still constrain Phase 2 even when assessment documentation is complete."))
if artifact_directory is not None:
    display(Markdown(f"[Open exported report and full completion checklist]({report_link})"))

