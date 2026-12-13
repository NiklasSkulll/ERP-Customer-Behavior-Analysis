"""Definition-only Phase 5 checks. All behavioural inputs are invented.

No analytical notebook cells, real datasets, generators or archives execute.
"""
import ast
import copy
from decimal import Decimal as D, localcontext
import json
from pathlib import Path
import tempfile
import unittest

import pandas as pd

from test_phase4_contracts import load_helpers as phase4_helpers
import test_phase4_contracts as phase4_tests
from test_phase3_contracts import load_helpers as phase3_helpers, invented_manifest

NOTEBOOK = Path(__file__).resolve().parents[2] / 'src/notebooks/005_C_phase_notebook.ipynb'


def load_helpers():
    raw = NOTEBOOK.read_text()
    notebook = json.loads(raw) if raw.strip() else {'cells': []}
    ns = {}
    for cell in notebook['cells']:
        if 'phase5-library' in cell.get('metadata', {}).get('tags', []):
            tree = ast.parse(''.join(cell['source']))
            if any(not isinstance(node, (ast.Import, ast.ImportFrom, ast.FunctionDef)) for node in tree.body):
                raise AssertionError('Phase 5 library must contain definitions/imports only')
            exec(compile(tree, str(NOTEBOOK), 'exec'), ns)
    return ns


def invented_event(count_after=12, money_after='1200', reference_orders=6):
    """One independent reference event with two comparisons, not detector output.

    Reference has monthly counts [1,1,1,1,1,1] and recorded totals 100/month.
    All figures describe this same 6+6 month window. The optional five-order
    case has [1,1,1,1,1,0] and 500 total, so money is unassessable.
    """
    def divide(a,b):
        with localcontext() as context:
            context.prec=50
            return a/b
    def subtract(a,b):
        with localcontext() as context:
            context.prec=50
            return a-b
    event = dict(EVENT_ID='event-0001', CONFIG_ID='fixture-config', CUSTOMER_ID='0001',
        TRANSACTIONCURRENCY='EUR', ANCHOR_DETECTION_ID='count-0001',
        REFERENCE_START=pd.Timestamp('2024-01-01'), BOUNDARY=pd.Timestamp('2024-07-01'),
        COMPARISON_END=pd.Timestamp('2025-01-01'), REVIEW_STATUS='unreviewed',
        CONSOLIDATION_LIMITATION='Invented independent reference event')
    comparisons=[];features=[];links=[]
    for metric,identifier,total in [('ORDERCOUNT','count-0001',D(count_after)),
                                     ('TOTALORDERNETVALUE','money-0001',D(money_after))]:
        money=metric=='TOTALORDERNETVALUE';x=D(reference_orders)*100 if money else D(reference_orders)
        counts={5:[1,1,1,1,1,0],6:[1,1,1,1,1,1],12:[1,1,1,3,3,3]}[reference_orders]
        monthly=[D(v)*(100 if money else 1) for v in counts]
        numerator=sum(abs(v*6-x) for v in monthly)
        diff=total-x; before=divide(x,6);after=divide(total,6)
        variability=abs(diff)*6>2*numerator
        magnitude=abs(diff)>=(D('100') if money else D('.50'))*6 and abs(diff)>=D('.50')*x
        enough=reference_orders>=(6 if money else 3)
        detected=enough and variability and magnitude
        change=subtract(after,before);ratio=divide(change,before) if before>=(D(100) if money else D('.50')) else None
        source=dict(DETECTION_ID=identifier,CONFIG_ID='fixture-config',CUSTOMER_ID='0001',
            TRANSACTIONCURRENCY='EUR',METRIC=metric,UNIT='EUR/month' if money else 'orders/month',
            REFERENCE_START=event['REFERENCE_START'],BOUNDARY=event['BOUNDARY'],COMPARISON_END=event['COMPARISON_END'],
            REFERENCE_MONTHS=6,COMPARISON_MONTHS=6,REFERENCE_ORDERS=reference_orders,COMPARISON_ORDERS=count_after,
            REFERENCE_ACTIVE_MONTHS=min(reference_orders,6),COMPARISON_ACTIVE_MONTHS=min(count_after,6),
            REFERENCE_TOTAL=D(reference_orders)*100,COMPARISON_TOTAL=D(money_after),
            REFERENCE_AVERAGE=D(100),COMPARISON_AVERAGE=divide(D(money_after),count_after) if count_after else None,
            REFERENCE_MEAN=before,COMPARISON_MEAN=after,REFERENCE_AAD=divide(numerator,36),
            REFERENCE_ABSOLUTE_DEVIATION_NUMERATOR=numerator,ABSOLUTE_CHANGE=diff/6,
            RELATIVE_CHANGE=diff/x,RELATIVE_STATUS='defined',DIRECTION='increase' if diff>0 else 'decrease' if diff<0 else 'unchanged',
            ABSOLUTE_THRESHOLD=D('100') if money else D('.50'),RELATIVE_THRESHOLD=D('.50'),VARIABILITY_MULTIPLIER=D(2),
            EVIDENCE_MET=enough,VARIABILITY_MET=variability,MAGNITUDE_MET=magnitude,
            STATUS='detected' if detected else 'no_detection' if enough else 'unassessable',
            REASON='criteria_met' if detected else 'criteria_not_met' if enough else 'insufficient_reference_orders',
            B_ORDERS=0,B_RECORDED_TOTAL=D(0),UNRESOLVED_ORDERS=0,QUALITY_RESTRICTION=None)
        comparisons.append(source)
        if detected:links.append(dict(EVENT_ID=event['EVENT_ID'],DETECTION_ID=identifier))
        features.append(dict(EVENT_ID=event['EVENT_ID'],DETECTION_ID=identifier,CUSTOMER_ID='0001',TRANSACTIONCURRENCY='EUR',
            METRIC=metric,UNIT=source['UNIT'],REFERENCE_START=event['REFERENCE_START'],BOUNDARY=event['BOUNDARY'],COMPARISON_END=event['COMPARISON_END'],
            REFERENCE_VALUE=before,COMPARISON_VALUE=after,ABSOLUTE_CHANGE=change,RELATIVE_CHANGE=ratio,
            RELATIVE_STATUS='defined' if ratio is not None else 'unavailable_or_small_nonpositive_reference',
            ANCHOR_STATUS=source['STATUS'],FOLLOWUP_START=event['COMPARISON_END'],FOLLOWUP_END=pd.Timestamp('2025-04-01'),
            FOLLOWUP_STATUS='not_assessable',FOLLOWUP_REASON='observation_boundary',FOLLOWUP_MONTHS=0,FOLLOWUP_VALUE=None,
            FOLLOWUP_B_ORDERS=0,FOLLOWUP_QUALITY_RESTRICTION=None,B_ORDERS=0,QUALITY_RESTRICTION=None))
    average={**features[0], 'METRIC':'AVGORDERNETVALUE','UNIT':'EUR/order',
        'REFERENCE_VALUE':D(100),'COMPARISON_VALUE':divide(D(money_after),count_after) if count_after else None,
        'ABSOLUTE_CHANGE':subtract(divide(D(money_after),count_after),D(100)) if count_after else None,
        'RELATIVE_CHANGE':divide(subtract(divide(D(money_after),count_after),D(100)),D(100)) if count_after else None,
        'RELATIVE_STATUS':'defined' if count_after else 'unavailable_or_small_nonpositive_reference','ANCHOR_STATUS':'descriptive_only'}
    features.append(average)
    return dict(events=pd.DataFrame([event]),comparisons=pd.DataFrame(comparisons),
        feature_evidence=pd.DataFrame(features),event_links=pd.DataFrame(links,columns=['EVENT_ID','DETECTION_ID']),
        cases=pd.DataFrame(columns=['CASE_ID','EVENT_ID','CUSTOMER_ID']))


