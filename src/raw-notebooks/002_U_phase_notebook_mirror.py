#!/usr/bin/env python
# coding: utf-8

# # Phase 2 - Use ERP data to prepare customer profiles
# 
# ## 1 Purpose and context
# 
# This notebook implements [FUUCCE Phase 2](docs/framework/fuucce_framework.md#phase-2---use-erp-data-to-prepare-customer-profiles) and [P2.01–P2.19](BACKLOG.md#phase-2---use-erp-data-to-prepare-customer-profiles). It prepares the analytical basis for SQ1–SQ4: an enriched unique order table, monthly customer-currency profiles, linked quality evidence, preparation/feature specifications and reproducible verification.
# 
# This public source uses **example data in the documented ERP schema**. Findings describe the inputs loaded for that run. Example monetary randomisation does not preserve original rankings or trends. Software checks and successful preparation do not establish detected changes, taxonomy validity or empirical phase completion.
# 
# Technical representation, analytical eligibility and measure assessability remain separate. The researcher adopted the primary **recorded-value policy** on 2026-12-09: include otherwise eligible OR orders with rejection A or B, exclude C, and keep unknown rejection eligibility unresolved. B uses the stored header amount without an invented adjustment. Its relation to rejected portions is unknown; neither rejection nor processing status proves delivery or realised revenue.
# 
# Authoritative references: [project plan](docs/project/bachelor_thesis_project_plan.md), [data description](docs/project/data_description.md), [notebook template](docs/project/notebook_template.md). Detection windows/thresholds, taxonomy, recency features and final evaluation remain later-phase work.
# 
# 
# **Reviewed outcome and source updates:** Run `20261209T183226Z-2f9a33d4` completed and received researcher confirmation with the documented restrictions. The later guidance/archiving corrections do not change calculations or that accepted review. Saved exports retain the source/specification versions and metadata used for their run; rerun this source to regenerate matching current metadata and notebook outputs.
# 

# ## 2 Inputs and prerequisites
# 
# Load the four raw Parquet sources defined in the data description from `CONFIG.data_dir / "raw"`:
# 
# | File | Meaning / requirements |
# | --- | --- |
# | `001_order_header_pos_data.parquet` | Order-item rows; string IDs/codes; consistent repeated header per SALESORDER |
# | `002_customer_master_data.parquet` | Unique non-null CUSTOMER to industry snapshot |
# | `003_order_sddocumentreason_mapping.parquet` | Unique non-null reason to description |
# | `004_customer_industry_mapping.parquet` | Unique non-null industry to description |
# 
# Raw Parquet must preserve exact source text. If needed, prepare it **before this notebook** using `uv run --locked python setup/csv_to_parquet.py --folder raw` from the repository root (`--update` only when intentionally refreshing). Original extracts remain unchanged. Floats cannot recover original monetary precision; numeric IDs cannot recover leading zeros. Only whitespace/blank values are normalised to missing; literal NA/NULL codes remain literal.
# 
# Required preceding artifacts:
# 
# - `CONFIG.output_dir / phase1/current/`: reviewed run record, preparation recommendations and integrity manifest.
# - `CONFIG.data_dir / interim/phase1_evidence/current/`: existing CSV/Parquet manifest, schema sidecar and evidence record. This notebook **loads and validates** that reservation; it never redraws, rewrites or falls back to an archive.
# 
# The configured Phase 1 run is `20261208T224414Z-318f2659`, superseding the older run reference still present in the backlog. Its confirmed interval is **2024-10-01 inclusive to 2026-10-01 exclusive**, with all 24 months covered by explicit researcher confirmation. Bounds and coverage are loaded and verified from that run, not inferred from order extrema. Changed source hashes or evidence membership stop execution for review.
# 
# The extraction timestamp and relation between source snapshot timestamps are **unknown**. This limitation does not negate the independently confirmed interval coverage. Industry and status fields are extract snapshots, not verified historical states at order dates.
# 
# All recorded in-window customer-currency pairs receive the full monthly interval, including excluded-only histories, before first orders and after last orders. No unobserved currency pair or customer relationship start is invented. Fixed preparation covers all assigned customers; behavioural previews, summaries and review-case selection use development customers only. Reserved histories are retained for fixed-method evaluation and are not displayed or used for tuning.
# 

# ## 3 Configuration
# 
# Paths use the explicit example profile. A private copy deliberately selects the separate production profile and protected output roots according to the shared template. No automatic switching occurs. In a private copy, also set `SOURCE_NOTEBOOK` explicitly to the saved private notebook being executed; otherwise its source fingerprint would identify the public file. Both the import and this source-path declaration are deliberate user settings.
# 
# The reviewed Phase 1 inputs and coverage are authoritative for this run. The primary population policy is fixed in the definition-only preparation helpers (`POLICY_VERSION`), rather than adjusted after inspecting outcomes. Unknown document/processing codes remain unresolved for review. Processing A/B/C, missing mappings, missing amounts, and zero/negative/large values do not automatically exclude orders. No reason-based exclusion is configured without verified business evidence.
# 
# Researchers must complete the six review summaries in Section 6 and only then confirm the review flag below. New phase review starts False. There is no sampling seed because the existing assignment is reused.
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


# In[2]:


EXPECTED_PHASE1_RUN_ID = "20261208T224414Z-318f2659"
RAW_DATE_FORMAT = "%d.%m.%Y"
DECIMAL_MARK = "."
EXTRACTION_TIMESTAMP = None  # explicitly unknown; not the notebook execution timestamp
SOURCE_SNAPSHOT_RELATION = "unknown"
VERIFIED_EXCLUDED_REASONS = {}  # verified code -> business meaning / evidence only
PREVIEW_ROWS = 8
MAX_REVIEW_CASES = 6
RESEARCHER_REVIEW_CONFIRMED = True
RESEARCHER_REVIEW = {
    "population_and_B_limitation": "Accept the primary population of otherwise eligible OR orders with rejection A or B, using recorded header amounts unchanged, and exclude fully rejected C orders. B amount semantics remain unknown; amounts do not establish non-rejected, delivered or realised values. Preserve the linked B contribution and the separately reported Phase 6 B-exclusion sensitivity.",
    "coverage_and_history_scope": "Accept the carried-forward, user-confirmed coverage from 2024-10-01 inclusive to 2026-10-01 exclusive. Retain all 24 monthly rows for each recorded in-window customer-currency pair, including periods before first and after last observed orders. These zeros do not establish customer tenure or overall inactivity across currencies. Extraction timestamp and source snapshot timing remain explicitly unknown.",
    "technical_quality_and_selection_effects": "Accept the reviewed unique order representation, header consistency, left joins, canonical schemas and recorded selection effects. The reviewed example run has no header conflicts or parse issues. Missing contextual assignments do not exclude otherwise usable orders. Unknown rejection/processing eligibility remains distinct from exclusions; overlapping issue counts must not be added as disjoint populations.",
    "measures_and_development_case_review": "Accept the reconciled counts, exact recorded monetary totals, total/count averages, zero-month treatment and missing-value propagation. The five selected development cases cover B contributions, unresolved eligibility, excluded-only records, sparse activity and high activity. The February 2025 customer-month with three eligible orders and one unresolved order correctly withholds complete measures and affected broader aggregates. Sparse histories remain retained; the three measures are dependent.",
    "evidence_reservation_and_reproducibility": "Accept the verified source/specification fingerprints, artifact integrity, CSV/Parquet/schema agreement and original customer-level evidence reservation. All currencies of each customer retain one role; customer-bearing report tables and case selection use development evidence only. Reserved histories remain unavailable for tuning before method freeze. The reviewed artifacts consistently reference run 20261209T170718Z-e505bb02.",
    "phase3_handoff_and_remaining_restrictions": "Accept the prepared example-data handoff with the canonical order table, monthly profiles, linked eligibility/quality evidence and unchanged reservation. Phase 3 must propagate unknown eligibility, B amount limitations and missing totals, keep currencies separate and derive comparison evidence requirements on development data. Detection settings are not adopted here. The documented B semantics, unresolved-status month and unknown extraction timestamp are accepted restrictions, not silently resolved facts."
}
PHASE1_CURRENT = CONFIG.output_dir / "phase1" / "current"
EVIDENCE_CURRENT = CONFIG.data_dir / "interim" / "phase1_evidence" / "current"
SOURCE_NOTEBOOK = src_path / "notebooks" / "002_U_phase_notebook.ipynb"
# In a private copy, explicitly set this to that saved private notebook, not the public source.


# ### Definition-only preparation and export helpers
# 
# These definitions do not read inputs or create directories until explicitly called in the execution sections. Generic parsing, exact arithmetic and join contracts are adapted from Phase 1; the primary population and profile/quality outputs are Phase 2-specific.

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
                    'LARGEST_ABSOLUTE_AMOUNT_SHARE','MAX_ABSOLUTE_AMOUNT_SHARE','B_RECORDED_TOTAL','MAX_ABSOLUTE_AMOUNT'}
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
        if pa.types.is_large_string(array.type): array=array.cast(pa.string())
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

def reject_symlink_path(path):
    path = Path(path)
    for part in (path, *path.parents):
        if part.is_symlink():
            raise ValueError(f'Symlink paths are not supported: {part.name}')


# In[5]:


INTERIM_COLUMNS = ['SALESORDER','SALESORDERTYPE','SALESORDERTYPE_TEXT',
    'OVERALLSDPROCESSSTATUS','OVERALLSDPROCESSSTATUS_TEXT','SDDOCUMENTREASON','SDDOCUMENTREASON_TEXT',
    'OVERALLSDDOCUMENTREJECTIONSTS','OVERALLSDDOCUMENTREJECTIONSTS_TEXT','SALESORDERDATE',
    'TOTALNETAMOUNT','TRANSACTIONCURRENCY','SOLDTOPARTY','INDUSTRY','INDUSTRY_TEXT']
PROFILE_COLUMNS = ['CUSTOMER_ID','INDUSTRY','INDUSTRY_TEXT','PERIODSTART','ORDERCOUNT',
    'TOTALORDERNETVALUE','AVGORDERNETVALUE','TRANSACTIONCURRENCY']
QUALITY_COLUMNS = ['CUSTOMER_ID','PERIODSTART','TRANSACTIONCURRENCY','COVERAGE',
    'RECORDED_ORDERCOUNT','ELIGIBLE_ORDERCOUNT','EXCLUDED_ORDERCOUNT','UNRESOLVED_ORDERCOUNT',
    'MISSING_AMOUNT_ORDERS','B_ORDERCOUNT','B_RECORDED_TOTAL','OBSERVED_ELIGIBLE_TOTAL',
    'COUNT_ASSESSABLE','MONEY_ASSESSABLE','RESTRICTION']
B_LIMITATION = ('Partially rejected B orders use recorded header amounts. Whether rejected portions '
    'are included is unknown. These values do not establish non-rejected, delivered or realised amounts.')
POLICY_VERSION = 'phase2-recorded-nonfully-rejected-v1'


