"""Phase 4 definition-only checks, using entirely invented histories and trees.

Never execute analytical cells, generators, or repository customer datasets.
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

from test_phase3_contracts import load_helpers as phase3_helpers, invented_profiles, invented_quality, invented_manifest

NOTEBOOK = Path(__file__).resolve().parents[2] / 'src/notebooks/004_C_phase_notebook.ipynb'


def load_helpers():
    text = NOTEBOOK.read_text(encoding='utf-8')
    notebook = json.loads(text) if text.strip() else {'cells': []}
    ns = {}
    for cell in notebook['cells']:
        if 'phase4-library' in cell.get('metadata', {}).get('tags', []):
            tree = ast.parse(''.join(cell['source']))
            if any(not isinstance(node, (ast.Import, ast.ImportFrom, ast.FunctionDef)) for node in tree.body):
                raise AssertionError('Definition-only cells must not orchestrate analysis')
            exec(compile(tree, str(NOTEBOOK), 'exec'), ns)
    return ns


class Phase4Contracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ns = load_helpers()
        cls.p3 = phase3_helpers()

    def setUp(self):
        self.assertIn('make_codebook', self.ns, 'Phase 4 codebook support is missing')
        self.spec = {'configuration': self.p3['default_detection_config'](), 'config_id': 'invented-config'}
        self.book = self.ns['make_codebook'](self.spec)

    def evidence(self, zero=False):
        profiles = invented_profiles([4]*12 + ([0]*12 if zero else [10]*12))
        profiles['TOTALORDERNETVALUE'] = profiles.ORDERCOUNT.map(lambda count: D(int(count))*D('100'))
        profiles['AVGORDERNETVALUE'] = profiles.ORDERCOUNT.map(lambda count: D('100') if count else None)
        dev = self.p3['prepare_development'](profiles, invented_quality(profiles), invented_manifest(),
                                           pd.Timestamp('2024-01-01'), pd.Timestamp('2026-01-01'))
        return self.p3['detect_changes'](dev, self.spec['configuration'])

    def probe(self, type_id='ACT_UP', result=None):
        result = self.evidence() if result is None else result
        return self.ns['probe_type'](self.book.set_index('TYPE_ID').loc[type_id],
            result['events'].iloc[0], result['feature_evidence'], result['comparisons'], result['event_links'])

    def test_explicit_codebook_and_subtype_relationship(self):
        self.ns['validate_codebook'](self.book)
        self.assertEqual(set(self.book.TYPE_ID), {'ACT_UP','ACT_DOWN','ACT_ZERO','VAL_UP','VAL_DOWN'})
        self.assertEqual(self.book.set_index('TYPE_ID').loc['ACT_ZERO','PARENT_ID'], 'ACT_DOWN')
        self.assertEqual(self.book.set_index('TYPE_ID').loc['ACT_ZERO','RULE_JSON'].count('comparison_orders_eq'), 1)

    def test_codebook_renders_missing_parents_as_none(self):
        text=self.ns['codebook_markdown'](self.book,dict(codebook_version='fixture',codebook_hash='fixture'))
        self.assertNotIn('**Parent:** nan',text)
        self.assertEqual(text.count('**Parent:** none.'),4)
        self.assertIn('**Parent:** ACT_DOWN.',text)

    def test_analyst_drafts_prefill_notes_without_confirming_cases(self):
        self.assertTrue('review_draft_table' in self.ns,'Review draft support missing')
        cases=pd.DataFrame([dict(CASE_ID='c',REVIEW_BINDING='current-binding',PHASE4_REVIEW_STATUS='pending')])
        drafts=[dict(CASE_ID='c',SOURCE_RUN_ID='old-run',SOURCE_REVIEW_BINDING='old-binding',
            CODEBOOK_HASH='book',PHASE3_RUN_ID='upstream',RECOMMENDED_TYPES='ACT_UP',
            NOTES='Analyst inspected the documented increase; researcher approval remains pending.',
            AUTHOR='Codex-assisted review',STATUS='analyst_reviewed_pending_researcher')]
        table=self.ns['review_draft_table'](cases,drafts,'book','upstream')
        template=self.ns['review_template_for'](cases,table)
        self.assertEqual(template.iloc[0].STATUS,'pending')
        self.assertEqual(template.iloc[0].REVIEW_BINDING,'current-binding')
        self.assertTrue(pd.isna(template.iloc[0].REVIEWER))
        self.assertIn('Analyst inspected',template.iloc[0].NOTES)
        self.assertEqual(cases.iloc[0].PHASE4_REVIEW_STATUS,'pending')
        with self.assertRaises(ValueError):self.ns['review_draft_table'](cases,drafts,'different-book','upstream')
        with self.assertRaises(ValueError):self.ns['review_draft_table'](cases,drafts,'book','different-upstream')
        with self.assertRaises(ValueError):self.ns['review_draft_table'](cases,drafts+drafts,'book','upstream')

    def test_duplicate_missing_and_unknown_ids_are_rejected(self):
        for field, value in [('TYPE_ID','ACT_UP'), ('TYPE_ID',None), ('PARENT_ID','missing')]:
            bad = self.book.copy(); bad.loc[1,field] = value
            with self.subTest(field=field,value=value), self.assertRaises(ValueError):
                self.ns['validate_codebook'](bad)

    def test_invalid_direction_or_contradictory_subtype_rule_is_rejected(self):
        for change in [{'direction':'sideways'}, {'comparison_orders_eq':-1}]:
            bad = self.book.copy(); rule=json.loads(bad.iloc[-1].RULE_JSON);rule.update(change)
            bad.loc[bad.index[-1],'RULE_JSON']=json.dumps(rule)
            with self.subTest(change=change), self.assertRaises(ValueError):self.ns['validate_codebook'](bad)

    def test_qualifying_match_and_nonmatch_are_distinct(self):
        self.assertEqual(self.probe()['OUTCOME'], 'criteria_met')
        self.assertEqual(self.probe('ACT_DOWN')['OUTCOME'], 'criteria_not_met')

    def test_zero_subtype_does_not_require_money_or_followup(self):
        result=self.evidence(True)
        f=result['feature_evidence'];f.loc[f.METRIC.eq('TOTALORDERNETVALUE'),'ANCHOR_STATUS']='unassessable'
        f.loc[:,'FOLLOWUP_STATUS']='not_assessable'
        self.assertEqual(self.probe('ACT_ZERO', result)['OUTCOME'], 'criteria_met')
        self.assertEqual(self.probe('ACT_DOWN', result)['OUTCOME'], 'criteria_met')
        self.assertTrue(f.loc[f.METRIC.eq('AVGORDERNETVALUE'),'COMPARISON_VALUE'].isna().all())

    def test_missing_metric_is_indeterminate_not_negative(self):
        result=self.evidence();result['feature_evidence']=result['feature_evidence'].query("METRIC != 'TOTALORDERNETVALUE'")
        self.assertEqual(self.probe('VAL_UP',result)['OUTCOME'], 'indeterminate')
        self.assertEqual(self.probe('ACT_UP',result)['OUTCOME'], 'criteria_met')

    def test_unsupported_currency_is_not_applicable(self):
        result=self.evidence();result['events'].loc[:,'TRANSACTIONCURRENCY']='USD'
        self.assertEqual(self.probe(result=result)['OUTCOME'], 'not_applicable')

    def test_gbp_match_does_not_become_empirically_validated(self):
        result=self.evidence()
        for key in ['events','feature_evidence','comparisons']:result[key].loc[:,'TRANSACTIONCURRENCY']='GBP'
        got=self.probe(result=result)
        self.assertEqual(got['OUTCOME'],'criteria_met')
        self.assertEqual(got['EMPIRICAL_SCOPE'],'GBP_not_established')

    def test_missing_or_foreign_event_membership_fails_closed(self):
        result=self.evidence();result['event_links']=result['event_links'].iloc[0:0]
        with self.assertRaises(ValueError):self.probe(result=result)

    def test_quality_does_not_disappear_when_numeric_rule_matches(self):
        result=self.evidence();result['feature_evidence'].loc[:,'QUALITY_RESTRICTION']='B amount semantics unknown'
        got=self.probe(result=result)
        self.assertEqual(got['OUTCOME'],'criteria_met')
        self.assertIn('B amount',got['QUALITY_RESTRICTION'])

    def test_differing_windows_are_not_reported_as_same_window(self):
        result=self.evidence();fs=result['feature_evidence'].copy()
        self.assertEqual(self.ns['window_relation'](fs),'same_comparison_windows')
        fs.loc[fs.METRIC.eq('TOTALORDERNETVALUE'),'BOUNDARY']+=pd.DateOffset(months=1)
        self.assertEqual(self.ns['window_relation'](fs),'different_comparison_windows')

    def test_no_detection_is_not_a_stability_claim(self):
        result=self.evidence();f=result['feature_evidence'];f.loc[f.METRIC.eq('TOTALORDERNETVALUE'),'ANCHOR_STATUS']='no_detection'
        got=self.probe('VAL_UP',result)
        self.assertEqual(got['OUTCOME'],'criteria_not_met')
        self.assertNotIn('stable',got['REASON'])

    def test_binding_invalidates_old_review_but_preserves_history(self):
        cases=pd.DataFrame([dict(CASE_ID='case-0001',CUSTOMER_ID='0001',EVENT_ID='event-1',SOURCE='automatic',SELECTION_REASON='invented')])
        bindings=self.ns['case_bindings'](cases,'book-v1','evidence-v1')
        binding=bindings.iloc[0].REVIEW_BINDING
        reviews=[dict(CASE_ID='case-0001',REVIEW_BINDING=binding,STATUS='confirmed',NOTES='Examined evidence and counterexample.',REVIEWER='researcher')]
        current,history=self.ns['reconcile_reviews'](bindings,reviews)
        self.assertEqual(current.iloc[0].PHASE4_REVIEW_STATUS,'confirmed')
        changed=self.ns['case_bindings'](cases,'book-v2','evidence-v1')
        current,history=self.ns['reconcile_reviews'](changed,reviews)
        self.assertEqual(current.iloc[0].PHASE4_REVIEW_STATUS,'stale')
        self.assertEqual(history.iloc[0].STATUS,'confirmed')

    def test_blank_or_duplicate_confirmation_is_rejected(self):
        cases=pd.DataFrame([dict(CASE_ID='case-0001',CUSTOMER_ID='0001',EVENT_ID=None,SOURCE='history_review',SELECTION_REASON='invented')])
        bindings=self.ns['case_bindings'](cases,'v1','e1');binding=bindings.iloc[0].REVIEW_BINDING
        review=dict(CASE_ID='case-0001',REVIEW_BINDING=binding,STATUS='confirmed',NOTES='',REVIEWER='researcher')
        with self.assertRaises(ValueError):self.ns['reconcile_reviews'](bindings,[review])
        review['NOTES']='Reviewed manual provenance.'
        with self.assertRaises(ValueError):self.ns['reconcile_reviews'](bindings,[review,review])

    def test_evaluation_ids_rejected_before_case_behaviour(self):
        tables={'events':pd.DataFrame([dict(CUSTOMER_ID='0002')])}
        with self.assertRaises(ValueError):self.ns['require_development'](tables,invented_manifest())

    def test_roundtrip_preserves_ids_null_integer_and_extreme_decimals(self):
        frame=pd.DataFrame(dict(CUSTOMER_ID=['0001','0002'],COUNT=[1,None],REFERENCE_VALUE=[D('1E+50'),D('1E-50')]))
        with tempfile.TemporaryDirectory() as tmp:
            stem=Path(tmp)/'typed';self.ns['export_typed'](frame,stem,self.ns['schema_for'](frame))
            loaded=self.ns['read_typed'](stem)
            self.assertEqual(list(loaded.CUSTOMER_ID),['0001','0002'])
            self.assertEqual(list(loaded.REFERENCE_VALUE),[D('1E+50'),D('1E-50')])
            self.assertTrue(pd.isna(loaded.COUNT.iloc[1]))

    def test_completion_cannot_be_enabled_by_flag_only(self):
        cases=pd.DataFrame([dict(PHASE4_REVIEW_STATUS='pending')])
        checks=self.ns['completion_phase4'](cases,True,False,True,True)
        self.assertFalse(checks.REVIEWED_AND_SUPPORTED.all())

    def test_empty_collection_cannot_be_released(self):
        checks=self.ns['completion_phase4'](pd.DataFrame(columns=['PHASE4_REVIEW_STATUS']),True,True,True,True)
        self.assertFalse(checks.REVIEWED_AND_SUPPORTED.all())

    def test_selected_probe_keeps_history_review_separate(self):
        self.assertIn('development_probes',self.ns)
        result=self.evidence()
        cases=pd.DataFrame([
            dict(CASE_ID='auto-0001',CUSTOMER_ID='0001',TRANSACTIONCURRENCY='EUR',EVENT_ID=result['events'].iloc[0].EVENT_ID,SOURCE='automatic'),
            dict(CASE_ID='manual-0001',CUSTOMER_ID='0001',TRANSACTIONCURRENCY='EUR',EVENT_ID=None,SOURCE='history_review')])
        outcomes=self.ns['development_probes'](cases,self.book,result)
        self.assertEqual(len(outcomes),10)
        self.assertEqual(set(outcomes.loc[outcomes.CASE_ID.eq('manual-0001'),'OUTCOME']),{'not_applicable'})
        self.assertEqual(set(outcomes.loc[outcomes.CASE_ID.eq('auto-0001') & outcomes.TYPE_ID.eq('ACT_UP'),'OUTCOME']),{'criteria_met'})

    def test_conflicting_matches_are_flagged_and_parent_is_not_duplicated_for_display(self):
        self.assertIn('combination_review',self.ns)
        outcomes=pd.DataFrame([dict(CASE_ID='c',TYPE_ID=t,OUTCOME='criteria_met') for t in ['ACT_UP','ACT_DOWN']])
        combo=self.ns['combination_review'](outcomes,self.book)
        self.assertTrue(combo.iloc[0].CONFLICT)
        outcomes=pd.DataFrame([dict(CASE_ID='c',TYPE_ID=t,OUTCOME='criteria_met') for t in ['ACT_DOWN','ACT_ZERO','VAL_DOWN']])
        combo=self.ns['combination_review'](outcomes,self.book)
        self.assertFalse(combo.iloc[0].CONFLICT)
        self.assertEqual(combo.iloc[0].DISPLAY_LABELS,'ACT_ZERO;VAL_DOWN')

    def test_parameter_table_retains_exact_accepted_units_and_operators(self):
        self.assertIn('parameter_table',self.ns)
        table=self.ns['parameter_table'](self.spec).set_index('PARAMETER_ID')
        self.assertEqual(table.loc['count_absolute','VALUE'],'0.50')
        self.assertEqual(table.loc['count_absolute','OPERATOR'],'>=')
        self.assertEqual(table.loc['variability_multiplier','OPERATOR'],'>')
        self.assertEqual(table.loc['money_absolute:GBP','UNIT'],'GBP/month')

    def test_changed_parameter_binding_prevents_reusing_review(self):
        self.assertIn('codebook_fingerprint',self.ns)
        first=self.ns['codebook_fingerprint'](self.book,self.spec,'v1')
        changed=copy.deepcopy(self.spec);changed['configuration']['relative']=D('0.6')
        self.assertNotEqual(first,self.ns['codebook_fingerprint'](self.book,changed,'v1'))

    def test_evidence_validator_rejects_foreign_source_and_value_mismatch(self):
        self.assertIn('validate_evidence',self.ns)
        result=self.evidence()
        result['cases']=pd.DataFrame(columns=['CASE_ID','CUSTOMER_ID','EVENT_ID'])
        self.ns['validate_evidence'](result,invented_manifest())
        broken={key:frame.copy() for key,frame in result.items()}
        broken['feature_evidence'].loc[0,'COMPARISON_VALUE']=D('999')
        with self.assertRaises(ValueError):self.ns['validate_evidence'](broken,invented_manifest())

    def test_targeted_cases_preserve_phase3_fields_and_manual_provenance(self):
        self.assertIn('select_development_cases',self.ns)
        result=self.evidence()
        original=pd.DataFrame([dict(CASE_ID='manual-0001',CUSTOMER_ID='0001',TRANSACTIONCURRENCY='EUR',EVENT_ID=None,
            SELECTION_GROUP='insufficient_evidence',SELECTION_REASON='invented',SOURCE='history_review',
            REVIEW_STATUS='insufficient_evidence',REVIEW_NOTES='Invented original observation',MANUAL_OBSERVATION='Invented late activity')])
        selected=self.ns['select_development_cases'](original,result['events'],['0001'])
        pd.testing.assert_frame_equal(selected.iloc[:1][original.columns].reset_index(drop=True),original,check_dtype=False)
        self.assertEqual(len(selected),2)
        self.assertEqual(selected.iloc[1].REVIEW_STATUS,'unreviewed')

    def test_partial_history_context_never_reads_evaluation_customers(self):
        self.assertIn('load_selected_context',self.ns)
        # A fully invented temporary canonical publication, not repository data.
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);data=root/'data/data-example'
            profiles=invented_profiles();quality=invented_quality(profiles);quality['ROLE']='development'
            orders=pd.DataFrame([dict(SALESORDER='00001',SOLDTOPARTY='0001',SALESORDERDATE=pd.Timestamp('2024-01-03'),TRANSACTIONCURRENCY='EUR',TOTALNETAMOUNT=D('41.00'))])
            eligibility=pd.DataFrame([dict(SALESORDER='00001',CUSTOMER_ID='0001',ROLE='development',ELIGIBILITY='eligible')])
            for frame,path in [(profiles,'processed/001_customer_monthly_profiles'),(quality,'processed/phase2_quality/current/monthly_quality'),
                               (orders,'interim/001_order_header_data'),(eligibility,'processed/phase2_quality/current/order_eligibility')]:
                self.ns['export_typed'](frame,data/path,self.ns['schema_for'](frame))
            cases=pd.DataFrame([dict(CUSTOMER_ID='0002')])
            with self.assertRaises(ValueError):self.ns['load_selected_context'](data,cases,invented_manifest())

    def test_publication_stages_precise_results_and_reusable_handoff(self):
        self.assertIn('publish_phase4',self.ns)
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);data=root/'data/data-example';out=root/'outputs/exports'
            cases=pd.DataFrame([dict(CASE_ID='c',PHASE4_REVIEW_STATUS='pending')])
            tables={'codebook':self.book,'cases':cases}
            record=dict(run_id='invented',codebook_version='v1',codebook_hash='hash',phase3_run_id='invented-upstream',
                input_files=[],source_notebook=None,review_confirmed=False,final_review_supported=False,technical_verified=True)
            directory,published=self.ns['publish_phase4'](data,out,tables,{},record,'# Invented report')
            self.assertFalse(published['phase_complete'])
            self.assertFalse(published['released_for_phase5'])
            self.assertTrue((directory/'taxonomy_overview.md').is_file())
            self.assertTrue((data/'processed/phase4_taxonomy/current/run_reference.json').is_file())
            self.ns['verify_manifest'](directory)

    def test_pair_publication_rolls_back_both_previous_directories(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for name in ['a','b','old-a','old-b']:
                (root/name).mkdir();(root/name/'value').write_text(name)
            original=Path.replace
            def failing_replace(source,destination):
                if '.phase4-stage-' in source.name and destination.name=='old-b':raise OSError('invented replacement failure')
                return original(source,destination)
            with patch.object(Path,'replace',failing_replace),self.assertRaises(OSError):
                self.ns['publish_targets']([(root/'a',root/'old-a'),(root/'b',root/'old-b')])
            self.assertEqual((root/'old-a/value').read_text(),'old-a')
            self.assertEqual((root/'old-b/value').read_text(),'old-b')

    def test_revision_requires_rationale_and_explicit_reassessment(self):
        self.assertIn('revision_table',self.ns)
        with self.assertRaises(ValueError):
            self.ns['revision_table']([dict(REVISION_ID='r1')])
        row=dict(REVISION_ID='r1',FROM_VERSION='v1',TO_VERSION='v2',PREVIOUS_DEFINITION='old',
                 IDENTIFIED_WEAKNESS='overlap',NEW_DEFINITION='new',RATIONALE='invented counterexample',
                 AFFECTED_TYPES='ACT_UP',AFFECTED_CASES='c',ASSIGNMENT_IMPACT='recheck',
                 REASSESSMENT_STATUS='pending',CONFIRMATION_STATUS='proposed')
        self.assertEqual(self.ns['revision_table']([row]).iloc[0].REASSESSMENT_STATUS,'pending')

    def test_final_binding_does_not_depend_on_typing_review_notes(self):
        self.assertIn('assessment_binding',self.ns)
        cases=pd.DataFrame([dict(CASE_ID='c',REVIEW_BINDING='evidence-binding',PHASE4_REVIEW_NOTES='first')])
        first=self.ns['assessment_binding'](cases,'v1','library1')
        cases.loc[0,'PHASE4_REVIEW_NOTES']='second'
        self.assertEqual(first,self.ns['assessment_binding'](cases,'v1','library1'))
        self.assertNotEqual(first,self.ns['assessment_binding'](cases,'v1','library2'))

    def test_final_review_requires_all_six_topics_and_confirmed_revisions(self):
        self.assertIn('final_review_supported',self.ns)
        self.assertFalse(self.ns['final_review_supported']({},'same','same',self.ns['revision_table']([]),'v1'))
        topics=['purpose_and_scope','interpretive_value_and_type_boundaries','evidence_and_counterexamples',
            'combinations_conflicts_and_uncovered_cases','revision_reassessment_no_unresolved_contradictions','phase5_readiness_and_restrictions']
        summaries={name:'Examined this criterion with supporting evidence.' for name in topics}
        self.assertTrue(self.ns['final_review_supported'](summaries,'same','same',self.ns['revision_table']([]),'v1'))
        self.assertFalse(self.ns['final_review_supported'](summaries,'old','new',self.ns['revision_table']([]),'v1'))
        row=dict(REVISION_ID='r1',FROM_VERSION='v0',TO_VERSION='v1',PREVIOUS_DEFINITION='old',
            IDENTIFIED_WEAKNESS='overlap',NEW_DEFINITION='new',RATIONALE='invented counterexample',
            AFFECTED_TYPES='ACT_UP',AFFECTED_CASES='c',ASSIGNMENT_IMPACT='recheck',
            REASSESSMENT_STATUS='completed',CONFIRMATION_STATUS='proposed')
        self.assertFalse(self.ns['final_review_supported'](summaries,'same','same',self.ns['revision_table']([row]),'v1'))
        row['CONFIRMATION_STATUS']='confirmed'
        self.assertTrue(self.ns['final_review_supported'](summaries,'same','same',self.ns['revision_table']([row]),'v1'))
        self.assertFalse(self.ns['final_review_supported'](summaries,'same','same',self.ns['revision_table']([row]),'v2'))
        row['CONFIRMATION_STATUS']='rejected';row['REASSESSMENT_STATUS']='not_required'
        self.assertTrue(self.ns['final_review_supported'](summaries,'same','same',self.ns['revision_table']([row]),'v0'))
        row['CONFIRMATION_STATUS']='unrecognized'
        with self.assertRaises(ValueError):self.ns['revision_table']([row])

    def test_history_plot_and_matrix_support_empty_and_zero_average(self):
        self.assertIn('plot_case_context',self.ns)
        import matplotlib.pyplot as plt
        profiles=invented_profiles([0]*24)
        features=pd.DataFrame(columns=['EVENT_ID','METRIC'])
        case=pd.Series(dict(CUSTOMER_ID='0001',TRANSACTIONCURRENCY='EUR',CASE_ID='c',EVENT_ID=None))
        fig=self.ns['plot_case_context'](case,profiles,features,pd.Timestamp('2024-01-01'),pd.Timestamp('2026-01-01'))
        self.assertEqual(len(fig.axes),3)
        self.assertEqual(len(fig.axes[0].lines[0].get_ydata()),24)
        plt.close(fig)
        fig=self.ns['plot_case_type_matrix'](pd.DataFrame(columns=['CASE_ID','TYPE_ID','OUTCOME']))
        plt.close(fig)

    def invented_publication(self,root):
        """Complete fabricated upstream bundle, with no repository dataset access."""
        data=root/'data/data-example';out=root/'outputs/exports';current=out/'phase3/current'
        reusable=data/'processed/phase3_evidence/current'
        def dump(relative,value):
            path=root/relative;path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(json.dumps(value,default=str));return path
        def export(frame,path):
            clean=frame.copy().replace({'':None})
            self.ns['export_typed'](clean,path,self.ns['schema_for'](clean))
        reservation={'seed':'invented','scope':'customer'}
        manifest=invented_manifest();manifest['PRIOR_EXPOSURE_RECORDED']=False
        export(manifest,data/'interim/phase1_evidence/current/evidence_manifest')
        dump('data/data-example/interim/phase1_evidence/current/evidence_record.json',reservation)
        source={'cells':[dict(cell_type='markdown',source=['# Invented upstream source'])]}
        for phase in ['002_U','003_U']:dump(f'src/notebooks/{phase}_phase_notebook.ipynb',source)
        dump('outputs/exports/phase1/current/run_record.json',dict(run_id='p1',evidence_record=reservation))
        dump('outputs/exports/phase2/current/run_record.json',dict(run_id='p2',evidence_record=reservation,
            source_notebook='src/notebooks/002_U_phase_notebook.ipynb',
            source_notebook_sha256=self.ns['source_fingerprint'](root/'src/notebooks/002_U_phase_notebook.ipynb')))
        profiles=invented_profiles([4]*12+[10]*12)
        profiles['TOTALORDERNETVALUE']=profiles.ORDERCOUNT.map(lambda c:D(int(c))*D('100'))
        profiles['AVGORDERNETVALUE']=D('100')
        quality=invented_quality(profiles);quality['ROLE']='development'
        orders=[]
        for row in profiles.itertuples():
            for index in range(row.ORDERCOUNT):
                orders.append(dict(SALESORDER=f'{len(orders):06d}',SOLDTOPARTY=row.CUSTOMER_ID,
                    SALESORDERDATE=row.PERIODSTART+pd.Timedelta(days=1),TRANSACTIONCURRENCY='EUR',TOTALNETAMOUNT=D('100')))
        orders=pd.DataFrame(orders)
        eligibility=pd.DataFrame([dict(SALESORDER=x.SALESORDER,CUSTOMER_ID=x.SOLDTOPARTY,ROLE='development',ELIGIBILITY='eligible') for x in orders.itertuples()])
        for frame,path in [(profiles,'processed/001_customer_monthly_profiles'),(quality,'processed/phase2_quality/current/monthly_quality'),
                           (orders,'interim/001_order_header_data'),(eligibility,'processed/phase2_quality/current/order_eligibility')]:export(frame,data/path)
        for path in ['docs/project/bachelor_thesis_project_plan.md','docs/framework/fuucce_framework.md',
                     'docs/project/data_description.md','docs/project/notebook_template.md']:
            dump(path,{'fixture':'invented specification'})
        result=self.evidence()
        result['cases']=pd.DataFrame([dict(CASE_ID='fixture-case',CUSTOMER_ID='0001',TRANSACTIONCURRENCY='EUR',
            EVENT_ID=result['events'].iloc[0].EVENT_ID,SELECTION_GROUP='automatic_combined',SELECTION_REASON='invented coverage',
            SOURCE='automatic',REVIEW_STATUS='reviewed',REVIEW_NOTES='Invented Phase 3 review',MANUAL_OBSERVATION=None)])
        for name in ['events','event_links','comparisons','feature_evidence','cases']:
            export(result[name],reusable/name);export(result[name],current/'tables'/name)
        export(pd.DataFrame(columns=['CASE_ID','STATUS']),current/'tables/case_review_reconciliation')
        export(pd.DataFrame([dict(ITEM='invented',COUNT=1,DENOMINATOR='invented histories')]),current/'tables/processing_summary')
        specification={'configuration':self.spec['configuration'],'config_id':self.p3['config_id'](self.spec['configuration'])}
        dump('data/data-example/processed/phase3_evidence/current/detection_specification.json',specification)
        dump('data/data-example/processed/phase3_evidence/current/run_reference.json',dict(run_id='p3',config_id=specification['config_id'],phase_complete=True))
        references=[dict(FILE=str(p.relative_to(root)),SHA256=self.ns['sha256_file'](p)) for p in sorted(reusable.iterdir())]
        inputs=[]
        for folder in [data/'interim',data/'processed',data/'processed/phase2_quality/current',data/'interim/phase1_evidence/current']:
            for p in sorted(folder.iterdir()):
                if p.is_file():inputs.append(dict(FILE=str(p.relative_to(root)),SHA256=self.ns['sha256_file'](p)))
        for p in [out/'phase1/current/run_record.json',out/'phase2/current/run_record.json',
                  *[root/name for name in ['docs/project/bachelor_thesis_project_plan.md','docs/framework/fuucce_framework.md',
                    'docs/project/data_description.md','docs/project/notebook_template.md']]]:
            inputs.append(dict(FILE=str(p.relative_to(root)),SHA256=self.ns['sha256_file'](p)))
        self.assertEqual(len(inputs),22)
        record=dict(run_id='p3',phase1_run_id='p1',phase2_run_id='p2',phase_complete=True,review_confirmed=True,
            roundtrip_verified=True,config_id=specification['config_id'],configuration=specification['configuration'],
            source_notebook='src/notebooks/003_U_phase_notebook.ipynb',
            source_notebook_sha256=self.ns['source_fingerprint'](root/'src/notebooks/003_U_phase_notebook.ipynb'),
            input_files=inputs,reusable_artifacts=references,observation_start='2024-01-01',observation_end_exclusive='2026-01-01')
        dump('outputs/exports/phase3/current/run_record.json',record)
        manifest_rows=pd.DataFrame([dict(FILE=str(p.relative_to(current)),KIND='invented',BYTES=p.stat().st_size,SHA256=self.ns['sha256_file'](p))
                                   for p in sorted(current.rglob('*')) if p.is_file()])
        export(manifest_rows,current/'artifacts/artifact_manifest')
        return data,out

    def test_complete_invented_publication_loads_selected_evidence_and_preserves_reservation(self):
        self.assertIn('load_phase4_inputs',self.ns)
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);data,out=self.invented_publication(root)
            loaded=self.ns['load_phase4_inputs'](data,out,'p3')
            cases=self.ns['select_development_cases'](loaded['tables']['cases'],loaded['tables']['events'],[])
            profiles,orders,quality=self.ns['load_selected_context'](data,cases,loaded['manifest'])
            self.assertEqual(set(profiles.CUSTOMER_ID),{'0001'})
            self.assertEqual(len(profiles),24)
            self.assertTrue(self.ns['context_reconciliation'](profiles,orders).PASSED.all())
            self.assertEqual(loaded['manifest'].set_index('CUSTOMER_ID').loc['0002','ROLE'],'evaluation')
            # A changed canonical input must stop a later load without rewriting anything.
            path=data/'processed/001_customer_monthly_profiles.csv'
            path.write_text(path.read_text()+'changed')
            with self.assertRaises(ValueError):self.ns['load_phase4_inputs'](data,out,'p3')

    def test_full_invented_development_payload_exports_without_inference_or_false_release(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);data,out=self.invented_publication(root)
            loaded=self.ns['load_phase4_inputs'](data,out,'p3');evidence=loaded['tables']
            selected=self.ns['select_development_cases'](evidence['cases'],evidence['events'],[])
            selected=self.ns['case_bindings'](selected,'invented-book','invented-evidence')
            cases,history=self.ns['reconcile_reviews'](selected,[])
            probes=self.ns['development_probes'](cases,self.book,evidence)
            profiles,orders,quality=self.ns['load_selected_context'](data,cases,loaded['manifest'])
            tables=dict(codebook=self.book,parameters=self.ns['parameter_table'](loaded['specification']),
                relationships=self.ns['type_relationships'](self.book),cases=cases,review_history=history,
                case_probes=probes,combinations=self.ns['combination_review'](probes,self.book),
                type_examples=self.ns['type_examples'](probes,cases),decisions=self.ns['decision_record'](),
                revisions=self.ns['revision_table']([]),scope_restrictions=self.ns['scope_restrictions'](),
                extension_candidates=self.ns['extension_candidates'](),phase3_cases=evidence['cases'],
                phase3_review_history=evidence['phase3_review_history'],processing_summary=evidence['processing_summary'],
                selected_features=evidence['feature_evidence'],selected_comparisons=evidence['comparisons'],
                selected_profiles=profiles,selected_orders=orders,selected_quality=quality,
                register_coverage=self.ns['coverage_table'](evidence['events'],cases,evidence['feature_evidence']),
                context_reconciliation=self.ns['context_reconciliation'](profiles,orders))
            record=dict(run_id='invented-p4',codebook_version='v1',codebook_hash='invented-book',phase3_run_id='p3',
                input_files=loaded['input_files'],source_notebook=None,review_confirmed=False,
                final_review_supported=False,technical_verified=True)
            directory,published=self.ns['publish_phase4'](data,out,tables,{},record,self.ns['phase4_report'](tables,record))
            self.assertFalse(published['released_for_phase5'])
            self.assertEqual(len(self.ns['read_typed'](directory/'tables/case_probes')),5)
            self.assertEqual(self.ns['read_typed'](directory/'tables/selected_orders').SALESORDER.iloc[0],'000000')
            self.assertEqual(self.ns['read_typed'](directory/'tables/revisions').columns.tolist(),tables['revisions'].columns.tolist())
            self.ns['verify_manifest'](directory)


if __name__ == '__main__':unittest.main()