class Phase5Contracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ns=load_helpers();cls.p4=phase4_helpers();cls.p3=phase3_helpers()

    def setUp(self):
        self.assertIn('classify_events',self.ns,'Phase 5 classifier is missing')
        self.spec=dict(configuration=self.p3['default_detection_config'](),config_id='fixture-config')
        self.book=self.p4['make_codebook'](self.spec)

    def classify(self,evidence=None):
        return self.ns['classify_events'](invented_event() if evidence is None else evidence,self.book,self.spec,self.p4)

    def test_all_types_have_outcomes_and_exact_condition_traces(self):
        got=self.classify();self.assertEqual(len(got['type_outcomes']),5)
        outcomes=got['type_outcomes'].set_index('TYPE_ID').OUTCOME.to_dict()
        self.assertEqual(outcomes,dict(ACT_UP='criteria_met',ACT_DOWN='criteria_not_met',ACT_ZERO='criteria_not_met',VAL_UP='criteria_met',VAL_DOWN='criteria_not_met'))
        self.assertEqual(got['assignments'].iloc[0].LOGICAL_LABELS,'ACT_UP;VAL_UP')
        self.assertTrue({'OPERATOR','LEFT_VALUE','RIGHT_VALUE','CONDITION_RESULT','CONDITION_ID','TRACE_ID','GROUP_ID','BRANCH'}.issubset(got['rule_conditions']))
        self.assertEqual(set(got['rule_conditions'].TRACE_ID),set(got['type_outcomes'].TRACE_ID))

    def test_zero_parent_and_display_are_separate(self):
        got=self.classify(invented_event(0,'0'));row=got['assignments'].iloc[0]
        self.assertEqual(row.LOGICAL_LABELS,'ACT_DOWN;ACT_ZERO;VAL_DOWN')
        self.assertEqual(row.DISPLAY_LABELS,'ACT_ZERO;VAL_DOWN')
        self.assertIn('ACT_DOWN',row.IMPLIED_LABELS)
        self.assertTrue(got['type_outcomes'].set_index('TYPE_ID').loc['ACT_DOWN','DIRECT_MATCH'])

    def test_insufficient_money_is_partial_without_losing_count(self):
        got=self.classify(invented_event(1,'100',5));o=got['type_outcomes'].set_index('TYPE_ID')
        self.assertEqual(o.loc['VAL_DOWN','OUTCOME'],'indeterminate')
        self.assertEqual(o.loc['ACT_DOWN','OUTCOME'],'criteria_met')
        self.assertEqual(got['assignments'].iloc[0].ASSESSABILITY,'partial')
        skipped=got['rule_conditions'].query("TYPE_ID == 'VAL_DOWN' and CONDITION_ID == 'direction'")
        self.assertEqual(len(skipped),1);self.assertEqual(skipped.iloc[0].CONDITION_RESULT,'not_evaluated')

    def test_nonmatch_is_not_stability_and_no_labels_is_legal(self):
        got=self.classify(invented_event(6,'600'))
        self.assertTrue(got['type_outcomes'].OUTCOME.eq('criteria_not_met').all())
        self.assertEqual(got['assignments'].iloc[0].ASSIGNMENT_STATUS,'unassigned')

    def test_missing_grid_or_foreign_links_are_errors_not_indeterminate(self):
        for mutate in [lambda e:e.__setitem__('feature_evidence',e['feature_evidence'].drop(index=0)),
                       lambda e:e['event_links'].__setitem__('EVENT_ID','foreign')]:
            e=invented_event();mutate(e)
            with self.assertRaises(ValueError):self.classify(e)

    def test_tampered_numeric_gate_is_an_integrity_error(self):
        e=invented_event();e['comparisons'].loc[0,'VARIABILITY_MET']=False
        with self.assertRaises(ValueError):self.classify(e)
        e=invented_event();e['comparisons']=e['comparisons'].astype({'EVIDENCE_MET':object});e['comparisons'].loc[0,'EVIDENCE_MET']=None
        with self.assertRaises((ValueError,TypeError)):self.classify(e)

    def test_equality_at_variability_boundary_does_not_match(self):
        # Reference [1,1,1,3,3,3]: mean 2, AAD 1; comparison mean 4.
        # Difference 2 equals 2*AAD, magnitude gates pass, variability does not.
        e=invented_event(24,'2400',12)
        self.assertEqual(self.classify(e)['type_outcomes'].set_index('TYPE_ID').loc['ACT_UP','OUTCOME'],'criteria_not_met')

    def test_currency_scope_and_gbp_limit_are_preserved(self):
        e=invented_event()
        for name in ['events','comparisons','feature_evidence']:e[name]['TRANSACTIONCURRENCY']='USD'
        for name in ['comparisons','feature_evidence']:e[name].loc[e[name].METRIC.eq('TOTALORDERNETVALUE'),'UNIT']='USD/month'
        e['feature_evidence'].loc[e['feature_evidence'].METRIC.eq('AVGORDERNETVALUE'),'UNIT']='USD/order'
        got=self.classify(e)['type_outcomes']
        self.assertTrue(got.OUTCOME.eq('not_applicable').all())
        self.assertTrue(got.EMPIRICAL_SCOPE.eq('outside_defined_currency_scope').all())

    def test_empty_inputs_keep_typed_columns_and_determinism(self):
        e={k:v.iloc[:0] for k,v in invented_event().items()};got=self.classify(e)
        self.assertEqual(len(got['assignments']),0);self.assertIn('EVENT_ID',got['assignments'])
        pd.testing.assert_frame_equal(self.classify()['rule_conditions'],self.classify()['rule_conditions'])

    def test_legacy_hash_survives_parquet_null_representation(self):
        with tempfile.TemporaryDirectory() as tmp:
            stem=Path(tmp)/'book';self.p4['export_typed'](self.book,stem,self.p4['schema_for'](self.book))
            reloaded=self.p4['read_typed'](stem)
            expected=self.p4['codebook_fingerprint'](self.book,self.spec,'fixture-version')
            self.assertEqual(self.ns['legacy_codebook_hash'](reloaded,self.spec,'fixture-version',self.p4),expected)

    def describe(self,evidence=None):
        self.assertIn('describe_events',self.ns,'Phase 5 data-to-text support missing')
        e=invented_event() if evidence is None else evidence
        return self.ns['describe_events'](self.classify(e),e,{'codebook':'fixture','config':'fixture'},self.ns['description_policy']())

    def test_description_claims_have_exact_sources_and_numeric_roles(self):
        b=self.describe();text=b['descriptions'].iloc[0].TEXT
        self.assertIn('6 orders',text);self.assertIn('12 orders',text)
        self.assertIn('1.00',text);self.assertIn('2.00',text)
        self.assertEqual(len(b['description_evidence']),3)
        self.assertTrue(b['description_components'].SOURCE_REFS_JSON.map(lambda x:bool(json.loads(x))).all())
        self.assertTrue(self.ns['validate_descriptions'](b))

    def test_zero_average_is_not_a_zero_order_value_claim(self):
        b=self.describe(invented_event(0,'0'));text=b['descriptions'].iloc[0].TEXT
        self.assertIn('ACT_ZERO',text);self.assertNotIn('assigned ACT_DOWN',text)
        self.assertIn('undefined',text);self.assertIn('complete',text)
        self.assertNotIn('average order value fell',text.lower())

    def test_partial_description_explains_money_evidence_and_no_persistence(self):
        text=self.describe(invented_event(1,'100',5))['descriptions'].iloc[0].TEXT
        self.assertIn('indeterminate',text);self.assertIn('5',text);self.assertIn('6',text)
        self.assertNotIn('persistent decrease',text)

    def test_nonmatch_description_does_not_claim_unchanged(self):
        b=self.describe(invented_event(6,'600'));text=b['descriptions'].iloc[0].TEXT
        self.assertIn('No taxonomy type is assigned',text)
        self.assertIn('does not establish unchanged',text)

    def test_description_preserves_two_distinct_windows(self):
        e=invented_event();f=e['feature_evidence'];c=e['comparisons']
        for frame,selector in [(f,f.METRIC.eq('TOTALORDERNETVALUE')),(c,c.METRIC.eq('TOTALORDERNETVALUE'))]:
            for col in ['REFERENCE_START','BOUNDARY','COMPARISON_END']:frame.loc[selector,col]+=pd.DateOffset(months=1)
        text=self.describe(e)['descriptions'].iloc[0].TEXT
        self.assertIn('January 2024',text);self.assertIn('February 2024',text)
        self.assertIn('windows differ',text)

    def test_display_rounding_is_distinct_from_exact_decision_values(self):
        self.assertIn('format_number',self.ns)
        self.assertEqual(self.ns['format_number'](D('1.005'),2),'1.01')
        self.assertEqual(self.ns['format_number'](None,2),'unavailable')
        self.assertEqual(self.ns['format_number'](D('1E+50'),2),'100000000000000000000000000000000000000000000000000.00')

    def test_description_b_scope_and_gbp_are_visible(self):
        e=invented_event();e['feature_evidence']['B_ORDERS']=1;e['comparisons']['B_ORDERS']=1
        for name in ['events','comparisons','feature_evidence']:e[name]['TRANSACTIONCURRENCY']='GBP'
        for name in ['feature_evidence','comparisons']:e[name].loc[e[name].METRIC.eq('TOTALORDERNETVALUE'),'UNIT']='GBP/month'
        e['feature_evidence'].loc[e['feature_evidence'].METRIC.eq('AVGORDERNETVALUE'),'UNIT']='GBP/order'
        text=self.describe(e)['descriptions'].iloc[0].TEXT
        self.assertIn('B-status',text);self.assertIn('GBP',text);self.assertIn('not established',text)

    def test_empty_descriptions_and_mutated_text_detection(self):
        e={k:v.iloc[:0] for k,v in invented_event().items()};b=self.describe(e)
        self.assertTrue(b['descriptions'].empty);self.assertTrue(self.ns['validate_descriptions'](b))
        b=self.describe();b['descriptions'].loc[0,'TEXT']='Customer is dissatisfied.'
        with self.assertRaises(ValueError):self.ns['validate_descriptions'](b)

    def test_false_evidence_gate_and_wrong_before_values_are_rejected(self):
        e=invented_event();e['comparisons'].loc[0,'REFERENCE_ACTIVE_MONTHS']=1
        with self.assertRaises(ValueError):self.classify(e)
        e=invented_event()
        e['comparisons'].loc[0,'REFERENCE_MEAN']=D('999');e['feature_evidence'].loc[0,'REFERENCE_VALUE']=D('999')
        with self.assertRaises(ValueError):self.classify(e)

    def test_all_integer_order_fields_reject_fractional_values(self):
        e=invented_event();e['comparisons']=e['comparisons'].astype({'COMPARISON_ORDERS':object});e['comparisons'].loc[0,'COMPARISON_ORDERS']=D('12.5')
        with self.assertRaises(ValueError):self.classify(e)

    def test_nonmatch_text_retains_temporal_context(self):
        text=self.describe(invented_event(6,'600'))['descriptions'].iloc[0].TEXT
        self.assertIn('January 2024',text);self.assertIn('December 2024',text)

    def test_feature_change_cannot_disagree_with_measurements_or_units(self):
        for field,value in [('ABSOLUTE_CHANGE',D('-99')),('RELATIVE_CHANGE',D('999')),('UNIT','EUR/order')]:
            e=invented_event();e['feature_evidence'].loc[0,field]=value
            with self.subTest(field=field),self.assertRaises(ValueError):self.classify(e)

    def test_conflicts_are_withheld_without_losing_diagnostics(self):
        rows=self.classify()['type_outcomes'].copy();rows.loc[rows.TYPE_ID.eq('ACT_DOWN'),'OUTCOME']='criteria_met'
        got=self.ns['reconcile_labels'](rows,self.p4['type_relationships'](self.book)).iloc[0]
        self.assertTrue(got.CONFLICT);self.assertEqual(got.ASSIGNMENT_STATUS,'withheld_conflict');self.assertTrue(pd.isna(got.DISPLAY_LABELS))

    def test_review_binding_changes_with_text_and_confirmation_cannot_override_checks(self):
        self.assertTrue('review_state' in self.ns,'Review gate missing')
        r=self.classify();d=self.describe();config={'version':'fixture'}
        state=self.ns['review_state'](r,d,config,[],{},False,True)
        self.assertFalse(state['released_for_phase6'])
        reviews=[dict(EVENT_ID='event-0001',REVIEW_BINDING=state['reviews'].iloc[0].REVIEW_BINDING,
            STATUS='confirmed',NOTES='Invented independent manual evidence and prose review.',REVIEWER='invented researcher')]
        summaries={k:'Invented substantive assessment.' for k in self.ns['review_topics']()}
        pending=self.ns['review_state'](r,d,config,reviews,summaries,False,True)
        accepted=self.ns['review_state'](r,d,config,reviews,summaries,True,True,pending['assessment_binding'])
        self.assertTrue(accepted['released_for_phase6'])
        for final_binding in [None,'obsolete-assessment']:
            self.assertFalse(self.ns['review_state'](r,d,config,reviews,summaries,True,True,final_binding)['released_for_phase6'])
        blocked=self.ns['review_state'](r,d,config,reviews,summaries,True,False,state['assessment_binding'])
        self.assertFalse(blocked['released_for_phase6'])
        d['descriptions'].loc[0,'TEXT']+=' Changed.'
        stale=self.ns['review_state'](r,d,config,reviews,summaries,True,True,state['assessment_binding'])
        self.assertFalse(stale['released_for_phase6']);self.assertEqual(stale['reviews'].iloc[0].STATUS,'stale')

    def test_final_assessment_binds_review_authorship_and_scientific_summaries(self):
        r=self.classify();d=self.describe();config={'version':'fixture'}
        first=self.ns['review_state'](r,d,config,[],{},False,True)
        reviews=[dict(EVENT_ID='event-0001',REVIEW_BINDING=first['reviews'].iloc[0].REVIEW_BINDING,
            STATUS='confirmed',NOTES='Independently reviewed invented evidence.',REVIEWER='invented researcher')]
        summaries={k:'Invented scientific interpretation.' for k in self.ns['review_topics']()}
        binding=self.ns['review_state'](r,d,config,reviews,summaries,False,True)['assessment_binding']
        for field in ['NOTES','REVIEWER']:
            changed=copy.deepcopy(reviews);changed[0][field]+=' changed'
            self.assertFalse(self.ns['review_state'](r,d,config,changed,summaries,True,True,binding)['released_for_phase6'])
        changed=dict(summaries);changed['codebook_conformity']='Changed scientific conclusion.'
        self.assertFalse(self.ns['review_state'](r,d,config,reviews,changed,True,True,binding)['released_for_phase6'])

    def test_value_only_anchor_uses_count_average_at_same_windows(self):
        e=invented_event(6,'1200');e['events']['ANCHOR_DETECTION_ID']='money-0001'
        self.assertEqual(self.classify(e)['assignments'].iloc[0].LOGICAL_LABELS,'VAL_UP')

    def test_inclusive_magnitude_boundaries_and_absolute_only_branches(self):
        at_boundary=self.classify(invented_event(9,'900'))
        self.assertEqual(at_boundary['type_outcomes'].set_index('TYPE_ID').loc['ACT_UP','OUTCOME'],'criteria_met')
        self.assertEqual(self.classify(invented_event(8,'800'))['type_outcomes'].set_index('TYPE_ID').loc['ACT_UP','OUTCOME'],'criteria_not_met')
        for reference_total in [D('6'),D('0'),D('-600')]:
            e=invented_event();c=e['comparisons'];f=e['feature_evidence']
            with localcontext() as context:
                context.prec=50
                before=reference_total/6;average=reference_total/6
                c['REFERENCE_TOTAL']=reference_total;c['REFERENCE_AVERAGE']=average
                money=c.METRIC.eq('TOTALORDERNETVALUE');c.loc[money,'REFERENCE_MEAN']=before
                c.loc[money,'ABSOLUTE_CHANGE']=D(200)-before;c.loc[money,'RELATIVE_CHANGE']=None
                fm=f.METRIC.eq('TOTALORDERNETVALUE');f.loc[fm,'REFERENCE_VALUE']=before;f.loc[fm,'ABSOLUTE_CHANGE']=D(200)-before
                f.loc[fm,'RELATIVE_CHANGE']=None;f.loc[fm,'RELATIVE_STATUS']='unavailable_or_small_nonpositive_reference'
                fa=f.METRIC.eq('AVGORDERNETVALUE');f.loc[fa,'REFERENCE_VALUE']=average;f.loc[fa,'ABSOLUTE_CHANGE']=D(100)-average
                f.loc[fa,'RELATIVE_CHANGE']=(D(100)-average)/average if average>=1 else None
                f.loc[fa,'RELATIVE_STATUS']='defined' if average>=1 else 'unavailable_or_small_nonpositive_reference'
            got=self.classify(e);traces=got['rule_conditions'].query("TYPE_ID == 'VAL_UP' and CONDITION_ID == 'relative_magnitude'")
            self.assertEqual(got['type_outcomes'].set_index('TYPE_ID').loc['VAL_UP','OUTCOME'],'criteria_met')
            self.assertEqual(traces.iloc[0].BRANCH,'absolute_only');self.assertEqual(traces.iloc[0].CONDITION_RESULT,'not_evaluated')

    def test_other_event_detection_does_not_qualify_this_event(self):
        e=invented_event();e['events']['ANCHOR_DETECTION_ID']='money-0001'
        e['feature_evidence'].loc[e['feature_evidence'].METRIC.eq('ORDERCOUNT'),'ANCHOR_STATUS']='detected_other_event'
        e['event_links']=e['event_links'].query("DETECTION_ID != 'count-0001'")
        got=self.classify(e)
        self.assertEqual(got['assignments'].iloc[0].LOGICAL_LABELS,'VAL_UP')

    def test_missing_amount_keeps_count_but_withholds_money(self):
        e=invented_event();c=e['comparisons'];f=e['feature_evidence']
        c['REFERENCE_TOTAL']=None;c['REFERENCE_AVERAGE']=None
        money=c.METRIC.eq('TOTALORDERNETVALUE')
        for field in ['REFERENCE_MEAN','REFERENCE_AAD','REFERENCE_ABSOLUTE_DEVIATION_NUMERATOR','ABSOLUTE_CHANGE','RELATIVE_CHANGE']:c.loc[money,field]=None
        for field in ['EVIDENCE_MET','VARIABILITY_MET','MAGNITUDE_MET']:c.loc[money,field]=False
        c.loc[money,'STATUS']='unassessable';c.loc[money,'REASON']='incomplete_coverage_or_required_measure'
        unavailable=f.METRIC.ne('ORDERCOUNT')
        for field in ['REFERENCE_VALUE','ABSOLUTE_CHANGE','RELATIVE_CHANGE']:f.loc[unavailable,field]=None
        f.loc[unavailable,'RELATIVE_STATUS']='unavailable_or_small_nonpositive_reference'
        f.loc[f.METRIC.eq('TOTALORDERNETVALUE'),'ANCHOR_STATUS']='unassessable'
        e['event_links']=e['event_links'].query("DETECTION_ID != 'money-0001'")
        got=self.classify(e)['type_outcomes'].set_index('TYPE_ID')
        self.assertEqual(got.loc['ACT_UP','OUTCOME'],'criteria_met');self.assertEqual(got.loc['VAL_UP','OUTCOME'],'indeterminate')

    def test_anchor_mismatch_zero_average_and_negative_aad_are_errors(self):
        e=invented_event();e['events'].loc[0,'BOUNDARY']+=pd.DateOffset(months=1)
        with self.assertRaises(ValueError):self.classify(e)
        e=invented_event(0,'0');e['comparisons']['COMPARISON_AVERAGE']=D(99)
        e['feature_evidence'].loc[e['feature_evidence'].METRIC.eq('AVGORDERNETVALUE'),'COMPARISON_VALUE']=D(99)
        with self.assertRaises(ValueError):self.classify(e)
        for numerator in [D(-1),D('NaN')]:
            e=invented_event();e['comparisons'].loc[0,'REFERENCE_ABSOLUTE_DEVIATION_NUMERATOR']=numerator
            with self.assertRaises(ValueError):self.classify(e)

    def test_case_review_and_followup_restrictions_reach_text_and_evidence(self):
        e=invented_event();e['cases']=pd.DataFrame([dict(CASE_ID='case',EVENT_ID='event-0001',CUSTOMER_ID='0001',REVIEW_STATUS='ambiguous',REVIEW_NOTES='Invented bounded temporal concern.')])
        mask=e['feature_evidence'].METRIC.eq('ORDERCOUNT');f=e['feature_evidence']
        f.loc[mask,'FOLLOWUP_STATUS']='supported_in_followup_window';f.loc[mask,'FOLLOWUP_MONTHS']=3
        f.loc[mask,'FOLLOWUP_VALUE']=D(2);f.loc[mask,'FOLLOWUP_B_ORDERS']=1
        f.loc[mask,'FOLLOWUP_QUALITY_RESTRICTION']='Invented follow-up restriction'
        b=self.describe(e);text=b['descriptions'].iloc[0].TEXT
        self.assertIn('ambiguous',text);self.assertIn('B-status',text);self.assertIn('follow-up restriction',text)
        self.assertIn('FOLLOWUP_START',b['description_evidence'])

    def test_single_order_value_evidence_is_described_without_causal_interpretation(self):
        text=self.describe(invented_event(1,'1200'))['descriptions'].iloc[0].TEXT
        self.assertIn('one eligible order',text)
        self.assertNotIn('1 orders',text)
        self.assertNotIn('customer prefers',text)

    def test_supported_followup_requires_complete_disjoint_member_evidence(self):
        e=invented_event();f=e['feature_evidence'];mask=f.METRIC.eq('ORDERCOUNT')
        f.loc[mask,'FOLLOWUP_STATUS']='supported_in_followup_window'
        # Value is still absent and only zero follow-up months are declared.
        with self.assertRaises(ValueError):self.classify(e)

    def test_operational_source_binding_ignores_review_inputs_only(self):
        self.assertTrue('operational_fingerprint' in self.ns,'Operational source binding missing')
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'source.ipynb';p.write_text(NOTEBOOK.read_text());initial=self.ns['operational_fingerprint'](p)
            n=json.loads(p.read_text())
            cell=next(c for c in n['cells'] if c['cell_type']=='code' and 'EVENT_REVIEWS = []' in ''.join(c['source']))
            cell['source']=[''.join(cell['source']).replace('EVENT_REVIEWS = []',"EVENT_REVIEWS = [{'note':'changed'}]")]
            p.write_text(json.dumps(n));self.assertEqual(self.ns['operational_fingerprint'](p),initial)
            cell=next(c for c in n['cells'] if c['cell_type']=='code' and 'TECHNICAL_OK = bool' in ''.join(c['source']))
            cell['source']=[''.join(cell['source']).replace('TECHNICAL_OK = bool','TECHNICAL_OK = False and bool')]
            p.write_text(json.dumps(n));self.assertNotEqual(self.ns['operational_fingerprint'](p),initial)

    def test_reference_description_keeps_its_declared_partition(self):
        e=invented_event();b=self.ns['describe_events'](self.classify(e),e,{'evidence_partition':'controlled_reference'},self.ns['description_policy']())
        self.assertEqual(b['description_records'].iloc[0].EVIDENCE_PARTITION,'controlled_reference')

    def test_decimal_measurement_contract_rejects_float_values(self):
        e=invented_event();e['comparisons'].loc[0,'REFERENCE_MEAN']=1.0
        e['feature_evidence'].loc[0,'REFERENCE_VALUE']=1.0
        with self.assertRaises((ValueError,TypeError)):self.classify(e)

    def test_description_evidence_minimum_comes_from_executed_conditions(self):
        self.spec['configuration']['reference_orders_money']=8
        e=invented_event();m=e['comparisons'].METRIC.eq('TOTALORDERNETVALUE')
        e['comparisons'].loc[m,'EVIDENCE_MET']=False;e['comparisons'].loc[m,'STATUS']='unassessable'
        e['comparisons'].loc[m,'REASON']='insufficient_reference_orders'
        e['feature_evidence'].loc[e['feature_evidence'].METRIC.eq('TOTALORDERNETVALUE'),'ANCHOR_STATUS']='unassessable'
        e['event_links']=e['event_links'].query("DETECTION_ID != 'money-0001'")
        self.assertIn('8 are required',self.describe(e)['descriptions'].iloc[0].TEXT)

    def test_summary_plot_handles_empty_and_multilabel_inputs(self):
        import matplotlib.pyplot as plt
        for evidence in [invented_event(),{k:v.iloc[:0] for k,v in invented_event().items()}]:
            figure=self.ns['plot_assignment_summary'](self.classify(evidence))
            self.assertEqual(len(figure.axes),2);plt.close(figure)

    def test_export_preserves_exact_values_logical_booleans_and_empty_tables(self):
        self.assertTrue('phase5_schema' in self.ns,'Phase 5 schemas missing')
        frame=pd.DataFrame(dict(CUSTOMER_ID=['0001','0002'],DIRECT_MATCH=[True,False],REFERENCE_ORDERS=[1,None],REFERENCE_VALUE=[D('1E+60'),D('1E-50')]))
        with tempfile.TemporaryDirectory() as tmp:
            stem=Path(tmp)/'typed';schema=self.ns['phase5_schema'](frame,self.p4)
            self.p4['export_typed'](frame,stem,schema);got=self.p4['read_typed'](stem)
            self.assertEqual(got.CUSTOMER_ID.iloc[0],'0001');self.assertEqual(got.REFERENCE_VALUE.iloc[1],D('1E-50'))
            self.assertEqual(str(schema.field('DIRECT_MATCH').type),'bool')
            empty=self.classify({k:v.iloc[:0] for k,v in invented_event().items()})['type_outcomes']
            self.p4['export_typed'](empty,Path(tmp)/'empty',self.ns['phase5_schema'](empty,self.p4))
            self.assertTrue(self.p4['read_typed'](Path(tmp)/'empty').empty)

    def invented_released_taxonomy(self,root):
        """Use existing invented-publication builder, never repository datasets."""
        harness=phase4_tests.Phase4Contracts();harness.ns=self.p4;harness.p3=self.p3;harness.setUp()
        data,out=harness.invented_publication(root)
        loaded=self.p4['load_phase4_inputs'](data,out,'p3');evidence=loaded['tables']
        selected=self.p4['select_development_cases'](evidence['cases'],evidence['events'],[])
        book=self.p4['make_codebook'](loaded['specification']);version='invented-taxonomy-v1'
        book_hash=self.p4['codebook_fingerprint'](book,loaded['specification'],version)
        bound=self.p4['case_bindings'](selected,'fixture-code-and-library','fixture-evidence')
        reviews=[dict(CASE_ID=r.CASE_ID,REVIEW_BINDING=r.REVIEW_BINDING,STATUS='confirmed',NOTES='Invented reviewed case.',REVIEWER='invented researcher') for r in bound.itertuples()]
        cases,history=self.p4['reconcile_reviews'](bound,reviews)
        source=root/'src/notebooks/004_C_phase_notebook.ipynb';source.parent.mkdir(parents=True,exist_ok=True)
        source.write_text(phase4_tests.NOTEBOOK.read_text())
        revisions=self.p4['revision_table']([]);library=self.p4['library_fingerprint'](source)
        binding=self.p4['assessment_binding'](cases,book_hash,library,revisions)
        probes=self.p4['development_probes'](cases,book,evidence)
        tables=dict(codebook=book,parameters=self.p4['parameter_table'](loaded['specification']),relationships=self.p4['type_relationships'](book),
            cases=cases,review_history=history,case_probes=probes,combinations=self.p4['combination_review'](probes,book),
            type_examples=self.p4['type_examples'](probes,cases),analyst_case_reviews=pd.DataFrame(columns=['CASE_ID']),
            decisions=self.p4['decision_record'](),revisions=revisions,iterations=pd.DataFrame(columns=['ITERATION_ID']),
            scope_restrictions=self.p4['scope_restrictions']())
        summaries={k:'Invented substantive review.' for k in ['purpose_and_scope','interpretive_value_and_type_boundaries',
            'evidence_and_counterexamples','combinations_conflicts_and_uncovered_cases','revision_reassessment_no_unresolved_contradictions','phase5_readiness_and_restrictions']}
        record=dict(run_id='invented-p4',phase3_run_id='p3',codebook_version=version,codebook_hash=book_hash,
            source_notebook='src/notebooks/004_C_phase_notebook.ipynb',source_notebook_sha256=self.p4['source_fingerprint'](source),library_hash=library,
            assessment_binding=binding,detection_specification=loaded['specification'],input_files=loaded['input_files'],
            review_confirmed=True,final_review_supported=True,technical_verified=True,final_review_summaries=summaries,calibration_tasks=[])
        self.p4['publish_phase4'](data,out,tables,{},record,'Invented report')
        return data,out,{k:record[k] for k in ['run_id','phase3_run_id','codebook_version','codebook_hash']}

    def test_invented_release_load_and_changed_source_fail_closed(self):
        self.assertTrue('load_phase5_inputs' in self.ns,'Input loader missing')
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);data,out,expected=self.invented_released_taxonomy(root)
            got=self.ns['load_phase5_inputs'](data,out,expected)
            self.assertEqual(got['phase4_record']['run_id'],'invented-p4')
            self.assertEqual(set(got['evidence']['events'].CUSTOMER_ID),{'0001'})
            source=root/'src/notebooks/004_C_phase_notebook.ipynb'
            source.write_text(source.read_text().replace('Bounded development aid','Changed development aid'))
            with self.assertRaises(ValueError):self.ns['load_phase5_inputs'](data,out,expected)

    def test_phase5_publication_is_typed_manifest_bound_and_does_not_self_release(self):
        self.assertTrue('publish_phase5' in self.ns,'Publication missing')
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);data=root/'data/data-example';out=root/'outputs/exports'
            source=root/'src/notebooks/005_C_phase_notebook.ipynb';source.parent.mkdir(parents=True);source.write_text(NOTEBOOK.read_text())
            results=self.classify();descriptions=self.describe();tables={**results,**descriptions}
            record=dict(run_id='invented-p5',codebook_version='fixture',source_notebook='src/notebooks/005_C_phase_notebook.ipynb',
                source_notebook_sha256=self.ns['authored_fingerprint'](source),library_hash='fixture',input_files=[],method={'fixture':True},
                method_hash='fixture',phase_complete=False,released_for_phase6=False,assessment_binding='fixture',method_status='pending_researcher_review',
                report_prefix='outputs/exports/phase5/current/',review_summaries={})
            path,published=self.ns['publish_phase5'](data,out,tables,record,self.p4,source)
            self.p4['verify_manifest'](path)
            self.assertFalse(published['released_for_phase6'])
            self.assertEqual(self.p4['read_typed'](path/'tables/type_outcomes').CUSTOMER_ID.iloc[0],'0001')
            self.assertEqual(len(self.p4['read_typed'](path/'tables/description_evidence')),3)
            self.assertEqual(json.loads((path/'phase6_handoff.json').read_text())['evaluation_status'],'not_independently_evaluated')
            before=(path/'run_record.json').read_bytes()
            source.write_text(source.read_text().replace('Exact cross multiplication','Altered cross multiplication'))
            with self.assertRaises(ValueError):self.ns['publish_phase5'](data,out,tables,record,self.p4,source)
            self.assertEqual((path/'run_record.json').read_bytes(),before)


if __name__=='__main__':unittest.main()