def prepare_phase2(sources, date_format, decimal_mark, excluded_reasons):
    prepared = prepare_sources(sources,date_format,decimal_mark)
    if not prepared['header_conflicts'].empty:
        raise ValueError('Conflicting headers: inspect source records before constructing canonical orders')
    if prepared['clean']['orders'].SALESORDER.isna().any():
        raise ValueError('Missing order identities: resolve unrepresentable source rows first')
    orders = prepared['orders'][INTERIM_COLUMNS].copy()
    for col in INTERIM_COLUMNS:
        if col not in ('SALESORDERDATE','TOTALNETAMOUNT'):
            orders[col] = orders[col].astype('string')
    rows = []
    source_counts = sources['orders'].assign(SALESORDER=sources['orders'].SALESORDER.astype('string').str.strip()).groupby('SALESORDER').size()
    for row in orders.to_dict('records'):
        rejection,kind,process,reason = [row[c] for c in ('OVERALLSDDOCUMENTREJECTIONSTS','SALESORDERTYPE','OVERALLSDPROCESSSTATUS','SDDOCUMENTREASON')]
        issues = []
        if pd.isna(kind) or kind != 'OR': issues.append('document_type_not_verified')
        if pd.isna(rejection) or rejection not in ('A','B','C'): issues.append('rejection_status_unknown')
        if pd.isna(process) or process not in ('A','B','C'): issues.append('processing_status_unknown')
        if pd.notna(reason) and reason in excluded_reasons: issues.append('verified_reason_exclusion')
        if pd.notna(rejection) and rejection == 'B': issues.append('B_amount_semantics_unknown')
        if pd.isna(row['TOTALNETAMOUNT']): issues.append('amount_unavailable')
        for field in ('SOLDTOPARTY','SALESORDERDATE','TRANSACTIONCURRENCY'):
            if pd.isna(row[field]): issues.append('unassignable:'+field)
        if pd.notna(rejection) and rejection == 'C':
            state,why = 'excluded','fully_rejected_C'
        elif pd.notna(reason) and reason in excluded_reasons:
            state,why = 'excluded','verified_reason:'+str(reason)
        elif any(v in issues for v in ('document_type_not_verified','rejection_status_unknown','processing_status_unknown')):
            state,why = 'unresolved','; '.join(v for v in issues if v.endswith('unknown') or v=='document_type_not_verified')
        else:
            state,why = 'eligible','recorded_OR_rejection_'+str(rejection)
        rows.append(dict(SALESORDER=row['SALESORDER'],ELIGIBILITY=state,ELIGIBILITY_REASON=why,
            ALL_ISSUES='; '.join(issues),SOURCE_ROWS=int(source_counts.get(row['SALESORDER'],0)),
            IS_B=pd.notna(rejection) and rejection=='B'))
    eligibility = pd.DataFrame(rows,columns=['SALESORDER','ELIGIBILITY','ELIGIBILITY_REASON','ALL_ISSUES','SOURCE_ROWS','IS_B'])
    for col in ('SALESORDER','ELIGIBILITY','ELIGIBILITY_REASON','ALL_ISSUES'): eligibility[col]=eligibility[col].astype('string')
    eligibility['SOURCE_ROWS']=eligibility.SOURCE_ROWS.astype('Int64')
    eligibility['IS_B']=eligibility.IS_B.astype(bool)
    prepared.update(orders=orders,eligibility=eligibility)
    return prepared


def typed_profiles(rows):
    frame=pd.DataFrame(rows,columns=PROFILE_COLUMNS)
    for col in ('CUSTOMER_ID','INDUSTRY','INDUSTRY_TEXT','TRANSACTIONCURRENCY'): frame[col]=frame[col].astype('string')
    frame['PERIODSTART']=pd.to_datetime(frame.PERIODSTART)
    frame['ORDERCOUNT']=pd.array(frame.ORDERCOUNT,dtype='Int64')
    for col in ('TOTALORDERNETVALUE','AVGORDERNETVALUE'): frame[col]=frame[col].astype(object)
    return frame


def build_phase2_profiles(orders,eligibility,start,end,coverage):
    start,end=pd.Timestamp(start),pd.Timestamp(end)
    if start>=end or start.tzinfo is not None or end.tzinfo is not None:
        raise ValueError('Use increasing timezone-free observation bounds')
    if start!=start.normalize() or end!=end.normalize(): raise ValueError('Bounds must be calendar dates')
    if not orders.SALESORDER.is_unique or not eligibility.SALESORDER.is_unique:
        raise ValueError('Order and eligibility keys must be unique')
    if set(orders.SALESORDER)!=set(eligibility.SALESORDER): raise ValueError('Eligibility membership differs from orders')
    for col in ('SOLDTOPARTY','SALESORDERDATE','TRANSACTIONCURRENCY'):
        if orders[col].isna().any(): raise ValueError('Unassignable '+col+': do not infer zero activity')
    if not orders.TRANSACTIONCURRENCY.isin(['EUR','GBP']).all(): raise ValueError('Unverified currency code')
    months=pd.date_range(start.replace(day=1),end-pd.Timedelta(days=1),freq='MS')
    allowed=set(months.strftime('%Y-%m-%d'))
    if set(coverage)-allowed or any(v not in ('covered','incomplete','unknown') for v in coverage.values()):
        raise ValueError('Invalid coverage declaration')
    inventory=orders.merge(eligibility[['SALESORDER','ELIGIBILITY','IS_B']],on='SALESORDER',validate='one_to_one')
    inventory=inventory[inventory.SALESORDERDATE.ge(start)&inventory.SALESORDERDATE.lt(end)].copy()
    inventory['PERIODSTART']=inventory.SALESORDERDATE.dt.to_period('M').dt.to_timestamp()
    groups={key:group for key,group in inventory.groupby(['SOLDTOPARTY','TRANSACTIONCURRENCY','PERIODSTART'])}
    profiles,quality=[],[]
    for (customer,currency),history in inventory.groupby(['SOLDTOPARTY','TRANSACTIONCURRENCY'],sort=True):
        # One customer-master snapshot was joined before this step; no historical reassignment is inferred.
        for month in months:
            group=groups.get((customer,currency,month),inventory.iloc[:0])
            eligible=group[group.ELIGIBILITY.eq('eligible')]
            unresolved=int(group.ELIGIBILITY.eq('unresolved').sum())
            status=coverage.get(month.strftime('%Y-%m-%d'),'unknown')
            if month<start or month+pd.offsets.MonthBegin(1)>end: status='incomplete'
            count_ok=status=='covered' and unresolved==0
            missing=int(eligible.TOTALNETAMOUNT.isna().sum())
            observed=None if missing else exact_sum(eligible.TOTALNETAMOUNT)
            count=len(eligible) if count_ok else None
            total=observed if count_ok else None
            b=eligible[eligible.IS_B]
            b_total=None if b.TOTALNETAMOUNT.isna().any() else exact_sum(b.TOTALNETAMOUNT)
            restriction=[]
            if status!='covered': restriction.append('coverage_'+status)
            if unresolved: restriction.append('unresolved_eligibility')
            if missing: restriction.append('eligible_amount_unavailable')
            if len(b): restriction.append('B_recorded_amount_semantics_unknown')
            profiles.append(dict(CUSTOMER_ID=customer,INDUSTRY=history.INDUSTRY.iloc[0],
                INDUSTRY_TEXT=history.INDUSTRY_TEXT.iloc[0],PERIODSTART=month,ORDERCOUNT=count,
                TOTALORDERNETVALUE=total,AVGORDERNETVALUE=average(total,count),TRANSACTIONCURRENCY=currency))
            quality.append(dict(CUSTOMER_ID=customer,PERIODSTART=month,TRANSACTIONCURRENCY=currency,COVERAGE=status,
                RECORDED_ORDERCOUNT=len(group),ELIGIBLE_ORDERCOUNT=len(eligible),
                EXCLUDED_ORDERCOUNT=int(group.ELIGIBILITY.eq('excluded').sum()),UNRESOLVED_ORDERCOUNT=unresolved,
                MISSING_AMOUNT_ORDERS=missing,B_ORDERCOUNT=len(b),B_RECORDED_TOTAL=b_total,
                OBSERVED_ELIGIBLE_TOTAL=observed,COUNT_ASSESSABLE=count_ok,
                MONEY_ASSESSABLE=count_ok and missing==0,RESTRICTION='; '.join(restriction)))
    p=typed_profiles(profiles)
    q=pd.DataFrame(quality,columns=QUALITY_COLUMNS)
    for col in ('CUSTOMER_ID','TRANSACTIONCURRENCY','COVERAGE','RESTRICTION'): q[col]=q[col].astype('string')
    q['PERIODSTART']=pd.to_datetime(q.PERIODSTART)
    for col in ('RECORDED_ORDERCOUNT','ELIGIBLE_ORDERCOUNT','EXCLUDED_ORDERCOUNT','UNRESOLVED_ORDERCOUNT','MISSING_AMOUNT_ORDERS','B_ORDERCOUNT'):
        q[col]=q[col].astype('Int64')
    for col in ('COUNT_ASSESSABLE','MONEY_ASSESSABLE'): q[col]=q[col].astype(bool)
    return p,q


def aggregate_phase2(profiles,keys):
    if 'TRANSACTIONCURRENCY' not in keys: raise ValueError('Keep currency in monetary grouping keys')
    rows=[]
    for key,group in profiles.groupby(keys,dropna=False,sort=True):
        if not isinstance(key,tuple): key=(key,)
        count=None if group.ORDERCOUNT.isna().any() else int(group.ORDERCOUNT.sum())
        total=None if group.TOTALORDERNETVALUE.isna().any() else exact_sum(group.TOTALORDERNETVALUE)
        rows.append({**dict(zip(keys,key)), 'ORDERCOUNT':count,'TOTALORDERNETVALUE':total,
            'AVGORDERNETVALUE':average(total,count),'CONTRIBUTING_ROWS':len(group),
            'UNASSESSABLE_COUNT_ROWS':int(group.ORDERCOUNT.isna().sum()),
            'UNASSESSABLE_MONEY_ROWS':int(group.TOTALORDERNETVALUE.isna().sum())})
    frame=pd.DataFrame(rows,columns=keys+MEASURES+['CONTRIBUTING_ROWS','UNASSESSABLE_COUNT_ROWS','UNASSESSABLE_MONEY_ROWS'])
    for col in ('ORDERCOUNT','CONTRIBUTING_ROWS','UNASSESSABLE_COUNT_ROWS','UNASSESSABLE_MONEY_ROWS'): frame[col]=frame[col].astype('Int64')
    for col in keys:
        frame[col]=pd.to_datetime(frame[col]) if col=='PERIODSTART' else frame[col].astype('string')
    return frame


def validate_phase2(orders,eligibility,profiles,quality,start,end):
    checks=[]
    def checked(name,condition,detail):
        assert bool(condition),name+': '+detail
        checks.append(dict(CHECK=name,PASSED=True,DETAIL=detail))
    checked('canonical order schema and key',list(orders)==INTERIM_COLUMNS and orders.SALESORDER.is_unique,'One row per represented order')
    checked('profile schema and composite key',list(profiles)==PROFILE_COLUMNS and not profiles.duplicated(PROFILE_KEY).any(),'Documented eight columns')
    checked('quality keys',not quality.duplicated(PROFILE_KEY).any(),'One linked quality row per profile')
    pd.testing.assert_frame_equal(profiles[PROFILE_KEY].reset_index(drop=True),quality[PROFILE_KEY].reset_index(drop=True))
    checked('eligibility membership',set(orders.SALESORDER)==set(eligibility.SALESORDER) and eligibility.SALESORDER.is_unique,'Every represented order accounted for')
    inventory=orders.merge(eligibility[['SALESORDER','ELIGIBILITY','IS_B']],on='SALESORDER',validate='one_to_one')
    inventory=inventory[inventory.SALESORDERDATE.ge(start)&inventory.SALESORDERDATE.lt(end)].copy()
    inventory['PERIODSTART']=inventory.SALESORDERDATE.dt.to_period('M').dt.to_timestamp()
    groups={k:g for k,g in inventory.groupby(['SOLDTOPARTY','PERIODSTART','TRANSACTIONCURRENCY'])}
    months=len(pd.date_range(pd.Timestamp(start).replace(day=1),pd.Timestamp(end)-pd.Timedelta(days=1),freq='MS'))
    checked('complete pair grid',len(profiles)==len(inventory[['SOLDTOPARTY','TRANSACTIONCURRENCY']].drop_duplicates())*months,'Includes periods before first and after last order')
    for index,row in profiles.iterrows():
        key=(row.CUSTOMER_ID,row.PERIODSTART,row.TRANSACTIONCURRENCY)
        group=groups.get(key,inventory.iloc[:0]); eligible=group[group.ELIGIBILITY.eq('eligible')]; q=quality.loc[index]
        assert int(q.RECORDED_ORDERCOUNT)==len(group)
        assert int(q.ELIGIBLE_ORDERCOUNT)==len(eligible)
        assert int(q.EXCLUDED_ORDERCOUNT)==int(group.ELIGIBILITY.eq('excluded').sum())
        assert int(q.UNRESOLVED_ORDERCOUNT)==int(group.ELIGIBILITY.eq('unresolved').sum())
        assert int(q.B_ORDERCOUNT)==int(eligible.IS_B.sum())
        expected_count=len(eligible) if q.COVERAGE=='covered' and q.UNRESOLVED_ORDERCOUNT==0 else None
        if expected_count is None:
            assert pd.isna(row.ORDERCOUNT) and pd.isna(row.TOTALORDERNETVALUE) and pd.isna(row.AVGORDERNETVALUE)
        else:
            assert row.ORDERCOUNT==expected_count
            if eligible.TOTALNETAMOUNT.isna().any():
                assert pd.isna(row.TOTALORDERNETVALUE) and pd.isna(row.AVGORDERNETVALUE)
            else:
                expected_total=exact_sum(eligible.TOTALNETAMOUNT)
                assert row.TOTALORDERNETVALUE==expected_total
                expected_average=average(expected_total,expected_count)
                assert (pd.isna(row.AVGORDERNETVALUE) and expected_average is None) or row.AVGORDERNETVALUE==expected_average
    checked('monthly counts, exact money, averages and missingness',True,'Reconciled independently against unique eligible order groups')
    checked('observed counts survive zero-month expansion',int(quality.ELIGIBLE_ORDERCOUNT.sum())==int(inventory.ELIGIBILITY.eq('eligible').sum()),'No orders introduced or lost')
    for currency,group in inventory[inventory.ELIGIBILITY.eq('eligible')].groupby('TRANSACTIONCURRENCY'):
        q=quality[quality.TRANSACTIONCURRENCY.eq(currency)]
        if not group.TOTALNETAMOUNT.isna().any(): assert exact_sum(q.OBSERVED_ELIGIBLE_TOTAL)==exact_sum(group.TOTALNETAMOUNT)
    checked('currency sums survive zero-month expansion',True,'Exact observed sums; incomplete complete totals remain unavailable')
    return pd.DataFrame(checks)


