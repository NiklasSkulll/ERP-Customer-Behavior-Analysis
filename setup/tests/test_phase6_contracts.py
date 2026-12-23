"""Phase 6 definition-only checks; behavioral inputs are entirely invented.

Never execute notebook orchestration or final/pilot reserved realizations.
"""
import ast
import copy
from decimal import Decimal as D
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import pandas as pd

from test_phase3_contracts import load_helpers as phase3_helpers, invented_profiles, invented_quality
from test_phase5_contracts import load_helpers as phase5_helpers
from test_phase4_contracts import load_helpers as phase4_helpers

ROOT = Path(__file__).resolve().parents[2]
NOTEBOOK = ROOT / 'src/notebooks/006_E_phase_notebook.ipynb'


def load_helpers():
    raw = NOTEBOOK.read_text()
    b = json.loads(raw) if raw.strip() else {'cells': []}
    ns = {}
    for cell in b['cells']:
        if 'phase6-library' in cell.get('metadata', {}).get('tags', []):
            tree = ast.parse(''.join(cell['source']))
            if any(not isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef)) for n in tree.body):
                raise AssertionError('Definition-only library required')
            exec(compile(tree, str(NOTEBOOK), 'exec'), ns)
    return ns


def events(months, reference=False, customer='0001', currency='EUR'):
    rows = []
    for i, month in enumerate(months):
        date = pd.Timestamp('2024-01-01') + pd.DateOffset(months=month-1)
        row = dict(CUSTOMER_ID=customer, TRANSACTIONCURRENCY=currency,
                   SCENARIO_ID='invented', REALIZATION=0)
        row.update(dict(REFERENCE_ID=f'r{i}', START=date, END=date) if reference else
                   dict(EVENT_ID=f'd{i}', BOUNDARY=date))
        rows.append(row)
    cols = ['CUSTOMER_ID','TRANSACTIONCURRENCY','SCENARIO_ID','REALIZATION']
    return pd.DataFrame(rows, columns=cols + (['REFERENCE_ID','START','END'] if reference else ['EVENT_ID','BOUNDARY']))


class CoreContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.ns = load_helpers()

    def test_protocol_changed_configuration_rejected(self):
        p = self.ns['evaluation_protocol'](ROOT)
        self.assertEqual(len(p['scenarios']), 27)
        self.assertEqual(p['repetitions'], 200)
        h = self.ns['canonical_digest'](p)
        self.ns['verify_protocol'](p, h)
        p['matching']['primary'] = 5
        with self.assertRaises(ValueError): self.ns['verify_protocol'](p, h)

    def test_protocol_loads_without_the_removed_plans_directory(self):
        # A stale runtime path would make a valid relocated protocol unreadable.
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);protocol=root/'docs/project/2026-12-14-phase6-protocol.json'
            protocol.parent.mkdir(parents=True)
            protocol.write_text('{"version":"invented-relocation","scenarios":[]}')
            try:
                loaded=self.ns['evaluation_protocol'](root)
            except FileNotFoundError:
                self.fail('Protocol loading still depends on the removed plans directory')
            self.assertEqual(loaded,{'version':'invented-relocation','scenarios':[]})

    def test_protected_reference_rejected(self):
        for path in ['data/data-prd/anything','src/.notebooks/a','outputs/.exports/x','../x','/tmp/x']:
            with self.assertRaises(ValueError): self.ns['safe_path'](ROOT, path)

    def test_definition_loader_rejects_statements(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'n.ipynb'
            p.write_text(json.dumps({'cells':[{'cell_type':'code','metadata':{'tags':['lib']},'source':['print(1)']}]}))
            with self.assertRaises(ValueError):self.ns['definitions'](p,'lib')

    def test_serialized_detection_thresholds_restore_exactly_without_mutation(self):
        helpers=phase3_helpers();cfg=helpers['default_detection_config']()
        cfg['relative']=D('0.50000000000000000000000000000000000000000000000001')
        spec={'configuration':cfg,'config_id':helpers['config_id'](cfg),'version':'invented'}
        serialized=json.loads(json.dumps(spec,default=str));before=copy.deepcopy(serialized)
        restored=self.ns['restore_detection_specification'](serialized,helpers)
        helpers['validate_config'](restored['configuration'])
        self.assertEqual(restored,spec)
        self.assertEqual(serialized,before)
        self.assertEqual(self.ns['canonical_digest'](restored),self.ns['canonical_digest'](serialized))
        self.assertEqual(helpers['config_id'](restored['configuration']),spec['config_id'])
        self.assertIs(type(restored['configuration']['window_months']),int)

    def test_serialized_detection_thresholds_reject_lossy_or_invalid_values(self):
        helpers=phase3_helpers()
        spec=json.loads(json.dumps({'configuration':helpers['default_detection_config']()},default=str))
        for value in [0.5,1,True,'NaN','Infinity','0','-1','not-a-number']:
            broken=copy.deepcopy(spec);broken['configuration']['relative']=value
            with self.subTest(value=value),self.assertRaises(ValueError):
                self.ns['restore_detection_specification'](broken,helpers)
        for key in ['money_absolute','relative_floor','average_relative_floor']:
            broken=copy.deepcopy(spec);currency=next(iter(broken['configuration'][key]))
            broken['configuration'][key][currency]=0.5
            with self.subTest(field=key),self.assertRaises(ValueError):
                self.ns['restore_detection_specification'](broken,helpers)

    def test_serialized_reference_configuration_matches_typed_fixture_measurements(self):
        helpers,_=self.ns['evaluation_helpers']({'root':ROOT},'fixture','invented')
        cfg=helpers['default_detection_config']();spec={'configuration':cfg,'config_id':helpers['config_id'](cfg)}
        serialized=json.loads(json.dumps(spec,default=str))
        restored=self.ns['restore_detection_specification'](serialized,helpers)
        p=invented_profiles();q=invented_quality(p)
        history=self.ns['joined_history'](p,q,p.PERIODSTART.min(),p.PERIODSTART.max()+pd.DateOffset(months=1)).assign(EVIDENCE_ROLE='fixture')
        ref=events([13],True);ref['START']=pd.Timestamp('2025-01-01');ref['END']=ref.START
        def prohibited(*args,**kwargs):raise AssertionError('Reference measurements called detector')
        helpers['detect_changes']=prohibited;helpers['consolidate']=prohibited
        expected,excluded=self.ns['reference_evidence'](history,ref,spec,helpers)
        actual,excluded_restored=self.ns['reference_evidence'](history,ref,restored,helpers)
        self.assertTrue(excluded.empty);self.assertTrue(excluded_restored.empty)
        for name in expected:pd.testing.assert_frame_equal(actual[name],expected[name])

    def test_fixture_benchmark_processes_all_configurations_after_json_restoration(self):
        # All behavioral inputs use the technical fixture seed namespace; never pilot/final.
        helpers,_=self.ns['evaluation_helpers']({'root':ROOT},'fixture','invented-fixture-integration')
        serialized=json.loads(json.dumps({'configuration':helpers['default_detection_config']()},default=str))
        spec=self.ns['restore_detection_specification'](serialized,helpers)
        protocol=self.ns['evaluation_protocol'](ROOT)
        tables=self.ns['run_benchmark']({'p3':helpers,'specification':spec},protocol,'fixture')
        self.assertTrue(tables['failures'].empty,tables['failures'].to_dict('records'))
        self.assertEqual(len(tables['summary']),27*3)
        self.assertTrue(tables['summary'].ATTEMPTED.eq(2).all())
        self.assertTrue(tables['summary'].PROCESSED.eq(2).all())
        self.assertTrue(tables['summary'].FAILED.eq(0).all())
        self.assertEqual(len(tables['profiles']),27*2*24)
        self.assertEqual(set(tables['profiles'].EVIDENCE_ROLE),{'fixture'})
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);context={'root':root,'out':root/'outputs','record':{'method_hash':'invented','assessment_binding':'invented'}}
            run=self.ns['publish_stage'](context,tables,{},'fixture',protocol)
            self.ns['verify_publication'](run)
            self.assertEqual(len(self.ns['read_phase6'](run/'tables/summary')),27*3)

    def test_matching_beats_greedy_and_respects_tolerance(self):
        m=self.ns['match_events'](events([10,13],True),events([8,11]),2)
        self.assertEqual(m.STATUS.eq('matched').sum(),2)
        self.assertEqual(set(zip(m.REFERENCE_ID,m.EVENT_ID)),{('r0','d0'),('r1','d1')})
        m=self.ns['match_events'](events([10],True),events([7]),2)
        self.assertEqual(set(m.STATUS),{'unmatched_reference','unmatched_detection'})

    def test_matching_minimum_distance_ties_and_context(self):
        match=self.ns['match_events']
        a=match(events([10],True),events([8,10]),2)
        self.assertEqual(a.loc[a.STATUS.eq('matched'),'EVENT_ID'].tolist(),['d1'])
        b=match(events([10],True),events([9,11]),2)
        pd.testing.assert_frame_equal(b,match(events([10],True),events([9,11]).iloc[::-1],2))
        for other in [events([10],currency='GBP'),events([10],customer='0002')]:
            self.assertFalse(match(events([10],True),other).STATUS.eq('matched').any())
        other=events([10]);other['REALIZATION']=1
        self.assertFalse(match(events([10],True),other).STATUS.eq('matched').any())

    def test_empty_matching_and_undefined_metrics(self):
        m=self.ns['match_events'](events([],True),events([]),2)
        s=self.ns['detection_scores'](m)
        self.assertEqual((s['TP'],s['FP'],s['FN']),(0,0,0))
        self.assertIsNone(s['PRECISION']);self.assertIsNone(s['F1'])
        s=self.ns['detection_scores'](self.ns['match_events'](events([10],True),events([]),2))
        self.assertEqual(s['RECALL'],0);self.assertEqual(s['FN'],1)

    def test_interval_matching(self):
        r=events([10],True);r['END']=pd.Timestamp('2025-03-01')
        m=self.ns['match_events'](r,events([13]),0)
        self.assertEqual(m.iloc[0].DISTANCE,0)

    def test_fixture_generator_consistency_and_reproducibility(self):
        p=self.ns['evaluation_protocol'](ROOT);s=next(x for x in p['scenarios'] if x['kind']=='zero')
        f,r=self.ns['generate_history'](s,0,'fixture',p)
        f2,r2=self.ns['generate_history'](s,0,'fixture',p)
        pd.testing.assert_frame_equal(f,f2);pd.testing.assert_frame_equal(r,r2)
        self.assertEqual(len(f),24);self.assertEqual(len(r),1)
        zero=f.loc[f.ORDERCOUNT.eq(0)]
        self.assertTrue(zero.TOTALORDERNETVALUE.eq(D(0)).all());self.assertTrue(zero.AVGORDERNETVALUE.isna().all())
        for row in f.loc[f.ORDERCOUNT.gt(0)].itertuples():
            self.assertEqual(row.AVGORDERNETVALUE,self.ns['divide_exact'](row.TOTALORDERNETVALUE,int(row.ORDERCOUNT)))
        g,_=self.ns['generate_history'](s,1,'fixture',p)
        self.assertFalse(f.equals(g))
        with self.assertRaises(ValueError):self.ns['generate_history'](s,0,'final',p)

    def test_generator_controls_missingness_and_reference_independence(self):
        p=self.ns['evaluation_protocol'](ROOT)
        for s in p['scenarios']:
            f,r=self.ns['generate_history'](s,0,'fixture',p)
            self.assertEqual(len(f),24)
            if s['kind'] in {'stationary','outlier','seasonal'}:self.assertTrue(r.empty)
            if s['kind']=='coverage':self.assertTrue(f.loc[f.COVERAGE.eq('unknown'),'ORDERCOUNT'].isna().all())
            if s['kind']=='missing_money':
                self.assertTrue(f.COUNT_ASSESSABLE.all());self.assertFalse(f.MONEY_ASSESSABLE.all())

    def test_missing_amount_scenario_does_not_invent_missing_orders_in_zero_months(self):
        p=self.ns['evaluation_protocol'](ROOT);s=next(copy.deepcopy(x) for x in p['scenarios'] if x['kind']=='missing_money')
        s.update(id='INVENTED-ZERO-FIXTURE',activity=0)
        f,_=self.ns['generate_history'](s,0,'fixture',p)
        self.assertTrue(f.ORDERCOUNT.eq(0).all());self.assertTrue(f.TOTALORDERNETVALUE.eq(D(0)).all())

    def test_selection_keeps_currencies_and_reports_unavailable(self):
        p= pd.concat([invented_profiles(customer=f'{i:04}') for i in range(1,16)],ignore_index=True)
        p=pd.concat([p,invented_profiles(customer='0001',currency='GBP')],ignore_index=True)
        q=invented_quality(p)
        manifest=pd.DataFrame({'CUSTOMER_ID':[f'{i:04}' for i in range(1,17)],'ROLE':['evaluation']*16})
        selected,inventory=self.ns['select_histories'](p,q,manifest,61004)
        self.assertEqual(selected.CUSTOMER_ID.nunique(),12)
        self.assertEqual(inventory.loc[inventory.CUSTOMER_ID.eq('0016'),'STATUS'].iloc[0],'no_in_window_history')
        self.assertEqual(set(selected.CUSTOMER_ID),set(self.ns['select_histories'](p,q,manifest,61004)[0].CUSTOMER_ID))

    def test_review_receipts_bind_bytes_and_release(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/'forms.json').write_text('{"judgment":"invented"}')
            receipt=self.ns['seal_review'](p,'binding','invented-reviewer')
            self.ns['verify_receipt'](p,'binding')
            self.ns['require_release']('disclose',receipt,receipt['receipt_hash'])
            with self.assertRaises(ValueError):self.ns['require_release']('disclose',receipt,'')
            (p/'forms.json').write_text('{}')
            with self.assertRaises(ValueError):self.ns['verify_receipt'](p,'binding')

    def test_classification_partial_references_and_abstention(self):
        refs=pd.DataFrame([dict(EVENT_ID='e',TYPE_ID=t,OUTCOME='criteria_met' if t=='ACT_UP' else 'indeterminate') for t in ['ACT_UP','ACT_DOWN','ACT_ZERO','VAL_UP','VAL_DOWN']])
        outcomes=refs.copy();outcomes['OUTCOME']='indeterminate'
        assignments=pd.DataFrame([dict(EVENT_ID='e',LOGICAL_LABELS='',ASSIGNMENT_STATUS='unassigned',CONFLICT=False)])
        result=self.ns['classification_scores'](refs,outcomes,assignments)
        self.assertEqual(result['summary'].iloc[0].EXACT_DENOMINATOR,0)
        row=result['types'].set_index('TYPE_ID').loc['ACT_UP']
        self.assertEqual(row.FN,1);self.assertEqual(row.RECALL,0);self.assertEqual(row.ABSTENTIONS,1)

    def test_exact_negative_set_handles_missing_label_scalars(self):
        labels=['ACT_UP','ACT_DOWN','VAL_UP','VAL_DOWN','ACT_ZERO']
        refs=pd.DataFrame([dict(EVENT_ID='invented-negative',TYPE_ID=t,OUTCOME='criteria_not_met') for t in labels])
        for value in [None,float('nan'),pd.NA,'']:
            with self.subTest(value=repr(value)):
                assignments=pd.DataFrame([dict(EVENT_ID='invented-negative',LOGICAL_LABELS=value,CONFLICT=False)])
                result=self.ns['classification_scores'](refs,refs.copy(),assignments)
                self.assertEqual(result['summary'].iloc[0].EXACT_CORRECT,1)
                self.assertEqual(result['cases'].iloc[0].PREDICTED_LABELS,'')
                withheld=refs.copy();withheld.loc[0,'OUTCOME']='indeterminate'
                self.assertFalse(self.ns['classification_scores'](refs,withheld,assignments)['cases'].iloc[0].EXACT)
                positive=refs.copy();positive.loc[0,'OUTCOME']='criteria_met'
                self.assertFalse(self.ns['classification_scores'](positive,refs,assignments)['cases'].iloc[0].EXACT)

    def test_scoring_repair_reuses_only_exact_compatible_evidence(self):
        # All files copied here are software/provenance, never behavioral inputs.
        self.assertIn('evidence_implementation_hash',self.ns)
        repair=ROOT/'docs/project/phase6-source-compatibility.json'
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);notebook=root/'src/notebooks/006_E_phase_notebook.ipynb'
            notebook.parent.mkdir(parents=True);notebook.write_text(NOTEBOOK.read_text())
            record=root/repair.relative_to(ROOT);record.parent.mkdir(parents=True)
            record.write_text(repair.read_text())
            editorial=root/'docs/project/2026-12-23-publication-editorial-map.json'
            editorial.write_text((ROOT/editorial.relative_to(root)).read_text())
            legacy='829fb85f6823589e2ad46ab99ce54a2b5034b074aa0e53cc6233f198842cbbb1'
            self.assertEqual(self.ns['evidence_implementation_hash'](root),legacy)
            self.assertNotEqual(self.ns['implementation_hash'](root),legacy)
            clean=notebook.read_text()
            # Mode and saved display changes still respect the established
            # implementation scope; the final review has its own binding.
            data=json.loads(clean)
            for cell in data['cells']:
                if cell['cell_type']=='code' and "MODE = 'final'" in ''.join(cell['source']):
                    cell['source']=[''.join(cell['source']).replace("MODE = 'final'", "MODE = 'readiness'")]
                    cell['outputs']=[];cell['execution_count']=None
                    break
            else:self.fail('Saved mode missing from fixture')
            notebook.write_text(json.dumps(data))
            self.assertEqual(self.ns['evidence_implementation_hash'](root),legacy)
            notebook.write_text(clean)
            for name in ['run_benchmark','evaluation_helpers','reference_classification','generate_history','classification_scores','stage_state','execute_stage','publish_stage','publish_result','report_text','publication_complete','evaluation_protocol','evidence_implementation_hash']:
                data=json.loads(clean)
                for cell in data['cells']:
                    if cell['cell_type']!='code':continue
                    text=''.join(cell['source']);tree=ast.parse(text)
                    nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name==name]
                    if nodes:
                        lines=text.splitlines(keepends=True)
                        lines.insert(nodes[0].body[0].lineno-1,"    raise RuntimeError('invented unapproved change')\n")
                        cell['source']=lines
                        break
                else:self.fail('Fixture source function missing')
                notebook.write_text(json.dumps(data))
                with self.assertRaises(ValueError):self.ns['evidence_implementation_hash'](root)
            notebook.write_text(clean)
            for index in [0,1,12,14,16]:
                data=json.loads(clean);data['cells'][index]['source']=['Invented altered research policy']
                notebook.write_text(json.dumps(data))
                with self.assertRaises(ValueError):self.ns['evidence_implementation_hash'](root)
            notebook.write_text(clean);record.write_text('{}')
            with self.assertRaises(ValueError):self.ns['evidence_implementation_hash'](root)

    def test_description_missing_outputs_and_claim_categories(self):
        descriptions=pd.DataFrame([dict(DESCRIPTION_ID='d',EVENT_ID='e',TEXT='invented')])
        claims=pd.DataFrame([dict(DESCRIPTION_ID='d',CLAIM_ID=str(i),STATUS=s) for i,s in enumerate(['correct','false','unsupported','misleading','unassessable'])])
        items=pd.DataFrame([dict(DESCRIPTION_ID='d',ITEM_ID='i',REQUIRED=True,LAYER='text',STATUS='partial'),dict(DESCRIPTION_ID='missing',ITEM_ID='j',REQUIRED=True,LAYER='text',STATUS='missing')])
        got=self.ns['description_scores'](descriptions,claims,items)['descriptions'].query("LAYER == 'text'").set_index('DESCRIPTION_ID')
        self.assertEqual(got.loc['d','FACTUAL_CORRECTNESS'],.25)
        self.assertEqual(got.loc['d','UNASSESSABLE_CLAIMS'],1)
        self.assertEqual(got.loc['missing','COMPLETENESS'],0)
        self.assertTrue(got.loc['missing','OUTPUT_FAILURE'])

    def test_description_empty_case_has_publishable_schema(self):
        got=self.ns['description_scores'](pd.DataFrame(columns=['DESCRIPTION_ID','TEXT']),pd.DataFrame(columns=['DESCRIPTION_ID','CLAIM_ID','STATUS']),pd.DataFrame(columns=['DESCRIPTION_ID','ITEM_ID','REQUIRED','LAYER','STATUS']))
        self.assertIn('LAYER',got['summary'].columns)
        self.assertTrue(got['descriptions'].empty)

    def test_benchmark_fixture_all_failures_remains_publishable(self):
        p=self.ns['evaluation_protocol'](ROOT);p=copy.deepcopy(p);p['scenarios']=[dict(p['scenarios'][0],id='INVENTED-SOFTWARE-ONLY')]
        def fail(*args):raise ValueError('Invented processing failure')
        got=self.ns['run_benchmark']({'p3':{'detect_changes':fail},'specification':{'configuration':{}}},p,'fixture')
        self.assertIn('PROCESSING_OK',got['scores'].columns)
        self.assertTrue(got['scores'].empty);self.assertEqual(len(got['failures']),2)

    def test_numeric_claim_rounding_is_exact_half_up(self):
        f=self.ns['numeric_claim_matches']
        self.assertTrue(f('1.01',D('1.005'),'money'))
        self.assertFalse(f('1.00',D('1.005'),'money'))
        self.assertFalse(f('1.01',D('1.005'),'count'))
        self.assertTrue(f(None,None,'average'))

    def test_completion_cannot_be_set_by_flag(self):
        c=self.ns['completion_status']({}, {}, True)
        self.assertFalse(c.REVIEWED_AND_SUPPORTED.all())

    def test_reference_evidence_preserves_independent_window_and_no_detection_call(self):
        h=phase3_helpers();p=invented_profiles();q=invented_quality(p)
        history=self.ns['joined_history'](p,q,p.PERIODSTART.min(),p.PERIODSTART.max()+pd.DateOffset(months=1))
        history['ROLE']='development'  # Invented fixture only; not a held-out evidence role.
        cfg=h['default_detection_config']();spec={'configuration':cfg,'config_id':h['config_id'](cfg)}
        ref=events([13],True);ref['START']=pd.Timestamp('2025-01-01');ref['END']=ref.START
        def prohibited(*args,**kwargs):raise AssertionError('Reference adapter called detector')
        h['detect_changes']=prohibited;h['consolidate']=prohibited
        evidence,excluded=self.ns['reference_evidence'](history,ref,spec,h)
        self.assertTrue(excluded.empty);self.assertEqual(evidence['events'].iloc[0].EVENT_ID,'r0')
        self.assertEqual(evidence['events'].iloc[0].BOUNDARY,pd.Timestamp('2025-01-01'))

    def test_typed_export_preserves_leading_zero_decimal_null_and_empty(self):
        with tempfile.TemporaryDirectory() as d:
            f=pd.DataFrame({'CUSTOMER_ID':['0001','0002'],'TOTAL':[D('1.234567890123456789'),None],'ORDERCOUNT':pd.array([1,None],dtype='Int64'),'LABELS':['',None]})
            stem=Path(d)/'table';self.ns['write_table'](f,stem);g=self.ns['read_phase6'](stem)
            self.assertEqual(g.CUSTOMER_ID.iloc[0],'0001');self.assertEqual(g.TOTAL.iloc[0],D('1.234567890123456789'))
            self.assertTrue(pd.isna(g.TOTAL.iloc[1]));self.assertTrue(pd.isna(g.ORDERCOUNT.iloc[1]))
            self.assertEqual(g.LABELS.iloc[0],'');self.assertTrue(pd.isna(g.LABELS.iloc[1]))
            self.ns['write_table'](f.iloc[:0],Path(d)/'empty')
            self.assertEqual(self.ns['read_phase6'](Path(d)/'empty').columns.tolist(),f.columns.tolist())

    def test_description_review_rejects_unreviewed_or_foreign_claims(self):
        with self.assertRaises(ValueError):
            self.ns['validate_description_review']({},pd.DataFrame([{'DESCRIPTION_ID':'d','EVENT_ID':'e','TEXT':'invented'}]),[],{})

    def test_reference_review_cannot_seal_pending_or_inconsistent_labels(self):
        with self.assertRaises(ValueError):self.ns['validate_reference_reviews']({},pd.DataFrame({'CUSTOMER_ID':['0001']}))

    def test_reference_gate_rejects_stale_binding_even_with_release_flag(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/'forms.json').write_text('{"judgment":"invented"}')
            self.ns['seal_review'](p,'original','reviewer')
            with self.assertRaises(ValueError):self.ns['verify_receipt'](p,'changed')

    def test_seal_cannot_rewrite_initial_reference(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/'forms.json').write_text('{"judgment":"initial"}')
            first=self.ns['seal_review'](p,'b','reviewer')
            self.assertEqual(self.ns['seal_review'](p,'b','reviewer'),first)
            (p/'forms.json').write_text('{"judgment":"revised after results"}')
            with self.assertRaises(ValueError):self.ns['seal_review'](p,'b','reviewer')

    def test_access_adapter_changes_only_role_guard(self):
        ctx={'root':ROOT}
        h,receipt=self.ns['evaluation_helpers'](ctx,'fixture','invented-fixture-authorization')
        p=invented_profiles();q=invented_quality(p)
        history=self.ns['joined_history'](p,q,p.PERIODSTART.min(),p.PERIODSTART.max()+pd.DateOffset(months=1))
        history['EVIDENCE_ROLE']='fixture'
        cfg=h['default_detection_config']()
        actual=h['detect_changes'](history,cfg)
        original=phase3_helpers()['detect_changes'](history.assign(ROLE='development'),cfg)
        for key in actual:pd.testing.assert_frame_equal(actual[key],original[key])
        self.assertIn('scientific_body_hash',receipt)
        with self.assertRaises(ValueError):h['compare_history'](history.assign(EVIDENCE_ROLE='evaluation'),cfg)
        with self.assertRaises(ValueError):self.ns['evaluation_helpers'](ctx,'evaluation','')

    def test_independent_classifier_and_full_pipeline_on_invented_history(self):
        h,_=self.ns['evaluation_helpers']({'root':ROOT},'fixture','invented')
        p4=phase4_helpers();p5=phase5_helpers();cfg=h['default_detection_config']();spec={'configuration':cfg,'config_id':h['config_id'](cfg)}
        ctx={'p3':h,'p4':p4,'p5':p5,'specification':spec,'book':p4['make_codebook'](spec),
             'method':{'version':'invented','codebook_version':'invented','codebook_hash':'invented','description_policy':p5['description_policy']()}}
        p=invented_profiles();history=self.ns['joined_history'](p,invented_quality(p),p.PERIODSTART.min(),p.PERIODSTART.max()+pd.DateOffset(months=1)).assign(EVIDENCE_ROLE='fixture')
        result=self.ns['evaluate_histories'](history,ctx)
        self.assertGreater(len(result['events']),0);self.assertEqual(len(result['events']),len(result['descriptions']))
        self.assertTrue(result['description_records'].EVIDENCE_PARTITION.eq('evaluation').all())
        ref=events([13],True);ref['START']=pd.Timestamp('2025-01-01');ref['END']=ref.START
        evidence,_=self.ns['reference_evidence'](history,ref,spec,h)
        assigned=p5['classify_events'](evidence,ctx['book'],spec,p4)
        self.assertEqual(assigned['assignments'].iloc[0].LOGICAL_LABELS,'ACT_UP')

    def test_b_exclusion_keeps_all_b_and_unresolved_histories(self):
        h=self.ns['phase2_definitions'](ROOT)
        orders=pd.DataFrame([dict(SALESORDER='01',SOLDTOPARTY='0001',SALESORDERDATE=pd.Timestamp('2024-01-10'),TRANSACTIONCURRENCY='EUR',TOTALNETAMOUNT=D('100'),INDUSTRY=None,INDUSTRY_TEXT=None),
                             dict(SALESORDER='02',SOLDTOPARTY='0002',SALESORDERDATE=pd.Timestamp('2024-01-10'),TRANSACTIONCURRENCY='EUR',TOTALNETAMOUNT=D('50'),INDUSTRY=None,INDUSTRY_TEXT=None)])
        eligibility=pd.DataFrame([dict(SALESORDER='01',ELIGIBILITY='eligible',IS_B=True),dict(SALESORDER='02',ELIGIBILITY='unresolved',IS_B=True)])
        coverage={'2024-01-01':'covered'}
        universe=h['build_phase2_profiles'](orders,eligibility,'2024-01-01','2024-02-01',coverage)[0]
        got=self.ns['exclude_b'](orders,eligibility,'2024-01-01','2024-02-01',coverage,universe,h)
        p=got['profiles'].set_index('CUSTOMER_ID');q=got['quality'].set_index('CUSTOMER_ID')
        self.assertEqual(p.loc['0001','ORDERCOUNT'],0);self.assertEqual(p.loc['0001','TOTALORDERNETVALUE'],D(0));self.assertTrue(pd.isna(p.loc['0001','AVGORDERNETVALUE']))
        self.assertTrue(pd.isna(p.loc['0002','ORDERCOUNT']));self.assertFalse(q.loc['0002','COUNT_ASSESSABLE'])
        self.assertEqual(got['summary'].iloc[0].EXCLUDED_B_ORDERS,1)

    def test_publish_keeps_immutable_prior_results_and_roundtrips(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);ctx={'root':root,'out':root/'outputs','record':{'method_hash':'invented','assessment_binding':'invented'}}
            p=self.ns['evaluation_protocol'](ROOT);f=pd.DataFrame({'ID':['0001'],'VALUE':[D('1.005')]})
            first=self.ns['publish_stage'](ctx,{'invented':f},{},'fixture',p)
            second=self.ns['publish_stage'](ctx,{'invented':f.assign(VALUE=D('2.005'))},{},'fixture',p)
            self.assertNotEqual(first,second)
            self.assertEqual(self.ns['read_phase6'](first/'tables/invented').VALUE.iloc[0],D('1.005'))
            self.assertEqual(self.ns['read_phase6'](root/'outputs/phase6/current/tables/invented').VALUE.iloc[0],D('2.005'))

    def test_final_publication_completion_requires_exact_reviewed_checklist(self):
        criteria=['core_assessments','counts_denominators_references','taxonomy_distinct_from_conformity',
                  'description_distinct_from_usefulness','workflow_and_sensitivities','revisions_distinguishable','research_questions_answered']
        completion=pd.DataFrame(dict(CRITERION=criteria,SUPPORTED=True,REVIEWED_AND_SUPPORTED=True,RESTRICTION='Invented limited evidence'))
        payload={'final_assessment_binding':{'binding':'a'*64,'confirmed':True}}
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);ctx={'root':root,'out':root/'outputs','record':{'method_hash':'invented','assessment_binding':'invented'}}
            protocol=self.ns['evaluation_protocol'](ROOT)
            cases=[('final',completion,payload,True),
                   ('review',completion,payload,False),
                   ('final',completion,{'final_assessment_binding':{'binding':'a'*64,'confirmed':False}},False),
                   ('final',completion.iloc[:0],payload,False),
                   ('final',completion.iloc[:6],payload,False),
                   ('final',pd.concat([completion.iloc[:6],completion.iloc[:1]],ignore_index=True),payload,False),
                   ('final',completion.assign(REVIEWED_AND_SUPPORTED='True'),payload,False),
                   ('final',completion.assign(SUPPORTED=False),payload,False),
                   ('final',completion.assign(SUPPORTED=[True]*6+[False]),payload,False),
                   ('final',completion.assign(REVIEWED_AND_SUPPORTED=[True]*6+[False]),payload,False),
                   ('final',completion.assign(SUPPORTED=[True]*6+[pd.NA]),payload,False)]
            for stage,frame,inputs,want in cases:
                with self.subTest(stage=stage,rows=len(frame),want=want):
                    run=self.ns['publish_stage'](ctx,{'completion':frame},inputs,stage,protocol)
                    record=self.ns['verify_publication'](run)
                    self.assertIs(record['phase_complete'],want)
                    if stage=='final':
                        handoff=json.loads((run/'phase6_handoff.json').read_text())
                        self.assertIs(handoff['phase_complete'],want)
                        self.assertEqual(handoff['run_id'],record['run_id'])
                        self.assertEqual(handoff['final_assessment_binding'],inputs['final_assessment_binding'])
                    else:self.assertFalse((run/'phase6_handoff.json').exists())

    def test_final_report_communicates_reviewed_answers_and_limitations(self):
        answers={'MAIN':dict(question='Invented main question?',answer='An independently specified fixture conclusion.',
                 evidence='invented table',limitations='No positive independent reference cases.',unsupported_claims='No general reliability claim.')}
        payload=dict(final_assessments={'core_assessments':dict(status='infeasible_with_consequences',notes='The negative reference cannot establish positive accuracy.',evidence='invented source')},
                     research_question_assessment=answers,final_assessment_binding={'binding':'b'*64,'confirmed':False})
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);ctx={'root':root,'out':root/'outputs','record':{'method_hash':'invented','assessment_binding':'invented'}}
            result=self.ns['publish_result'](ctx,self.ns['evaluation_protocol'](ROOT),'final',{'example':pd.DataFrame({'ID':['0001']})},payload)
            report=(Path(result['run'])/'phase6_report.md').read_text()
            self.assertIn(answers['MAIN']['answer'],report)
            self.assertIn(answers['MAIN']['limitations'],report)
            self.assertIn(answers['MAIN']['unsupported_claims'],report)
            self.assertIn(payload['final_assessments']['core_assessments']['notes'],report)
            self.assertIn('phase6_handoff.json',report)
            self.assertNotIn('The researcher reviewed',report)
            self.assertIn('release is pending',report)
            earlier=self.ns['report_text']('blind',{},'Invented blinded stage')
            self.assertNotIn(answers['MAIN']['answer'],earlier)

    def test_nested_scenario_cells_export_as_json_without_losing_missing_values(self):
        # Invented scenario metadata reproduces the readiness export shape.
        frame=pd.DataFrame({'ID':['0001','0002','0003','0004'],
                            'MONTHS':[[10,14],[],[11],None],
                            'DETAIL':[{'label':'erfunden','bounds':[1,3]},None,{},'']})
        with tempfile.TemporaryDirectory() as d:
            stem=Path(d)/'invented_scenarios'
            self.ns['write_table'](frame,stem)
            result=self.ns['read_phase6'](stem)
            self.assertEqual(result.ID.tolist(),frame.ID.tolist())
            self.assertEqual([json.loads(v) for v in result.MONTHS.iloc[:3]],[[10,14],[],[11]])
            self.assertTrue(pd.isna(result.MONTHS.iloc[3]))
            self.assertEqual(json.loads(result.DETAIL.iloc[0]),frame.DETAIL.iloc[0])
            self.assertTrue(pd.isna(result.DETAIL.iloc[1]))
            self.assertEqual(json.loads(result.DETAIL.iloc[2]),{})
            self.assertEqual(result.DETAIL.iloc[3],'')

    def test_handoff_nested_codebook_identity(self):
        record={'run_id':'r','method_hash':'m','assessment_binding':'a','codebook_hash':'b','codebook_version':'v'}
        handoff={'run_id':'r','method_hash':'m','assessment_binding':'a','method':{'codebook_hash':'b','codebook_version':'v'}}
        self.ns['check_handoff_identity'](record,handoff,record)
        handoff['method']['codebook_hash']='wrong'
        with self.assertRaises(ValueError):self.ns['check_handoff_identity'](record,handoff,record)

    def test_all_failed_benchmark_cannot_complete_core_assessment(self):
        p=self.ns['evaluation_protocol'](ROOT)
        summary=pd.DataFrame([dict(SCENARIO_ID=s['id'],TOLERANCE=t,ATTEMPTED=200,PROCESSED=0,FAILED=200) for s in p['scenarios'] for t in [1,2,3]])
        self.assertFalse(self.ns['benchmark_supported'](summary,p))
        summary['PROCESSED']=200;summary['FAILED']=0
        self.assertTrue(self.ns['benchmark_supported'](summary,p))
        self.assertFalse(self.ns['benchmark_supported'](summary.iloc[:-1],p))

    def test_workflow_requires_coverage_and_real_ids(self):
        f=self.ns['validate_workflow_reviews']
        with self.assertRaises(ValueError):f([{'NOTES':'anything'}],['r'],['e'])
        good=[dict(UNIT_ID='reference:r',STATUS='reviewed',ERROR_ORIGIN='none',NOTES='invented review'),dict(UNIT_ID='automatic:e',STATUS='reviewed',ERROR_ORIGIN='none',NOTES='invented review')]
        f(good,['r'],['e'])
        with self.assertRaises(ValueError):f(good[:1],['r'],['e'])

    def test_taxonomy_all_dimensions_require_actual_judgment(self):
        f=self.ns['validate_taxonomy_rows']
        with self.assertRaises(ValueError):f([dict(EVENT_ID='r',REPRESENTATION='full',LIMIT_REASON='none',NOTES='invented')],['r'])

    def test_numeric_claim_review_cannot_accept_wrong_rounding(self):
        tables={'measurement':pd.DataFrame([{'ID':'x','VALUE':D('1.005')}])}
        row=dict(STATUS='correct',NUMERIC_KIND='money',DISPLAY_VALUE='1.00',SOURCE_REF=json.dumps({'table':'measurement','key':{'ID':'x'},'field':'VALUE'}))
        with self.assertRaises(ValueError):self.ns['validate_numeric_review'](row,tables)
        row['DISPLAY_VALUE']='1.01';self.ns['validate_numeric_review'](row,tables)
        tables['measurement']['RELATIVE_CHANGE']=D('3')
        row.update(NUMERIC_KIND='percent',DISPLAY_VALUE='300.0',SOURCE_REF=json.dumps({'table':'measurement','key':{'ID':'x'},'field':'RELATIVE_CHANGE'}))
        self.ns['validate_numeric_review'](row,tables)

    def test_adjudication_preserves_initial_bytes(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/'forms.json').write_text('{"judgment":"initial"}')
            receipt=self.ns['seal_review'](p,'b','reviewer');original=(p/'forms.json').read_bytes()
            saved=self.ns['append_adjudication'](p,receipt['receipt_hash'],[dict(ORIGINAL_ID='claim-x',RATIONALE='invented correction',REVISED_JUDGMENT='false')],'reviewer')
            self.assertTrue(saved.exists());self.assertEqual((p/'forms.json').read_bytes(),original)

    def test_tampered_publication_manifest_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);ctx={'root':root,'out':root/'outputs','record':{'method_hash':'invented','assessment_binding':'invented'}}
            run=self.ns['publish_stage'](ctx,{'t':pd.DataFrame({'ID':['0001']})},{},'fixture',self.ns['evaluation_protocol'](ROOT))
            self.ns['verify_publication'](run)
            (run/'tables/t.csv').write_text('tampered')
            with self.assertRaises(ValueError):self.ns['verify_publication'](run)

    def test_publication_rolls_back_current_on_replacement_failure(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);ctx={'root':root,'out':root/'outputs','record':{'method_hash':'invented','assessment_binding':'invented'}}
            protocol=self.ns['evaluation_protocol'](ROOT);table=pd.DataFrame({'ID':['0001'],'VALUE':[D(1)]})
            self.ns['publish_stage'](ctx,{'t':table},{},'fixture',protocol)
            rename=Path.rename
            def failing_rename(path,target):
                if path.name.startswith('.current-'):raise OSError('Invented replacement failure')
                return rename(path,target)
            with patch.object(Path,'rename',failing_rename):
                with self.assertRaises(OSError):self.ns['publish_stage'](ctx,{'t':table.assign(VALUE=D(2))},{},'fixture',protocol)
            self.assertEqual(self.ns['read_phase6'](root/'outputs/phase6/current/tables/t').VALUE.iloc[0],D(1))

    def test_authoritative_research_questions_are_not_placeholder_answers(self):
        questions=self.ns['research_questions'](ROOT)
        self.assertEqual(set(questions.QUESTION_ID),{'MAIN','SQ1','SQ2','SQ3','SQ4'})
        self.assertTrue(questions.QUESTION.str.endswith('?').all())
        self.assertEqual(self.ns['assessment_template'](ROOT)['research_questions']['SQ1']['answer'],'')

    def test_diagnostic_cap_is_cumulative_across_runs(self):
        with tempfile.TemporaryDirectory() as d:
            self.ns['register_diagnostic'](Path(d),['a','b','c','d'],{'a','b','c','d','e'})
            with self.assertRaises(ValueError):self.ns['register_diagnostic'](Path(d),['e'],{'a','b','c','d','e'})

    def test_staged_review_on_invented_customer_never_reveals_text_early(self):
        """Full review-gate fixture, no real data, reserved seeds or notebook cells."""
        ns=self.ns;p=invented_profiles();q=invented_quality(p)
        helpers,adapter=ns['evaluation_helpers']({'root':ROOT},'evaluation','invented-fixture-only')
        p4=phase4_helpers();p5=phase5_helpers();cfg=helpers['default_detection_config']();spec={'configuration':cfg,'config_id':helpers['config_id'](cfg)}
        protocol=ns['evaluation_protocol'](ROOT)
        manifest=pd.DataFrame({'CUSTOMER_ID':['0001'],'ROLE':['evaluation']})
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);ctx=dict(root=root,data=root/'data',out=root/'outputs',p3=helpers,p4=p4,p5=p5,
                specification=spec,book=p4['make_codebook'](spec),manifest=manifest,start=pd.Timestamp('2024-01-01'),end=pd.Timestamp('2026-01-01'),
                method=dict(version='invented',codebook_version='invented',codebook_hash='invented',description_policy=p5['description_policy']()),
                record=dict(method_hash='invented',assessment_binding='invented'),checks=pd.DataFrame([{'CHECK':'invented','PASSED':True}]))
            options=dict(reviewer='invented-fixture-reviewer',history_approval='',reference_approval='',items_approval='')
            with patch.dict(ns,load_reserved=lambda c:(p,q),evaluation_helpers=lambda *args:(helpers,adapter)):
                result=ns['execute_stage'](ctx,protocol,'blind',options)
                self.assertFalse(any('descriptions' in x.name for x in Path(result['run']).rglob('*')))
                state=ns['stage_state'](ctx,protocol,p,q);directory=state['base']/'history'
                history=json.loads((directory/'forms.json').read_text());history['histories'][0].update(STATUS='reviewed',NOTES='Invented independently known count shift')
                history['events']=[dict(REFERENCE_ID='ref-invented',CUSTOMER_ID='0001',TRANSACTIONCURRENCY='EUR',START='2025-01-01',END='2025-01-01',BOUNDARY='2025-01-01',NOTES='Fixture reference from construction')]
                (directory/'forms.json').write_text(json.dumps(history))
                ns['execute_stage'](ctx,protocol,'seal_history',options)
                receipt=json.loads((directory/'receipt.json').read_text());options['history_approval']=receipt['receipt_hash']
                result=ns['execute_stage'](ctx,protocol,'reference',options)
                measurements=ns['read_phase6'](Path(result['run'])/'tables/reference_measurements')
                self.assertFalse(any('_MET' in c or 'STATUS' in c or 'DIRECTION' in c for c in measurements))
                refdir=next((state['base']/'reference').iterdir());forms=json.loads((refdir/'forms.json').read_text())
                for row in forms['labels']:row.update(OUTCOME='criteria_met' if row['TYPE_ID']=='ACT_UP' else 'criteria_not_met',NOTES='Independent invented expectation')
                for row in forms['taxonomy']:row.update(REPRESENTATION='full',CLARITY='adequate',DISTINGUISHABILITY='adequate',COMBINATIONS='not_applicable',HIERARCHY='not_applicable',SCOPE='adequate',LIMIT_REASON='none',NOTES='Invented review')
                source=json.dumps({'table':'profiles','key':{'CUSTOMER_ID':'0001'}})
                for row in forms['required_items']:row.update(EXPECTED='Invented required information',SOURCE_REF=source)
                # Use the actual C2 public table alias: this must still resolve after sealing.
                one=measurements.iloc[0]
                forms['required_items'][0]['SOURCE_REF']=json.dumps({'table':'reference_measurements','key':{'DETECTION_ID':one.DETECTION_ID},'field':'REFERENCE_MEAN'})
                (refdir/'forms.json').write_text(json.dumps(forms));ns['execute_stage'](ctx,protocol,'seal_reference',options)
                with self.assertRaises(ValueError):ns['execute_stage'](ctx,protocol,'disclose',options)
                options['reference_approval']=json.loads((refdir/'receipt.json').read_text())['receipt_hash']
                result=ns['execute_stage'](ctx,protocol,'disclose',options)
                self.assertFalse((Path(result['run'])/'tables/primary_descriptions.parquet').exists())
                itemdir=next((state['base']/'operational_items').iterdir());itemform=json.loads((itemdir/'forms.json').read_text())
                for row in itemform['required_items']:
                    if row['EVENT_ID']!='ref-invented':row.update(EXPECTED='Additional pre-text fixture item',SOURCE_REF=source)
                (itemdir/'forms.json').write_text(json.dumps(itemform));ns['execute_stage'](ctx,protocol,'seal_items',options)
                with self.assertRaises(ValueError):ns['execute_stage'](ctx,protocol,'review',options)
                options['items_approval']=json.loads((itemdir/'receipt.json').read_text())['receipt_hash']
                result=ns['execute_stage'](ctx,protocol,'review',options)
                self.assertTrue((Path(result['run'])/'tables/all_descriptions.parquet').exists())
                # Continue through final aggregation with invented canonical orders.
                # The Phase 2 rebuild returns nullable Int64, unlike the original fixture.
                descriptions=ns['read_phase6'](Path(result['run'])/'tables/all_descriptions')
                descdir=next((state['base']/'description').iterdir())
                review=json.loads((descdir/'forms.json').read_text())
                for row in review['description_inventory']:
                    row.update(STATUS='reviewed',CLAIMS_COMPLETE=True,NOTES='Invented gate fixture review')
                for row in descriptions.itertuples():
                    review['claims'].append(dict(CLAIM_ID='invented-'+row.DESCRIPTION_ID,DESCRIPTION_ID=row.DESCRIPTION_ID,
                        START_CHAR=0,END_CHAR=len(row.TEXT),CLAIM=row.TEXT,STATUS='correct',SOURCE_REF=source,
                        NOTES='Invented stage-gate fixture, not an empirical claim review',ERROR_CATEGORY='none'))
                for row in review['item_reviews']:row.update(STATUS='correct',NOTES='Invented fixture assessment')
                for row in review['workflow_reviews']:row.update(STATUS='reviewed',ERROR_ORIGIN='none',NOTES='Invented fixture workflow')
                (descdir/'forms.json').write_text(json.dumps(review))
                ns['execute_stage'](ctx,protocol,'seal_description',options)
                options['description_approval']=json.loads((descdir/'receipt.json').read_text())['receipt_hash']
                orders=pd.DataFrame([dict(SALESORDER=f'invented-{i}-{j}',SOLDTOPARTY=row.CUSTOMER_ID,
                    SALESORDERDATE=row.PERIODSTART+pd.Timedelta(days=5),TRANSACTIONCURRENCY=row.TRANSACTIONCURRENCY,
                    TOTALNETAMOUNT=D('10.25'),INDUSTRY=None,INDUSTRY_TEXT=None)
                    for i,row in enumerate(p.itertuples()) for j in range(int(row.ORDERCOUNT))])
                eligibility=pd.DataFrame(dict(SALESORDER=orders.SALESORDER,ELIGIBILITY='eligible',IS_B=False))
                ctx['coverage']={str(v.date()):'covered' for v in p.PERIODSTART}
                phase2=ns['phase2_definitions'](ROOT)
                fixture_questions=pd.DataFrame([dict(QUESTION_ID=k,QUESTION='Invented question?') for k in ['MAIN','SQ1','SQ2','SQ3','SQ4']])
                with patch.dict(helpers,read_typed=lambda stem:orders.copy() if stem.name=='001_order_header_data' else eligibility.copy()), \
                     patch.dict(ns,phase2_definitions=lambda root:phase2,research_questions=lambda root:fixture_questions):
                    final=ns['execute_stage'](ctx,protocol,'final',options)
                rebuilt=ns['read_phase6'](Path(final['run'])/'tables/b_profiles')
                self.assertEqual(rebuilt.ORDERCOUNT.tolist(),[2]*12+[8]*12)
                self.assertEqual(rebuilt.TOTALORDERNETVALUE.tolist(),[D('20.50')]*12+[D('82.00')]*12)
                self.assertTrue((Path(final['run'])/'final_assessment_binding').is_file())
                self.assertFalse(json.loads((Path(final['run'])/'final_assessment_binding').read_text())['confirmed'])


if __name__=='__main__':unittest.main()