def load_phase1_evidence(directory,input_hashes,customers,approved_record,approved_manifest):
    directory=Path(directory); reject_symlink_path(directory)
    required={'evidence_manifest.csv','evidence_manifest.parquet','evidence_manifest.schema.json','evidence_record.json'}
    if not directory.is_dir() or {p.name for p in directory.iterdir()}!=required:
        raise ValueError('Incomplete persisted Phase 1 reservation; do not generate a replacement split')
    for name in required: reject_symlink_path(directory/name)
    record=json.loads((directory/'evidence_record.json').read_text(encoding='utf-8'))
    if record!=approved_record: raise ValueError('Evidence record differs from the approved Phase 1 run')
    if record.get('input_hashes')!=input_hashes:
        raise ValueError('Sources differ from the reserved Phase 1 inputs; review evidence boundaries explicitly')
    table=pq.read_table(directory/'evidence_manifest.parquet')
    csv_table=pacsv.read_csv(directory/'evidence_manifest.csv',parse_options=pacsv.ParseOptions(delimiter=';'),
        convert_options=pacsv.ConvertOptions(column_types=table.schema,null_values=[''],strings_can_be_null=True,quoted_strings_can_be_null=True))
    if not table.equals(csv_table,check_metadata=False): raise ValueError('Evidence CSV/Parquet mismatch')
    schema=[{'field':f.name,'arrow_type':str(f.type),'nullable':f.nullable} for f in table.schema]
    if json.loads((directory/'evidence_manifest.schema.json').read_text())!=schema: raise ValueError('Evidence schema mismatch')
    manifest=table.to_pandas()
    try:
        pd.testing.assert_frame_equal(manifest.reset_index(drop=True),approved_manifest.reset_index(drop=True),check_dtype=False)
    except AssertionError as exc:
        raise ValueError('Evidence assignments differ from the approved Phase 1 run; no resampling') from exc
    required_columns={'CUSTOMER_ID','ROLE','ASSIGNMENT_SHA256','PRIOR_EXPOSURE_RECORDED'}
    if set(manifest)!=required_columns or manifest.CUSTOMER_ID.isna().any() or not manifest.CUSTOMER_ID.is_unique:
        raise ValueError('Invalid evidence keys/schema')
    if any(not isinstance(v,str) or not v for v in manifest.CUSTOMER_ID): raise ValueError('Evidence IDs must be strings')
    if manifest.ROLE.isna().any() or not set(manifest.ROLE).issubset({'development','evaluation'}): raise ValueError('Invalid evidence roles')
    if manifest.PRIOR_EXPOSURE_RECORDED.isna().any() or (manifest.PRIOR_EXPOSURE_RECORDED & manifest.ROLE.eq('evaluation')).any():
        raise ValueError('Previously exposed evidence cannot remain reserved evaluation')
    if not set(c for c in customers if pd.notna(c)).issubset(set(manifest.CUSTOMER_ID)):
        raise ValueError('Customers absent from existing reservation; no automatic reassignment')
    if not {'development','evaluation'}.issubset(set(manifest.ROLE)): raise ValueError('Both evidence roles are required')
    # Arrow-backed Parquet may reload text as object. Preserve the explicit
    # string contract before downstream joins, after validating original ID types.
    manifest=manifest.astype({'CUSTOMER_ID':'string','ROLE':'string','ASSIGNMENT_SHA256':'string'})
    return manifest,record


def publish_targets(targets):
    # Stage beside each destination, then replace with a rollback log. Never traverse unrelated roots.
    import shutil
    import uuid
    token=uuid.uuid4().hex; staged=[]; backups=[]; installed=[]
    try:
        for source,target in targets:
            source,target=Path(source),Path(target); reject_symlink_path(target)
            target.parent.mkdir(parents=True,exist_ok=True)
            stage=target.parent/('.phase2-stage-'+token+'-'+target.name)
            backup=target.parent/('.phase2-backup-'+token+'-'+target.name)
            staged.append((stage,target,backup))
            if source.is_dir(): shutil.copytree(source,stage)
            else: shutil.copy2(source,stage)
        for stage,target,backup in staged:
            if target.exists(): target.replace(backup); backups.append((backup,target))
            stage.replace(target); installed.append(target)
    except BaseException:
        for target in reversed(installed):
            if target.is_dir(): shutil.rmtree(target)
            else: target.unlink(missing_ok=True)
        for backup,target in reversed(backups): backup.replace(target)
        raise
    finally:
        for stage,_,_ in staged:
            if stage.is_dir(): shutil.rmtree(stage)
            else: stage.unlink(missing_ok=True)
    for backup,_ in backups:
        if backup.is_dir(): shutil.rmtree(backup)
        else: backup.unlink(missing_ok=True)


def completion_phase2(checks,review_confirmed,inputs_ok,exports_ok,review_summaries_ok):
    verified=not checks.empty and bool(checks.PASSED.all())
    criteria=[
        ('Observation and primary population explicit',inputs_ok,'phase1_prerequisites, preparation_policy'),
        ('Technical representation distinct from eligibility',verified,'structural, order_eligibility'),
        ('Unique enriched orders and verified joins',verified,'relationships, validation_results'),
        ('Documented monthly schema and unique keys',verified,'monthly_profiles, validation_results'),
        ('Core measures reconciled with eligible orders',verified,'validation_results'),
        ('Zero, missing amounts and uncertain eligibility distinct',verified,'monthly_quality, validation_results'),
        ('Suitability restrictions recorded',verified,'history_suitability, researcher_review'),
        ('Outputs regenerated, reloaded and ready for comparisons',verified and exports_ok,'roundtrip_validation, run_record'),
    ]
    frame=pd.DataFrame(criteria,columns=['CRITERION','SUPPORTED','EVIDENCE'])
    frame['REVIEWED_AND_SUPPORTED']=frame.SUPPORTED & bool(review_confirmed and review_summaries_ok)
    return frame


def load_phase1_context(directory,input_hashes,expected_run):
    directory=Path(directory); reject_symlink_path(directory)
    record=json.loads((directory/'run_record.json').read_text(encoding='utf-8'))
    if record.get('run_id')!=expected_run or not record.get('phase_complete') or not record.get('review_confirmed'):
        raise ValueError('Phase 1 must be the configured completed and researcher-reviewed run')
    recorded={r['SOURCE']:r['SHA256'] for r in record['inputs']}
    if recorded!=input_hashes: raise ValueError('Raw sources differ from the approved Phase 1 run')
    start,end=pd.Timestamp(record['observation_start']),pd.Timestamp(record['observation_end_exclusive'])
    if start.day!=1 or end.day!=1 or start+pd.DateOffset(months=24)!=end:
        raise ValueError('The approved observation interval must contain 24 full calendar months')
    expected=set(pd.date_range(start,end,freq='MS',inclusive='left').strftime('%Y-%m-%d'))
    if set(record.get('coverage',{}))!=expected or set(record['coverage'].values())!={'covered'} or not record.get('observation_window_basis'):
        raise ValueError('Carry forward the approved coverage declaration; do not infer coverage')
    manifest=directory/'artifacts'/'artifact_manifest.csv'
    with manifest.open(encoding='utf-8',newline='') as stream: entries=list(csv.DictReader(stream,delimiter=';'))
    if not entries or len({r['FILE'] for r in entries})!=len(entries): raise ValueError('Invalid Phase 1 artifact manifest')
    required={'run_record.json','phase1_report.md','tables/preparation_decisions.parquet','tables/completion_checklist.parquet','tables/evidence_manifest.parquet'}
    if not required.issubset({r['FILE'] for r in entries}): raise ValueError('Required Phase 1 handoff artifacts absent')
    for row in entries:
        relative=Path(row['FILE'])
        if relative.is_absolute() or '..' in relative.parts: raise ValueError('Invalid artifact path')
        path=directory/relative; reject_symlink_path(path)
        if not path.is_file() or path.stat().st_size!=int(row['BYTES']) or sha256_file(path)!=row['SHA256']:
            raise ValueError('Phase 1 artifact integrity failure: '+relative.as_posix())
    return record,start,end


def source_fingerprint(path):
    notebook=json.loads(Path(path).read_text(encoding='utf-8'))
    # Authored cell contents/order only; saving outputs does not change this fingerprint.
    material=[{'cell_type':c['cell_type'],'source':''.join(c['source'])} for c in notebook['cells']]
    return hashlib.sha256(json.dumps(material,ensure_ascii=False,sort_keys=True).encode()).hexdigest()


def history_suitability(profiles,quality,roles):
    joined=profiles.merge(quality,on=PROFILE_KEY,validate='one_to_one').merge(roles[['CUSTOMER_ID','ROLE']],on='CUSTOMER_ID',validate='many_to_one')
    rows=[]
    for (customer,currency,role),group in joined.groupby(['CUSTOMER_ID','TRANSACTIONCURRENCY','ROLE']):
        rows.append(dict(CUSTOMER_ID=customer,TRANSACTIONCURRENCY=currency,ROLE=role,MONTHS=len(group),
            ASSESSABLE_COUNT_MONTHS=int(group.ORDERCOUNT.notna().sum()),
            ASSESSABLE_MONEY_MONTHS=int(group.TOTALORDERNETVALUE.notna().sum()),
            POSITIVE_COUNT_MONTHS=int(group.ORDERCOUNT.gt(0).fillna(False).sum()),
            OBSERVED_ELIGIBLE_ORDERCOUNT=int(group.ELIGIBLE_ORDERCOUNT.sum()),
            UNRESOLVED_ORDERCOUNT=int(group.UNRESOLVED_ORDERCOUNT.sum()),B_ORDERCOUNT=int(group.B_ORDERCOUNT.sum()),
            RESTRICTION='; '.join(sorted(set(v for v in group.RESTRICTION if pd.notna(v) and v))) or 'No preparation restriction; comparison evidence still requires Phase 3 assessment'))
    frame=pd.DataFrame(rows)
    if frame.empty:
        return pd.DataFrame(columns=['CUSTOMER_ID','TRANSACTIONCURRENCY','ROLE','MONTHS','ASSESSABLE_COUNT_MONTHS','ASSESSABLE_MONEY_MONTHS','POSITIVE_COUNT_MONTHS','OBSERVED_ELIGIBLE_ORDERCOUNT','UNRESOLVED_ORDERCOUNT','B_ORDERCOUNT','RESTRICTION'])
    for col in ('CUSTOMER_ID','TRANSACTIONCURRENCY','ROLE','RESTRICTION'): frame[col]=frame[col].astype('string')
    for col in set(frame)-{'CUSTOMER_ID','TRANSACTIONCURRENCY','ROLE','RESTRICTION'}: frame[col]=frame[col].astype('Int64')
    return frame


def select_development_cases(suitability,limit):
    development=suitability[suitability.ROLE.eq('development')].sort_values(['CUSTOMER_ID','TRANSACTIONCURRENCY'])
    selected=[]; rationale=[]
    candidates=[('B amount limitation',development[development.B_ORDERCOUNT.gt(0)]),
        ('Unresolved eligibility',development[development.UNRESOLVED_ORDERCOUNT.gt(0)]),
        ('Money less assessable than frequency',development[development.ASSESSABLE_MONEY_MONTHS.lt(development.ASSESSABLE_COUNT_MONTHS)]),
        ('Recorded but no eligible activity',development[development.OBSERVED_ELIGIBLE_ORDERCOUNT.eq(0)]),
        ('Sparse observed activity',development[development.OBSERVED_ELIGIBLE_ORDERCOUNT.gt(0)].sort_values(['OBSERVED_ELIGIBLE_ORDERCOUNT','CUSTOMER_ID'])),
        ('High observed activity',development.sort_values(['OBSERVED_ELIGIBLE_ORDERCOUNT','CUSTOMER_ID'],ascending=[False,True]))]
    for why,group in candidates:
        for customer in group.CUSTOMER_ID:
            if customer not in selected:
                selected.append(customer); rationale.append(why); break
        if len(selected)>=limit: break
    return pd.DataFrame({'CUSTOMER_ID':pd.Series(selected,dtype='string'),'SELECTION_REASON':pd.Series(rationale,dtype='string')})


def run_synthetic_checks():
    import io
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(Phase2ContractTests)
    result=unittest.TextTestRunner(stream=io.StringIO(),verbosity=0).run(suite)
    failures={str(case):detail for case,detail in result.failures+result.errors}
    if not result.wasSuccessful(): raise AssertionError('Invented-fixture checks failed: '+str(failures))
    return pd.DataFrame([{'CHECK':name,'PASSED':True,'DETAIL':'Invented fixture, independent of analysis inputs'}
        for name in unittest.defaultTestLoader.getTestCaseNames(Phase2ContractTests)])


def publish_phase2(data_dir,output_dir,orders,profiles,eligibility,quality,tables,figures,run_record,report_text,source_path=None):
    from tempfile import TemporaryDirectory
    data_dir,output_dir=Path(data_dir),Path(output_dir)
    parent=output_dir/'phase2'; reject_symlink_path(parent); parent.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(prefix='.phase2-run-',dir=parent) as temporary:
        stage=Path(temporary); current=stage/'current'; current.mkdir()
        roundtrips=[]
        canonical=[(orders,stage/'interim'/'001_order_header_data',data_dir/'interim'/'001_order_header_data'),
                   (profiles,stage/'processed'/'001_customer_monthly_profiles',data_dir/'processed'/'001_customer_monthly_profiles')]
        targets=[]
        for frame,stem,destination in canonical:
            roundtrips.append(export_table(frame,stem))
            for suffix in ('.csv','.parquet','.schema.json'): targets.append((stem.with_suffix(suffix),destination.with_suffix(suffix)))
        linked=stage/'quality'; linked.mkdir()
        for name,frame in [('order_eligibility',eligibility),('monthly_quality',quality)]:
            roundtrips.append(export_table(frame,linked/name))
        targets.append((linked,data_dir/'processed'/'phase2_quality'/'current'))
        for name,frame in tables.items(): roundtrips.append(export_table(frame,current/'tables'/name))
        roundtrips_frame=pd.DataFrame(roundtrips)
        export_table(roundtrips_frame,current/'tables'/'roundtrip_validation')
        # All actual reusable tables have been converted and reloaded before completion is evaluated.
        summaries_ok=all(bool(value.strip()) for value in run_record['researcher_review'].values())
        completion=completion_phase2(tables['validation_results'],run_record['review_confirmed'],True,True,summaries_ok)
        export_table(completion,current/'tables'/'completion_checklist')
        run_record={**run_record,'roundtrip_verified':True,'phase_complete':bool(completion.REVIEWED_AND_SUPPORTED.all())}
        fingerprints=[]
        for _,stem,destination in canonical:
            for suffix in ('.csv','.parquet','.schema.json'):
                source=stem.with_suffix(suffix)
                fingerprints.append(dict(FILE=destination.with_suffix(suffix).relative_to(data_dir.parent.parent).as_posix(),BYTES=source.stat().st_size,SHA256=sha256_file(source)))
        for source in linked.iterdir():
            destination=data_dir/'processed'/'phase2_quality'/'current'/source.name
            fingerprints.append(dict(FILE=destination.relative_to(data_dir.parent.parent).as_posix(),BYTES=source.stat().st_size,SHA256=sha256_file(source)))
        run_record['reusable_artifacts']=fingerprints
        for name,figure in figures.items():
            target=current/'figures'/f'{name}.png'; target.parent.mkdir(exist_ok=True)
            figure.savefig(target,dpi=160,bbox_inches='tight')
        (current/'run_record.json').write_text(json.dumps(run_record,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
        # Avoid an optional Markdown-table dependency; retain evidence in a fenced plain table.
        report_text+='\n## Completion checklist\n```\n'+completion.to_string(index=False)+'\n```\n'
        report_text+=f"\nPhase completion supported: {run_record['phase_complete']}. Technical exports do not replace researcher review.\n"
        (current/'phase2_report.md').write_text(report_text,encoding='utf-8')
        manifest=[]
        for file in sorted(current.rglob('*')):
            if file.is_file(): manifest.append(dict(FILE=file.relative_to(current).as_posix(),KIND=file.suffix.lstrip('.'),BYTES=file.stat().st_size,SHA256=sha256_file(file)))
        export_table(pd.DataFrame(manifest),current/'artifacts'/'artifact_manifest')
        for row in manifest:
            file=current/row['FILE']
            if file.stat().st_size!=row['BYTES'] or sha256_file(file)!=row['SHA256']: raise ValueError('Staged artifact changed')
        for item in run_record.get('inputs',[]):
            if sha256_file(data_dir/'raw'/item['FILE'])!=item['SHA256']: raise ValueError('Input changed during export')
        for name,expected in run_record.get('evidence_file_sha256',{}).items():
            path=data_dir.parent.parent/run_record['evidence_directory']/name
            if sha256_file(path)!=expected: raise ValueError('Evidence changed during export')
        if source_path is not None and source_fingerprint(source_path)!=run_record['source_notebook_sha256']:
            raise ValueError('Authored notebook cells changed during export')
        targets.append((current,parent/'current'))
        publish_targets(targets)
    return completion,run_record,roundtrips_frame


def aggregate_quality(quality,keys):
    if 'TRANSACTIONCURRENCY' not in keys: raise ValueError('Keep B amounts within currency')
    counts=['RECORDED_ORDERCOUNT','ELIGIBLE_ORDERCOUNT','EXCLUDED_ORDERCOUNT','UNRESOLVED_ORDERCOUNT','MISSING_AMOUNT_ORDERS','B_ORDERCOUNT']
    rows=[]
    for key,group in quality.groupby(keys,dropna=False,sort=True):
        if not isinstance(key,tuple): key=(key,)
        row=dict(zip(keys,key))
        row.update({name:int(group[name].sum()) for name in counts})
        row['B_RECORDED_TOTAL']=None if group.B_RECORDED_TOTAL.isna().any() else exact_sum(group.B_RECORDED_TOTAL)
        row['UNASSESSABLE_COUNT_ROWS']=int((~group.COUNT_ASSESSABLE).sum())
        row['UNASSESSABLE_MONEY_ROWS']=int((~group.MONEY_ASSESSABLE).sum())
        row['RESTRICTION']='; '.join(sorted({value for text in group.RESTRICTION.dropna() for value in text.split('; ') if value}))
        rows.append(row)
    result=pd.DataFrame(rows,columns=keys+counts+['B_RECORDED_TOTAL','UNASSESSABLE_COUNT_ROWS','UNASSESSABLE_MONEY_ROWS','RESTRICTION'])
    for col in counts+['UNASSESSABLE_COUNT_ROWS','UNASSESSABLE_MONEY_ROWS']: result[col]=result[col].astype('Int64')
    for col in keys+['RESTRICTION']:
        result[col]=pd.to_datetime(result[col]) if col=='PERIODSTART' else result[col].astype('string')
    return result


def assess_amounts(orders,start,end):
    in_scope=orders[orders.SALESORDERDATE.ge(start)&orders.SALESORDERDATE.lt(end)]
    rows=[]
    for currency,group in in_scope.groupby('TRANSACTIONCURRENCY',dropna=False):
        values=list(group.TOTALNETAMOUNT.dropna())
        rows.append(dict(TRANSACTIONCURRENCY=currency,RECORDED_ORDERCOUNT=len(group),
            MISSING_AMOUNTS=int(group.TOTALNETAMOUNT.isna().sum()),ZERO_AMOUNTS=sum(value==0 for value in values),
            NEGATIVE_AMOUNTS=sum(value<0 for value in values),
            MAX_ABSOLUTE_AMOUNT=max((value.copy_abs() for value in values),default=None)))
    frame=pd.DataFrame(rows,columns=['TRANSACTIONCURRENCY','RECORDED_ORDERCOUNT','MISSING_AMOUNTS','ZERO_AMOUNTS','NEGATIVE_AMOUNTS','MAX_ABSOLUTE_AMOUNT'])
    frame['TRANSACTIONCURRENCY']=frame.TRANSACTIONCURRENCY.astype('string')
    for col in ('RECORDED_ORDERCOUNT','MISSING_AMOUNTS','ZERO_AMOUNTS','NEGATIVE_AMOUNTS'): frame[col]=frame[col].astype('Int64')
    return frame


# ## 4 Execution
# 
# ### 4.1 Verify the approved inputs and evidence reservation - P2.01–P2.05
# 
# Missing/changed prerequisites stop this run before canonical publication. Existing outputs then remain from the preceding run. Do not repair a mismatch by deleting the reservation or choosing another seed. Review a deliberate input change explicitly.
# 
# The source fingerprint covers ordered authored Markdown/code cells, excluding saved outputs and execution counters. Raw-file hashes are checked while loading and again before publication. Phase 1 artifact integrity is verified separately from the changed Phase 2 methodological specifications.
# 

# In[6]:


from importlib.metadata import version
import uuid

RUN_ID = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:8]
SOURCE_FINGERPRINT = source_fingerprint(SOURCE_NOTEBOOK)
TABLES, FIGURES = {}, {}
sources, input_records = {}, []
for name, (stem, fields) in SOURCE_SPEC.items():
    path = CONFIG.data_dir / "raw" / f"{stem}.parquet"
    reject_symlink_path(path)
    before = sha256_file(path)
    sources[name] = pd.read_parquet(path)
    if sha256_file(path) != before:
        raise RuntimeError("Raw input changed while loading: " + path.name)
    input_records.append(dict(SOURCE=name, FILE=path.name, SHA256=before,
        ROWS=len(sources[name]), COLUMNS=len(sources[name].columns)))
input_hashes = {item["SOURCE"]: item["SHA256"] for item in input_records}
phase1_record, start, end = load_phase1_context(PHASE1_CURRENT, input_hashes, EXPECTED_PHASE1_RUN_ID)
manifest, evidence_record = load_phase1_evidence(EVIDENCE_CURRENT, input_hashes, sources["orders"].SOLDTOPARTY.astype("string").str.strip(),
    phase1_record["evidence_record"], pd.read_parquet(PHASE1_CURRENT / "tables" / "evidence_manifest.parquet"))
coverage = phase1_record["coverage"].copy()
evidence_hashes = {p.name: sha256_file(p) for p in EVIDENCE_CURRENT.iterdir()}
prepared = prepare_phase2(sources, RAW_DATE_FORMAT, DECIMAL_MARK, VERIFIED_EXCLUDED_REASONS)
orders, eligibility = prepared["orders"], prepared["eligibility"]
if orders.empty:
    raise ValueError("No represented orders: no empirical Phase 2 completion is possible")
TABLES["input_versions"] = pd.DataFrame(input_records)
TABLES["phase1_prerequisites"] = pd.DataFrame([
    dict(CHECK="Reviewed Phase 1 run and artifact integrity", PASSED=True, DETAIL=phase1_record["run_id"]),
    dict(CHECK="Same raw inputs and persisted evidence", PASSED=True, DETAIL="Loaded without resampling or rewriting"),
    dict(CHECK="24-month user-confirmed coverage", PASSED=True, DETAIL=f"{start.date()} inclusive to {end.date()} exclusive"),
])
for name in ("structural", "relationships", "lookup_quality", "header_conflicts", "parse_issues"):
    TABLES[name] = prepared[name]
TABLES["evidence_role_counts"] = manifest.groupby("ROLE").size().rename("CUSTOMERS").reset_index()
display(TABLES["phase1_prerequisites"], TABLES["evidence_role_counts"])
for name in ("structural", "relationships", "lookup_quality", "parse_issues"):
    frame = TABLES[name]
    display(Markdown(f"**{name}:** showing {min(PREVIEW_ROWS, len(frame))} of {len(frame)} rows."), frame.head(PREVIEW_ROWS))


# ### 4.2 Construct the canonical orders, profiles and linked quality - P2.06–P2.14
# 
# The interim table contains the exact 15 documented columns and retains technically representable excluded/out-of-window orders. The profile table contains the exact eight documented columns. Full-row deduplication and header consistency precede one-row-per-order representation and validated left joins. Blank keys never match.
# 
# For every recorded in-window customer-currency pair, expand the justified observation interval. **Covered zero eligible orders** means count/total zero and undefined average. An excluded-only month may have zero eligible activity despite recorded orders. Unknown eligibility withholds all three complete measures; missing eligible amounts withhold only money. Observed eligible contributions remain separately labelled in linked quality, not substituted for complete measures.
# 
# Compute money with Decimal: exact sums retain source precision; repeating averages use at least 50 significant digits with the documented Decimal division context. Display rounding does not alter decisions or exported values. Money remains currency-specific. B contributions retain their limitation through the linked records, including aggregates and later comparison windows.
# 

# In[7]:


profiles, quality = build_phase2_profiles(orders, eligibility, start, end, coverage)
if profiles.empty:
    raise ValueError("No recorded customer-currency pairs in the approved observation interval")
roles = manifest[["CUSTOMER_ID", "ROLE"]]
order_roles = orders[["SALESORDER", "SOLDTOPARTY"]].merge(roles, how="left", left_on="SOLDTOPARTY", right_on="CUSTOMER_ID", validate="many_to_one")
if order_roles.ROLE.isna().any():
    raise ValueError("Represented orders without an existing evidence role")
eligibility = eligibility.merge(order_roles[["SALESORDER", "CUSTOMER_ID", "ROLE"]], on="SALESORDER", validate="one_to_one")
eligibility["IN_OBSERVATION_WINDOW"] = orders.SALESORDERDATE.ge(start).to_numpy() & orders.SALESORDERDATE.lt(end).to_numpy()
quality = quality.merge(roles, on="CUSTOMER_ID", validate="many_to_one")
suitability = history_suitability(profiles, quality.drop(columns="ROLE"), roles)
development_ids = set(manifest.loc[manifest.ROLE.eq("development"), "CUSTOMER_ID"])
development_profiles = profiles[profiles.CUSTOMER_ID.isin(development_ids)].copy()
if development_profiles.empty:
    raise ValueError("No in-window development profiles for the required preparation review")
development_quality = quality[quality.ROLE.eq("development")].copy()
development_eligibility = eligibility[eligibility.ROLE.eq("development")].copy()
development_orders = orders[orders.SOLDTOPARTY.isin(development_ids)].copy()
TABLES["development_profiles"] = development_profiles
TABLES["development_monthly_quality"] = development_quality
TABLES["development_order_eligibility"] = development_eligibility
TABLES["history_suitability"] = suitability[suitability.ROLE.eq("development")].copy()
TABLES["monthly_overall"] = aggregate_phase2(development_profiles, ["PERIODSTART", "TRANSACTIONCURRENCY"])
TABLES["development_interval_summary"] = aggregate_phase2(development_profiles, ["CUSTOMER_ID", "TRANSACTIONCURRENCY"])
TABLES["development_interval_summary"]["WINDOWSTART"] = start
TABLES["development_interval_summary"]["WINDOWEND_EXCLUSIVE"] = end
TABLES["monthly_industry"] = aggregate_phase2(development_profiles, ["PERIODSTART", "TRANSACTIONCURRENCY", "INDUSTRY", "INDUSTRY_TEXT"])
# Companion quality summarizes the same development population; B amounts are recorded values, not rejected portions.
TABLES["monthly_quality_summary"] = aggregate_quality(development_quality, ["PERIODSTART", "TRANSACTIONCURRENCY"])
TABLES["selection_effects"] = development_eligibility.merge(development_orders[["SALESORDER", "TRANSACTIONCURRENCY"]], on="SALESORDER", validate="one_to_one").groupby(["IN_OBSERVATION_WINDOW", "TRANSACTIONCURRENCY", "ELIGIBILITY", "ELIGIBILITY_REASON"], dropna=False).agg(
    SOURCE_ROWS=("SOURCE_ROWS", "sum"), ORDERS=("SALESORDER", "nunique"), CUSTOMERS=("CUSTOMER_ID", "nunique")).reset_index()
issue_rows = []
for issue in sorted({issue for value in development_eligibility.ALL_ISSUES.dropna() for issue in value.split("; ") if issue}):
    affected = development_eligibility[development_eligibility.ALL_ISSUES.fillna("").map(lambda text: issue in text.split("; "))]
    issue_rows.append(dict(ISSUE=issue, SOURCE_ROWS=int(affected.SOURCE_ROWS.sum()), ORDERS=affected.SALESORDER.nunique(), CUSTOMERS=affected.CUSTOMER_ID.nunique()))
TABLES["overlapping_issues"] = pd.DataFrame(issue_rows, columns=["ISSUE", "SOURCE_ROWS", "ORDERS", "CUSTOMERS"])
for name in ("selection_effects", "overlapping_issues", "monthly_overall", "monthly_industry", "history_suitability"):
    frame = TABLES[name]
    display(Markdown(f"**{name} (development):** showing {min(PREVIEW_ROWS, len(frame))} of {len(frame)} rows."), frame.head(PREVIEW_ROWS))

TABLES["development_amount_flags"] = assess_amounts(development_orders, start, end)
industry_quality = development_quality.merge(development_profiles[PROFILE_KEY + ["INDUSTRY", "INDUSTRY_TEXT"]], on=PROFILE_KEY, validate="one_to_one")
TABLES["monthly_industry_quality"] = aggregate_quality(industry_quality, ["PERIODSTART", "TRANSACTIONCURRENCY", "INDUSTRY", "INDUSTRY_TEXT"])
TABLES["interval_quality"] = aggregate_quality(development_quality, ["CUSTOMER_ID", "TRANSACTIONCURRENCY"])
display(TABLES["development_amount_flags"])


# ### 4.3 Development review cases and preparation overview - P2.13–P2.15
# 
# Select deterministic development customers for preparation checks: B contributions, unresolved eligibility, money-only restrictions, excluded-only records, sparse and high activity where available. These are review cases, not detected changes or representative prevalence estimates. Inspect the exported selected orders/profiles and linked monthly quality together.
# 
# Frequency can remain assessable when money is not. Full monthly rows and long windows are not automatically sufficient evidence for detection. Phase 3 must choose and justify evidence requirements; no minimum annual activity or recent-order filter is introduced here. For any multi-month window, sum complete counts/totals within currency, propagate missing contributions, and recompute total/count average. Do not average monthly averages.
# 
# `development_interval_summary` aggregates the entire approved interval per customer/currency. It demonstrates the longer-window sum/average contract, without selecting detection window lengths.
# 
# The selected order export retains each selected development customer's full represented extract, including orders outside the approved observation interval. Restrict its dates to the declared start/end when reconciling monthly profiles; outside-interval rows remain inventory context, not profile contributions. Likewise, overlapping-issue summaries may cover the full development extract, while monthly quality and in-window selection rows refer to the 24-month interval.
# 

# In[8]:


selection = select_development_cases(suitability, MAX_REVIEW_CASES)
assert set(selection.CUSTOMER_ID).issubset(development_ids)
TABLES["development_case_selection"] = selection
selected_ids = set(selection.CUSTOMER_ID)
TABLES["selected_development_profiles"] = development_profiles[development_profiles.CUSTOMER_ID.isin(selected_ids)]
TABLES["selected_development_orders"] = development_orders[development_orders.SOLDTOPARTY.isin(selected_ids)]
TABLES["selected_development_quality"] = development_quality[development_quality.CUSTOMER_ID.isin(selected_ids)]
display(selection)
for name in ("selected_development_profiles", "selected_development_orders"):
    frame = TABLES[name]
    display(Markdown(f"**{name}:** showing {min(PREVIEW_ROWS, len(frame))} of {len(frame)} rows; inspect full exports for review."), frame.head(PREVIEW_ROWS))
if not development_quality.empty:
    currencies = sorted(development_quality.TRANSACTIONCURRENCY.dropna().unique())
    figure, axes = plt.subplots(len(currencies), 1, figsize=(12, 3.6 * len(currencies)), squeeze=False)
    for axis, currency in zip(axes[:, 0], currencies):
        summary = TABLES["monthly_quality_summary"]
        group = summary[summary.TRANSACTIONCURRENCY.eq(currency)]
        axis.plot(group.PERIODSTART, group.RECORDED_ORDERCOUNT, marker="o", label="Recorded orders")
        axis.plot(group.PERIODSTART, group.ELIGIBLE_ORDERCOUNT, marker="o", label="Observed eligible orders (A/B)")
        axis.plot(group.PERIODSTART, group.B_ORDERCOUNT, marker="o", label="Included B orders; amount meaning unknown")
        axis.plot(group.PERIODSTART, group.UNRESOLVED_ORDERCOUNT, marker="o", label="Unresolved eligibility")
        axis.set(xlim=(start, end), ylabel="Orders", title=f"Development preparation inventory ({currency}); observed contributions")
        axis.legend(fontsize=8); axis.grid(alpha=.2)
    figure.suptitle("Recorded, eligible, B and unresolved orders; inventory is distinct from complete monthly measures")
    figure.tight_layout(); FIGURES["development_preparation_inventory"] = figure
    display(figure); plt.close(figure)


# ## 5 Validation of results
# 
# ### 5.1 Current-run reconciliation and invented-fixture contracts - P2.15–P2.17
# 
# The run reconciliation checks canonical keys/schemas, eligibility membership, complete pair grids, exact once-per-order amounts, count/total/average formulas, null propagation and zero-month invariance. Raw enrichment was checked against every original header column before projection into the canonical schema.
# 
# The definition-only tests below use wholly invented inputs and temporary directories. They do not execute analytical notebook cells or read repository datasets. Their results establish software contracts, not ERP semantics or empirical suitability. Export round trips are verified in Section 7 before publication and completion is evaluated only afterward. If a check fails, resolve it and restart from the beginning; do not confirm the review flag.
# 

# In[9]:


import unittest
from tempfile import TemporaryDirectory
from unittest.mock import patch
from types import SimpleNamespace


def invented_sources():
    # Entirely invented IDs, dates, amounts and mappings, independent of repository data.
    rows = [
        ('00001','A','10.00','EUR','0001','01.10.2024'),
        ('00002','B','20.125','EUR','0001','01.10.2024'),
        ('00003','C','900.00','EUR','0001','01.10.2024'),
        ('00004',None,'4.00','EUR','0001','01.11.2024'),
        ('00005','A',None,'EUR','0002','01.10.2024'),
        ('00006','A','0.00','GBP','0001','01.12.2024'),
        ('00007','A','-2.00','EUR','0003','01.12.2024'),
        ('00008','C','8.00','EUR','0004','01.10.2024'),
        ('00009','A','3.00','EUR','0005','01.09.2024'),
    ]
    orders = pd.DataFrame([dict(SALESORDER=oid, SALESORDERTYPE='OR',
        OVERALLSDPROCESSSTATUS='B', SDDOCUMENTREASON='00',
        OVERALLSDDOCUMENTREJECTIONSTS=status, SALESORDERDATE=day,
        SOLDTOPARTY=customer, TOTALNETAMOUNT=amount, TRANSACTIONCURRENCY=currency,
        SALESORDERITEM='000010') for oid,status,amount,currency,customer,day in rows])
    orders = pd.concat([orders,orders.iloc[[0]]],ignore_index=True)
    return dict(orders=orders,
        customers=pd.DataFrame({'CUSTOMER':['0001','0002','0004','0005'], 'INDUSTRY':['01','01',None,'01']}),
        reasons=pd.DataFrame({'SDDOCUMENTREASON':['00'], 'SDDOCUMENTREASON_TEXT':['Invented reason']}),
        industries=pd.DataFrame({'INDUSTRY':['01'], 'INDUSTRY_TEXT':['Invented industry']}))


class Phase2ContractTests(unittest.TestCase):
    def setUp(self):
        self.sources = invented_sources()
        self.start,self.end = pd.Timestamp('2024-10-01'),pd.Timestamp('2026-10-01')
        self.coverage = dict.fromkeys(pd.date_range(self.start,self.end,freq='MS',inclusive='left').strftime('%Y-%m-%d'),'covered')

    def prepare(self):
        return prepare_phase2(self.sources,'%d.%m.%Y','.',{})

    def profiles(self):
        prepared=self.prepare()
        return build_phase2_profiles(prepared['orders'],prepared['eligibility'],self.start,self.end,self.coverage)

    def row(self,profiles,customer,month,currency='EUR'):
        return profiles[(profiles.CUSTOMER_ID==customer)&(profiles.PERIODSTART==pd.Timestamp(month))&(profiles.TRANSACTIONCURRENCY==currency)].iloc[0]

    def test_population_b_and_once_per_order_amounts(self):
        prepared=self.prepare(); p,q=self.profiles(); row=self.row(p,'0001','2024-10-01')
        self.assertEqual(list(prepared['orders']),INTERIM_COLUMNS)
        self.assertEqual(len(prepared['orders']),9)
        self.assertEqual(row.ORDERCOUNT,2)
        self.assertEqual(row.TOTALORDERNETVALUE,Decimal('30.125'))
        self.assertEqual(row.AVGORDERNETVALUE,Decimal('15.0625'))
        quality=self.row(q,'0001','2024-10-01')
        self.assertEqual(quality.B_ORDERCOUNT,1)
        self.assertEqual(quality.B_RECORDED_TOTAL,Decimal('20.125'))

    def test_unknown_status_withholds_complete_count_and_money(self):
        p,q=self.profiles(); row=self.row(p,'0001','2024-11-01')
        self.assertTrue(pd.isna(row.ORDERCOUNT)); self.assertTrue(pd.isna(row.TOTALORDERNETVALUE))
        self.assertEqual(self.row(q,'0001','2024-11-01').UNRESOLVED_ORDERCOUNT,1)

    def test_missing_amount_keeps_count(self):
        p,q=self.profiles(); row=self.row(p,'0002','2024-10-01')
        self.assertEqual(row.ORDERCOUNT,1); self.assertTrue(pd.isna(row.TOTALORDERNETVALUE))
        self.assertTrue(pd.isna(row.AVGORDERNETVALUE))

    def test_grid_zero_excluded_only_and_currencies(self):
        p,q=self.profiles()
        self.assertEqual(list(p),PROFILE_COLUMNS); self.assertEqual(len(p),5*24)
        self.assertFalse(p.CUSTOMER_ID.eq('0005').any())
        row=self.row(p,'0004','2024-10-01'); self.assertEqual(row.ORDERCOUNT,0)
        self.assertEqual(row.TOTALORDERNETVALUE,Decimal(0)); self.assertTrue(pd.isna(row.AVGORDERNETVALUE))
        self.assertEqual(self.row(q,'0004','2024-10-01').RECORDED_ORDERCOUNT,1)
        self.assertEqual(self.row(p,'0001','2024-10-01','GBP').ORDERCOUNT,0)
        self.assertEqual(self.row(p,'0001','2024-12-01','GBP').ORDERCOUNT,1)
        self.assertTrue(pd.isna(self.row(p,'0001','2026-09-01').AVGORDERNETVALUE))

    def test_unknown_and_incomplete_coverage_are_not_zero(self):
        prepared=self.prepare(); coverage=self.coverage.copy(); coverage['2024-12-01']='unknown'
        p,q=build_phase2_profiles(prepared['orders'],prepared['eligibility'],self.start,self.end,coverage)
        self.assertTrue(p.loc[p.PERIODSTART.eq(pd.Timestamp('2024-12-01')),'ORDERCOUNT'].isna().all())
        p,q=build_phase2_profiles(prepared['orders'],prepared['eligibility'],pd.Timestamp('2024-10-02'),self.end,self.coverage)
        self.assertTrue(p.loc[p.PERIODSTART.eq(pd.Timestamp('2024-10-01')),'ORDERCOUNT'].isna().all())

    def test_unmatched_context_and_negative_amount_are_retained(self):
        p,q=self.profiles(); row=self.row(p,'0003','2024-12-01')
        self.assertTrue(pd.isna(row.INDUSTRY)); self.assertEqual(row.TOTALORDERNETVALUE,Decimal('-2.00'))

    def test_conflicts_and_unassignable_orders_block_profiles(self):
        raw=self.sources['orders']; extra=raw.iloc[[0]].copy(); extra['TOTALNETAMOUNT']='11.00'
        self.sources['orders']=pd.concat([raw,extra],ignore_index=True)
        with self.assertRaises(ValueError): self.prepare()
        self.sources=invented_sources(); self.sources['orders'].loc[0,'SOLDTOPARTY']=None
        self.sources['orders']=self.sources['orders'].iloc[:-1]
        prepared=self.prepare()
        with self.assertRaises(ValueError): build_phase2_profiles(prepared['orders'],prepared['eligibility'],self.start,self.end,self.coverage)

    def test_numeric_ids_float_money_and_conflicting_lookups_fail(self):
        self.sources['orders']['SALESORDER']=1
        with self.assertRaises(TypeError): self.prepare()
        self.sources=invented_sources(); self.sources['orders']['TOTALNETAMOUNT']=1.5
        with self.assertRaises(TypeError): self.prepare()
        self.sources=invented_sources(); self.sources['customers']=pd.DataFrame({'CUSTOMER':['0001','0001'],'INDUSTRY':['01','02']})
        with self.assertRaises(ValueError): self.prepare()

    def test_null_join_keys_never_match(self):
        left=pd.DataFrame({'KEY':pd.Series([None,'00'],dtype='string')})
        right=pd.DataFrame({'KEY':pd.Series([None,'00'],dtype='string'),'TEXT':['wrong','right']})
        result=safe_left_join(left,right,'KEY','KEY')
        self.assertTrue(pd.isna(result.TEXT.iloc[0])); self.assertEqual(result.TEXT.iloc[1],'right')

    def test_aggregate_propagation_and_weighted_average(self):
        p,q=self.profiles(); a=aggregate_phase2(p,['PERIODSTART','TRANSACTIONCURRENCY'])
        row=a[(a.PERIODSTART==pd.Timestamp('2024-10-01'))&(a.TRANSACTIONCURRENCY=='EUR')].iloc[0]
        self.assertEqual(row.ORDERCOUNT,3); self.assertTrue(pd.isna(row.TOTALORDERNETVALUE))
        row=a[(a.PERIODSTART==pd.Timestamp('2024-11-01'))&(a.TRANSACTIONCURRENCY=='EUR')].iloc[0]
        self.assertTrue(pd.isna(row.ORDERCOUNT))
        fixture=pd.DataFrame({'TRANSACTIONCURRENCY':['EUR','EUR'],'ORDERCOUNT':pd.array([1,3],dtype='Int64'),'TOTALORDERNETVALUE':[Decimal(10),Decimal(90)]})
        row=aggregate_phase2(fixture,['TRANSACTIONCURRENCY']).iloc[0]
        self.assertEqual(row.ORDERCOUNT,4); self.assertEqual(row.AVGORDERNETVALUE,Decimal(25))
        with self.assertRaises(ValueError): aggregate_phase2(fixture,[])

    def test_empty_profiles_have_nullable_typed_schema(self):
        prepared=self.prepare(); empty=prepared['orders'].iloc[:0]; eligibility=prepared['eligibility'].iloc[:0]
        p,q=build_phase2_profiles(empty,eligibility,self.start,self.end,self.coverage)
        self.assertTrue(p.empty); self.assertEqual(list(p),PROFILE_COLUMNS)
        self.assertEqual(str(p.ORDERCOUNT.dtype),'Int64')
        with TemporaryDirectory() as tmp:
            export_table(p,Path(tmp)/'empty')
            schema=pq.read_schema(Path(tmp)/'empty.parquet')
            self.assertTrue(pa.types.is_decimal(schema.field('TOTALORDERNETVALUE').type))
            self.assertTrue(pa.types.is_string(schema.field('CUSTOMER_ID').type))

    def test_exact_decimal_roundtrip_and_literal_codes(self):
        with TemporaryDirectory() as tmp:
            frame=pd.DataFrame({'CUSTOMER_ID':pd.Series(['0001','NULL',None],dtype='string'),
                'PERIODSTART':pd.to_datetime(['2024-10-01']*3),
                'ORDERCOUNT':pd.array([1,None,0],dtype='Int64'),
                'TOTALORDERNETVALUE':[Decimal('12345678901234567890.12345678901234567890'),None,Decimal(0)],
                'AVGORDERNETVALUE':[Decimal('0.33333333333333333333333333333333333333333333333333'),None,None]})
            stem=Path(tmp)/'profile'; export_table(frame,stem); restored=pq.read_table(stem.with_suffix('.parquet')).to_pandas()
            self.assertEqual(restored.CUSTOMER_ID.iloc[0],'0001'); self.assertEqual(restored.CUSTOMER_ID.iloc[1],'NULL')
            self.assertEqual(restored.TOTALORDERNETVALUE.iloc[0],frame.TOTALORDERNETVALUE.iloc[0])
            self.assertTrue(pd.isna(restored.ORDERCOUNT.iloc[1]))

    def test_reconciliation_detects_changed_values(self):
        prepared=self.prepare(); p,q=self.profiles()
        checks=validate_phase2(prepared['orders'],prepared['eligibility'],p,q,self.start,self.end)
        self.assertTrue(checks.PASSED.all())
        p.loc[p.index[0],'ORDERCOUNT']=999
        with self.assertRaises(AssertionError): validate_phase2(prepared['orders'],prepared['eligibility'],p,q,self.start,self.end)

    def test_evidence_reuse_checks_hashes_membership_and_never_resamples(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp); manifest=pd.DataFrame({'CUSTOMER_ID':pd.Series(['0001','0002'],dtype='string'),
                'ROLE':pd.Series(['development','evaluation'],dtype='string'),
                'ASSIGNMENT_SHA256':pd.Series(['a','b'],dtype='string'), 'PRIOR_EXPOSURE_RECORDED':[False,False]})
            export_table(manifest,root/'evidence_manifest')
            (root/'evidence_record.json').write_text(json.dumps({'input_hashes':{'orders':'abc'}}))
            before={p.name:p.read_bytes() for p in root.iterdir()}
            roles,record=load_phase1_evidence(root,{'orders':'abc'},['0001','0002'],{'input_hashes':{'orders':'abc'}},manifest)
            self.assertEqual(roles.ROLE.tolist(),['development','evaluation'])
            self.assertEqual(before,{p.name:p.read_bytes() for p in root.iterdir()})
            with self.assertRaises(ValueError): load_phase1_evidence(root,{'orders':'changed'},['0001','0002'],{'input_hashes':{'orders':'abc'}},manifest)
            with self.assertRaises(ValueError): load_phase1_evidence(root,{'orders':'abc'},['0003'],{'input_hashes':{'orders':'abc'}},manifest)

    def test_publication_replaces_and_rolls_back_multiple_targets(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp); first=root/'first'; second=root/'second'; first.write_text('old1'); second.write_text('old2')
            s1=root/'new1'; s2=root/'new2'; s1.write_text('new1'); s2.write_text('new2')
            original=Path.replace
            def fail_second(path,target):
                if path.name.startswith('.phase2-stage-') and Path(target)==second:
                    raise OSError('invented publication failure')
                return original(path,target)
            with patch.object(Path,'replace',fail_second):
                with self.assertRaises(OSError): publish_targets([(s1,first),(s2,second)])
            self.assertEqual(first.read_text(),'old1'); self.assertEqual(second.read_text(),'old2')
            publish_targets([(s1,first),(s2,second)])
            self.assertEqual(first.read_text(),'new1'); self.assertEqual(second.read_text(),'new2')

    def test_development_selection_never_returns_evaluation_customers(self):
        p,q=self.profiles()
        roles=pd.DataFrame({'CUSTOMER_ID':['0001','0002','0003','0004','0005'],
            'ROLE':['evaluation','development','development','development','evaluation']})
        suitability=history_suitability(p,q,roles)
        selection=select_development_cases(suitability,6)
        self.assertNotIn('0001',selection.CUSTOMER_ID.tolist())
        self.assertNotIn('0005',selection.CUSTOMER_ID.tolist())
        self.assertTrue(set(selection.CUSTOMER_ID).issubset({'0002','0003','0004'}))

    def test_complete_publication_has_manifest_and_real_roundtrips(self):
        prepared=self.prepare(); p,q=self.profiles()
        checks=validate_phase2(prepared['orders'],prepared['eligibility'],p,q,self.start,self.end)
        with TemporaryDirectory() as tmp:
            root=Path(tmp); data=root/'data'/'data-example'; output=root/'outputs'/'exports'
            record={'researcher_review':{'invented':'reviewed fixture'},'review_confirmed':False,'inputs':[]}
            completion,run,roundtrips=publish_phase2(data,output,prepared['orders'],p,prepared['eligibility'],q,
                {'validation_results':checks},{},record,'# Invented report\n')
            self.assertFalse(run['phase_complete']); self.assertTrue(run['roundtrip_verified'])
            self.assertTrue(roundtrips.ROUNDTRIP_VERIFIED.all())
            self.assertTrue((data/'processed/001_customer_monthly_profiles.parquet').is_file())
            self.assertTrue((data/'processed/phase2_quality/current/monthly_quality.parquet').is_file())
            current=output/'phase2/current'
            self.assertEqual((current/'phase2_report.md').read_text().count('# Invented report'),1)
            with (current/'artifacts/artifact_manifest.csv').open() as stream:
                entries=list(csv.DictReader(stream,delimiter=';'))
            for row in entries:
                file=current/row['FILE']
                self.assertEqual(sha256_file(file),row['SHA256'])
                self.assertEqual(file.stat().st_size,int(row['BYTES']))

    def test_phase1_provenance_requires_review_and_exact_coverage(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp); (root/'artifacts').mkdir(); (root/'tables').mkdir()
            record={'run_id':'invented','phase_complete':True,'review_confirmed':True,
                'inputs':[{'SOURCE':'orders','SHA256':'abc'}], 'observation_start':'2024-10-01',
                'observation_end_exclusive':'2026-10-01','coverage':self.coverage,
                'observation_window_basis':'Invented declaration'}
            for name in ['phase1_report.md','tables/preparation_decisions.parquet','tables/completion_checklist.parquet','tables/evidence_manifest.parquet']:
                (root/name).write_text('invented payload')
            def write_record():
                (root/'run_record.json').write_text(json.dumps(record))
                entries=[dict(FILE=name,BYTES=(root/name).stat().st_size,SHA256=sha256_file(root/name))
                    for name in ['run_record.json','phase1_report.md','tables/preparation_decisions.parquet','tables/completion_checklist.parquet','tables/evidence_manifest.parquet']]
                pd.DataFrame(entries).to_csv(root/'artifacts/artifact_manifest.csv',sep=';',index=False)
            write_record(); restored,start,end=load_phase1_context(root,{'orders':'abc'},'invented')
            self.assertEqual(start,self.start); self.assertEqual(end,self.end)
            record['review_confirmed']=False; write_record()
            with self.assertRaises(ValueError): load_phase1_context(root,{'orders':'abc'},'invented')
            record['review_confirmed']=True; record['coverage']={}; write_record()
            with self.assertRaises(ValueError): load_phase1_context(root,{'orders':'abc'},'invented')

    def test_quality_aggregation_carries_B_amounts_and_restrictions(self):
        p,q=self.profiles()
        result=aggregate_quality(q,['PERIODSTART','TRANSACTIONCURRENCY'])
        row=result[(result.PERIODSTART==pd.Timestamp('2024-10-01'))&(result.TRANSACTIONCURRENCY=='EUR')].iloc[0]
        self.assertEqual(row.B_ORDERCOUNT,1); self.assertEqual(row.B_RECORDED_TOTAL,Decimal('20.125'))
        self.assertIn('B_recorded_amount_semantics_unknown',row.RESTRICTION)
        self.assertEqual(row.MISSING_AMOUNT_ORDERS,1)

    def test_amount_flags_do_not_exclude_zero_or_negative(self):
        prepared=self.prepare()
        result=assess_amounts(prepared['orders'],self.start,self.end)
        eur=result[result.TRANSACTIONCURRENCY.eq('EUR')].iloc[0]
        self.assertEqual(eur.NEGATIVE_AMOUNTS,1); self.assertEqual(eur.MISSING_AMOUNTS,1)
        gbp=result[result.TRANSACTIONCURRENCY.eq('GBP')].iloc[0]
        self.assertEqual(gbp.ZERO_AMOUNTS,1)
        self.assertEqual(len(prepared['orders']),9)

    def test_self_consistent_reassignment_cannot_replace_approved_reservation(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp); record={'input_hashes':{'orders':'abc'}}
            approved=pd.DataFrame({'CUSTOMER_ID':pd.Series(['0001','0002'],dtype='string'),
                'ROLE':pd.Series(['development','evaluation'],dtype='string'),
                'ASSIGNMENT_SHA256':pd.Series(['a','b'],dtype='string'), 'PRIOR_EXPOSURE_RECORDED':[False,False]})
            changed=approved.copy(); changed['ROLE']=pd.Series(['evaluation','development'],dtype='string')
            export_table(changed,root/'evidence_manifest')
            (root/'evidence_record.json').write_text(json.dumps(record))
            with self.assertRaises(ValueError):
                load_phase1_evidence(root,{'orders':'abc'},['0001','0002'],record,approved)

    def test_review_flag_cannot_override_failed_criteria(self):
        checks=pd.DataFrame({'CHECK':['invented'],'PASSED':[True],'DETAIL':['fixture']})
        result=completion_phase2(checks,False,True,True,True)
        self.assertFalse(result.REVIEWED_AND_SUPPORTED.any())
        checks.loc[0,'PASSED']=False
        self.assertFalse(completion_phase2(checks,True,True,True,True).REVIEWED_AND_SUPPORTED.all())
        checks.loc[0,'PASSED']=True
        self.assertTrue(completion_phase2(checks,True,True,True,True).REVIEWED_AND_SUPPORTED.all())

    def test_evidence_parquet_role_join_preserves_profile_key_types(self):
        prepared=self.prepare(); profiles,quality=self.profiles()
        with TemporaryDirectory() as temporary:
            directory=Path(temporary)
            approved=pd.DataFrame({'CUSTOMER_ID':['0001','0002','0003','0004','0005'],
                'ROLE':['development','development','development','development','evaluation'],
                'ASSIGNMENT_SHA256':['a','b','c','d','e'],
                'PRIOR_EXPOSURE_RECORDED':[False]*5})
            record={'input_hashes':{'orders':'invented-hash'}}
            export_table(approved,directory/'evidence_manifest')
            (directory/'evidence_record.json').write_text(json.dumps(record))
            loaded,_=load_phase1_evidence(directory,record['input_hashes'],approved.CUSTOMER_ID,record,approved)
            roles=loaded[['CUSTOMER_ID','ROLE']]
            linked_quality=quality.merge(roles,on='CUSTOMER_ID',validate='many_to_one')
            # Same role-enrichment boundary as the real run, applied only to invented inputs.
            checks=validate_phase2(prepared['orders'],prepared['eligibility'],profiles,linked_quality,self.start,self.end)
            self.assertTrue(checks.PASSED.all())
            self.assertEqual(str(linked_quality.CUSTOMER_ID.dtype),'string')
            self.assertEqual(linked_quality.CUSTOMER_ID.iloc[0],'0001')
            self.assertEqual(linked_quality.ROLE.iloc[0],'development')
            # Key comparisons must still reject actual customer-value corruption.
            linked_quality.loc[0,'CUSTOMER_ID']='different-customer'
            with self.assertRaises(AssertionError):
                validate_phase2(prepared['orders'],prepared['eligibility'],profiles,linked_quality,self.start,self.end)


# In[10]:


TABLES["synthetic_validation"] = run_synthetic_checks()
TABLES["validation_results"] = validate_phase2(orders, eligibility, profiles, quality, start, end)
assert set(development_profiles.CUSTOMER_ID).issubset(development_ids)
assert set(selection.CUSTOMER_ID).issubset(development_ids)
assert {p.name: sha256_file(p) for p in EVIDENCE_CURRENT.iterdir()} == evidence_hashes
TABLES["validation_results"] = pd.concat([TABLES["validation_results"], pd.DataFrame([
    dict(CHECK="Development display/selection membership", PASSED=True, DETAIL="Reserved customers excluded"),
    dict(CHECK="Persisted evidence unchanged", PASSED=True, DETAIL="Exact evidence-file hashes retained"),
])], ignore_index=True)
display(TABLES["validation_results"])
display(Markdown(f"**Invented-fixture verification:** {len(TABLES['synthetic_validation'])} checks passed. CSV/Parquet publication checks follow in Section 7."))


# ## 6 Findings and decisions
# 
# ### 6.1 Adopted rules, interpretation and researcher review
# 
# **Confirmed decisions:** reuse the Phase 1 interval and complete-coverage declaration; reuse its customer reservation; retain sparse customers and missing industry; use recorded in-window pairs across all 24 months; include A/B, exclude C; preserve unknown rejection eligibility. Missing/unknown processing codes are conservatively unresolved rather than interpreted as incomplete A/B/C. The extraction timestamp remains unknown.
# 
# **Methodological revision:** B membership is decided, but its amount semantics are not verified. All three measures use the same selected population and unadjusted recorded amounts. Neither order/rejection status establishes delivery. B-related limitations must accompany later window evidence and descriptions. Before final evaluation, predeclare a limited alternative excluding B from all three measures. Execute and report that sensitivity in Phase 6, without choosing the primary policy retrospectively.
# 
# **Current findings:** the following values are generated from the current tables. They refer to this run's example inputs and the stated evidence population. Counts of issues overlap and must not be added as disjoint exclusions. Complete monetary aggregates remain missing when a required contribution is unavailable; observed contributions are not substitutes.
# 
# **Researcher action:** inspect Section 5, the full selected profile/order/quality exports, the policy effects and the completion checklist. Populate all six `RESEARCHER_REVIEW` summaries with your assessment, investigate unexpected cases, then set `RESEARCHER_REVIEW_CONFIRMED = True` only when supported. Restart the kernel and Run All again. A flag cannot override failed prerequisites. Technical implementation does not complete this phase.
# 
# 
# **Researcher confirmation (2026-12-09):** The researcher explicitly accepted the assessment of run `20261209T170718Z-e505bb02` and its documented limitations. The six review summaries and confirmation flag record that acceptance. Restart the kernel and Run All to regenerate the reviewed report, run record and completion checklist; existing exports still describe the preceding unconfirmed run.
# 

# In[11]:


in_window_development = development_eligibility[development_eligibility.IN_OBSERVATION_WINDOW]
findings_text = "\n".join([
    f"- Structure: {len(orders):,} unique represented orders across the full extract; technically valid excluded/out-of-window records remain in interim.",
    f"- Reservation: {int(manifest.ROLE.eq('development').sum())} development and {int(manifest.ROLE.eq('evaluation').sum())} evaluation customers; no reassignment.",
    f"- Development interval: {len(in_window_development):,} recorded orders; {int(in_window_development.ELIGIBILITY.eq('eligible').sum()):,} eligible, {int(in_window_development.ELIGIBILITY.eq('excluded').sum()):,} excluded, {int(in_window_development.ELIGIBILITY.eq('unresolved').sum()):,} unresolved.",
    f"- B contribution in development: {int(development_quality.B_ORDERCOUNT.sum())} eligible orders in {int(development_quality.B_ORDERCOUNT.gt(0).sum())} monthly rows; stored amounts are included with unknown rejected-portion semantics.",
    f"- Development profiles: {len(development_profiles):,} rows; {int(development_profiles.ORDERCOUNT.notna().sum()):,} complete counts, {int(development_profiles.TOTALORDERNETVALUE.notna().sum()):,} complete totals, {int(development_profiles.AVGORDERNETVALUE.notna().sum()):,} defined averages.",
    f"- Observation: {start.date()} inclusive to {end.date()} exclusive, carried from the reviewed coverage declaration; extraction timestamp unknown.",
    "- Suitability describes preparation support, not a detection threshold or proof of stability. Currency-specific zeros do not establish overall inactivity.",
])
policy_rows = [
    ("Primary population", "Adopted by researcher 2026-12-09", "OR with rejection A/B; C excluded; unknown rejection unresolved", "Project plan 8.2.2 / discussion", B_LIMITATION),
    ("Amounts", "Adopted", "Recorded Decimal header value once; no adjustment or magnitude exclusion", "Data description 2.1 / 3.1", "Nominal recorded amounts, not realised revenue"),
    ("Missing amounts", "Adopted", "Eligible order remains counted; complete money missing", "Project plan 9.3", "Propagate missing totals into broader sums"),
    ("Histories", "Adopted by researcher", "Observed in-window pairs, all 24 covered months", "P2.12 / Phase 1 declaration", "Before first order is not verified customer tenure"),
    ("Unknown eligibility", "Adopted by researcher", "Withhold complete affected monthly measures", "P2.03 / P2.12", "Keep observed contributions separately"),
    ("Extraction timestamp", "Unknown, explicitly accepted", "Do not infer from execution/file timestamps", "P2.02 / P2.17", "Industry/status are snapshots"),
    ("Evidence", "Confirmed existing reservation", "No resampling; development-only exploration", "Phase 1 evidence record", "Final evaluation after method freeze"),
    ("B sensitivity", "Predeclared requirement for Phase 6", "Compare fixed primary A/B policy with complete B exclusion", "Project plan 8.2.2 / P6.22", "No final-evaluation tuning of primary policy"),
]
TABLES["preparation_policy"] = pd.DataFrame(policy_rows, columns=["TOPIC", "STATUS", "RULE", "EVIDENCE", "LIMITATION_OR_NEXT_ACTION"])
TABLES["feature_specification"] = pd.DataFrame([
    ("ORDERCOUNT", "SALESORDER", "Distinct eligible orders", "orders", "Missing if coverage/eligibility unresolved; covered eligible zero = 0"),
    ("TOTALORDERNETVALUE", "TOTALNETAMOUNT", "Exact sum once per eligible order", "nominal transaction currency", "Missing if any required eligible amount or count completeness is unavailable; B amount meaning unknown"),
    ("AVGORDERNETVALUE", "TOTALORDERNETVALUE / ORDERCOUNT", "Complete total / positive count", "nominal currency per order", "Undefined for zero count or missing total/count; repeating Decimal division uses at least 50 significant digits"),
], columns=["FEATURE", "SOURCE", "FORMULA", "UNIT", "MISSINGNESS_AND_LIMITATIONS"])
TABLES["researcher_review"] = pd.DataFrame([dict(TOPIC=key, REVIEW=value, CONFIRMED=RESEARCHER_REVIEW_CONFIRMED) for key,value in RESEARCHER_REVIEW.items()])
TABLES["open_issues"] = pd.DataFrame([
    dict(ISSUE="B amount semantics unknown", STATUS="Accepted primary recorded-value limitation", NEXT_ACTION="Carry B evidence into Phase 3; B-exclusion sensitivity in Phase 6"),
    dict(ISSUE="Unknown rejection/processing eligibility", STATUS="Restricted monthly measures where present", NEXT_ACTION="Review source meanings if available; never replace by A or zero"),
    dict(ISSUE="Extraction timestamp unknown", STATUS="Accepted metadata limitation", NEXT_ACTION="Record verified timestamp if later supplied; reassess changed sources"),
    dict(ISSUE="Manual execution and scientific review", STATUS="Confirmed in this run" if RESEARCHER_REVIEW_CONFIRMED and all(value.strip() for value in RESEARCHER_REVIEW.values()) else "Pending researcher review", NEXT_ACTION="Inspect current-run outputs, fill review summaries, confirm and rerun"),
])
display(Markdown(findings_text), TABLES["preparation_policy"], TABLES["open_issues"])


# ## 7 Exports and report
# 
# ### P2.16–P2.18 - Canonical data, evidence and publication
# 
# This notebook implements the required **CSV first, schema-bound conversion to Parquet, verified reload** workflow for both interim and processed stages. It retains CSV, Parquet and schema sidecars. Do not subsequently overwrite these files with the general `csv_to_parquet.py --folder interim/processed --update` commands: that utility currently infers prepared-stage types and cannot guarantee these schemas. Raw prerequisites still use the external `--folder raw` command. No external conversion is required for this notebook's prepared outputs.
# 
# Canonical reusable outputs:
# 
# - `CONFIG.data_dir / interim/001_order_header_data.{csv,parquet,schema.json}`: all represented orders, exact documented schema.
# - `CONFIG.data_dir / processed/001_customer_monthly_profiles.{csv,parquet,schema.json}`: all fixed-policy profiles, exact documented schema.
# - `CONFIG.data_dir / processed/phase2_quality/current/`: order eligibility and monthly quality in both formats with schema sidecars. Includes customer role, B contributions, coverage, observed inventory and restrictions. Downstream phases **must load this companion evidence** alongside profiles; the core schema alone cannot express these limitations.
# 
# The report, development-only summaries/review cases, verification tables, figure, run record and integrity manifest are staged under `CONFIG.output_dir / phase2/current/`. Descriptive exports are not additional canonical datasets. The run record hashes canonical data and linked quality, as well as identifying source/specification versions, evidence reservation and manual review.
# 
# All destinations are staged and verified before replacement, with rollback across canonical data and the report folder if replacement fails. This protects prior outputs from ordinary publication failures; process/power loss during multiple replacements is not a filesystem-wide transaction. Run a single writer at a time. No automatic archive is created. The snapshot helper supports `phase2-outputs` and `phase2-quality`. From the repository root, run `uv run --locked python setup/archive_snapshot.py --target phase2-outputs` and `uv run --locked python setup/archive_snapshot.py --target phase2-quality`. Each copies its current folder to a sibling archive; add `--overwrite` only to replace an existing snapshot and `--prd` for user-managed private paths. Report links to archived tables/figures and their manifest checksums are reconciled. The canonical interim order and processed monthly-profile files are not included; their links/fingerprints remain references to the original paths.
# 
# Reports and figures use repository-root-relative links. Output tables are complete regardless of the eight-row previews. Publication includes unreviewed output with explicit incomplete status; it never makes the phase scientifically complete by itself.
# 

# In[12]:


specification_paths = ["docs/project/bachelor_thesis_project_plan.md", "docs/framework/fuucce_framework.md", "docs/project/data_description.md", "docs/project/notebook_template.md"]
run_record = {
    "run_id": RUN_ID, "executed_at_utc": datetime.now(timezone.utc).isoformat(),
    "python": platform.python_version(), "packages": {name: version(name) for name in ("pandas", "pyarrow", "matplotlib", "ipykernel")},
    "inputs": input_records, "source_notebook": repository_path(SOURCE_NOTEBOOK, repository_root), "source_notebook_sha256": SOURCE_FINGERPRINT,
    "source_fingerprint_scope": "Ordered authored Markdown/code cell contents, excluding saved outputs/execution counters",
    "specification_sha256": {path: sha256_file(repository_root / path) for path in specification_paths},
    "phase1_run_id": phase1_record["run_id"], "phase1_run_record_sha256": sha256_file(PHASE1_CURRENT / "run_record.json"),
    "phase1_artifact_manifest_sha256": sha256_file(PHASE1_CURRENT / "artifacts" / "artifact_manifest.csv"),
    "observation_start": str(start.date()), "observation_end_exclusive": str(end.date()), "coverage": coverage,
    "observation_window_basis": phase1_record["observation_window_basis"],
    "extraction_timestamp": EXTRACTION_TIMESTAMP, "source_snapshot_relation": SOURCE_SNAPSHOT_RELATION,
    "policy_version": POLICY_VERSION, "primary_rejection_statuses": ["A", "B"], "B_limitation": B_LIMITATION,
    "date_format": RAW_DATE_FORMAT, "decimal_mark": DECIMAL_MARK, "verified_excluded_reasons": VERIFIED_EXCLUDED_REASONS,
    "evidence_directory": repository_path(EVIDENCE_CURRENT, repository_root), "evidence_file_sha256": evidence_hashes,
    "evidence_record": evidence_record, "selected_development_customers": selection.CUSTOMER_ID.tolist(),
    "review_confirmed": RESEARCHER_REVIEW_CONFIRMED, "researcher_review": RESEARCHER_REVIEW,
    "interpretation_limits": "Recorded nominal values; no delivery, revenue, customer motives or independent corroboration from dependent measures",
    "phase6_sensitivity": "Predeclared complete B exclusion from the common order population; compare with fixed A/B primary policy",
    "archive_status": "Manual phase2-outputs and phase2-quality snapshots supported; canonical order/profile files are not included",
}
if source_fingerprint(SOURCE_NOTEBOOK) != SOURCE_FINGERPRINT:
    raise RuntimeError("Notebook source changed during this run; restart from disk")
if {p.name: sha256_file(p) for p in EVIDENCE_CURRENT.iterdir()} != evidence_hashes:
    raise RuntimeError("Evidence files changed during this run")
report_root = repository_path(CONFIG.output_dir / "phase2" / "current", repository_root)
report_lines = ["# Phase 2 preparation report", f"Run: `{RUN_ID}`", f"Phase 1 reference: `{phase1_record['run_id']}`",
    "## Findings", findings_text, "## Primary policy and limitations", B_LIMITATION,
    "A/B included, C excluded; unknown eligibility withholds complete monthly measures. Extraction timestamp unknown.",
    "## Researcher review", f"Confirmation recorded: {RESEARCHER_REVIEW_CONFIRMED}"]
report_lines += [f"- {key}: {value or 'Pending researcher assessment.'}" for key,value in RESEARCHER_REVIEW.items()]
report_lines += ["## Evidence and verification"]
for name,frame in TABLES.items():
    report_lines.append(f"- [{name}]({quote(report_root + '/tables/' + name + '.csv', safe='/')}): {len(frame)} rows")
for name in FIGURES:
    report_lines.append(f"![{name}]({quote(report_root + '/figures/' + name + '.png', safe='/')})")
report_lines += ["## Canonical handoff"]
for path in [CONFIG.data_dir / "interim/001_order_header_data.parquet", CONFIG.data_dir / "processed/001_customer_monthly_profiles.parquet",
             CONFIG.data_dir / "processed/phase2_quality/current/order_eligibility.parquet", CONFIG.data_dir / "processed/phase2_quality/current/monthly_quality.parquet"]:
    relative = repository_path(path, repository_root)
    report_lines.append(f"- [{path.name}]({quote(relative, safe='/')})")
report_lines += ["## Phase 3 requirements", "Load profiles with linked quality and the unchanged evidence reservation. Use development customers only. Recompute longer-window averages from complete totals/counts and carry unknown eligibility, B limitations and currency scope. Select and justify detection evidence requirements in Phase 3.",
    "## Later sensitivity", run_record["phase6_sensitivity"], "## Scope", "Example-data preparation and software verification do not establish behavioural findings or final evaluation performance."]
completion, published_record, roundtrips = publish_phase2(CONFIG.data_dir, CONFIG.output_dir, orders, profiles,
    eligibility, quality, TABLES, FIGURES, run_record, "\n".join(report_lines) + "\n", source_path=SOURCE_NOTEBOOK)
report_link = quote(report_root + "/phase2_report.md", safe="/")
display(Markdown(f"**Export verified:** {len(roundtrips)} table round trips. [Open Phase 2 report]({report_link})"))
for figure in FIGURES.values(): plt.close(figure)


# ## 8 Completion and handoff
# 
# ### P2.19 - Completion requires execution evidence and researcher confirmation
# 
# The checklist below derives from the eight Phase 2 framework criteria. A successful export is technical evidence; completion additionally requires substantive review summaries and researcher confirmation. Localised unknown eligibility and B amount limitations remain visible even after an accepted restricted preparation is reviewed. Failed prerequisites or reconciliation cannot be overridden by a flag.
# 
# **Manual execution:** reload this source from disk, reconcile unsaved editor edits, restart the configured kernel and Run All. First inspect Sections 4–6, selected orders/profiles/monthly quality, unknown-status restrictions, B contributions and the CSV/Parquet round-trip table. Fill all six review summaries and confirm only after investigation; restart and Run All again. Check report/run-record agreement and every criterion below. Do not infer completion from an old saved output.
# 
# **Phase 3 receives:** canonical interim orders, monthly profiles, linked eligibility/monthly quality, unchanged customer evidence roles, feature and policy specifications, input/output hashes and review restrictions. Keep reserved customers out of window/threshold development. No detection settings have been fixed here. Before final evaluation, freeze the full preparation/detection/assignment/description procedure and implement the separately reported B-exclusion sensitivity.
# 
# The report is linked below rather than rendered again. Snapshot creation, documentation generation and raw-Python mirror generation remain user-managed and are not performed by this notebook. This notebook's completion does not close the collaboration session.
# 

# In[13]:


display(completion)
display(Markdown(f"**Phase 2 completion supported:** {published_record['phase_complete']}. "
    "Technical export verification is separate from empirical execution and researcher review."))
display(Markdown(f"[Open Phase 2 report]({report_link})"))

