# Phase 6 - final

Final assessment publication; consult actual completion checklist

Method and protocol are frozen. Completion is derived from the exact final release and all seven reviewed criteria.

## Completion and evidence scope

Phase complete: **True**.

Controlled detection evidence, held-out example histories, rule conformity and description quality answer different claims. A second independent human review and a user study are absent.

The researcher reviewed the released AI-assisted final assessment.

| Criterion | Supported | Reviewed and supported |
| --- | --- | --- |
| core_assessments | True | True |
| counts_denominators_references | True | True |
| taxonomy_distinct_from_conformity | True | True |
| description_distinct_from_usefulness | True | True |
| workflow_and_sensitivities | True | True |
| revisions_distinguishable | True | True |
| research_questions_answered | True | True |

## Findings, decisions and limits

### core_assessments

Die geplanten Komponenten wurden mit der verfügbaren Evidenz untersucht: 5400 kontrollierte Historien, zwölf zurückgehaltene Kunden, ein isolierter Referenzfall, fünf Beschreibungen und die vorab festgelegten Sensitivitäten. Die Breite einer unabhängigen positiven Taxonomie- und Zuordnungsvalidierung ist mit der initial versiegelten Referenz nicht erreichbar: Alle fünf Typurteile des einzigen Referenzereignisses sind bestimmbar negativ. Konsequenz: keine Schätzung positiver Typgenauigkeit oder repräsentativer Taxonomieabdeckung; Befunde hierzu bleiben eingeschränkt bzw. nicht entscheidbar. Vier offengelegte automatische Ereignisse und Development-Fälle werden nicht nachträglich zu unabhängigen positiven Referenzen erklärt. Zusätzliche unabhängige positive Referenzen wären zukünftige Arbeit; es werden keine Labels erzwungen und keine primären Einstellungen nachkalibriert.

Evidence: outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/controlled_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_types.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/taxonomy_review.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/description_summary.csv; docs/framework/fuucce_framework.md sections 6.3 and 6.5

### counts_denominators_references

Kontrolliert: 27 Konfigurationen mal 200 Realisationen, keine Verarbeitungsfehler; primär ±2 Monate, ergänzend ±1/±3. Szenarienspezifische Nenner, undefinierte Quotienten und Monte-Carlo-Streuung bleiben getrennt. Beobachtete Historien: zwölf Kunden, 288 Kundenmonate, ein manuell festgelegtes Referenzereignis, vier automatische Ereignisse bei zwei Kunden. Isolierte Zuordnung: Exact Match 1/1 für die leere positive Typenmenge; pro Typ ein bestimmbares negatives Urteil, null Referenzpositive, Precision/Recall jeweils undefiniert. Ein nicht zugewiesener Referenzfall von einem ist ein erklärter Kriterien-Nichttreffer. Beschreibung: fünf Texte, 89 bewertete faktische Claims; 19/35 Textitems und 14/20 Evidenzitems vollständig erfüllt. Überlappende Fenster, Maße und Ereignisse sind abhängig; diese Zählungen sind keine unabhängigen Stichproben oder Prävalenzen.

Evidence: outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_types.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/description_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/controlled_summary.csv; outputs/exports/phase6/analysis/20261218T221414272672Z-e739d65a/benchmark_interpretation.md

### taxonomy_distinct_from_conformity

Die fünf festen Typen unterscheiden gerichtete Aktivitäts- und Nettoauftragswertänderungen; ACT_ZERO ist der auftragsfreie ACT_DOWN-Untertyp. Development-Belege stützen die Konstruktion, bestätigen aber keine unabhängige Validität. Im zurückgehaltenen isolierten Referenzfall ist eine dreimonatige Unterbrechung im festen Sechsmonatsvergleich für keinen Typ qualifizierend. Das ist eine dokumentierte Reichweitengrenze der Aggregation und Signifikanzkriterien, kein alleiniger Nachweis einer konzeptionellen Lücke. Die vier automatischen Ereignisse zeigen ausführbare Einzel-/Kombinationszuordnungen, aber keine unabhängige positive Referenzbestätigung. Trennschärfe, Kombinationen und Hierarchie sind anhand des einen negativen Referenzfalls nicht abschließend empirisch beurteilbar.

Evidence: outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/taxonomy_review.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/reference_measurements.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_assignments.csv; data/data-example/processed/phase5_classification/current/phase6_handoff.json

### description_distinct_from_usefulness

Alle 89 geprüften faktischen Claims in fünf Beschreibungen sind quellengestützt korrekt; dies ergibt 89/89 für faktische Korrektheit des Textes. Vollständigkeit bleibt begrenzt: 19/35 erforderliche Textitems (54,3 %) und 14/20 Evidenzitems (70,0 %); insgesamt 33 vollständig, 21 teilweise und eines fehlend. Teilweise erfüllte Items erhalten keine binäre Gutschrift. Es fehlen insbesondere konkretere quantitative Begründungen und relevante Grenzen; der Referenzkurztext vermittelt die Vorher-/Nachher-Werte nicht vollständig. Verknüpfte Evidenz ist von kommuniziertem Textinhalt zu unterscheiden. Projektbezogene Prüfung, keine originale FineSurE-Implementierung, keine Nutzendenstudie und kein Nachweis von Verständlichkeit oder praktischem Nutzen.

Evidence: outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/description_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/claims.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/required_items.csv; outputs/exports/phase6/analysis/20261218T225909381091Z-df807bc2/description_review.md

### workflow_and_sensitivities

Der vollständige Workflow wurde für zwölf Kunden ausgeführt. Die manuell beobachtete Unterbrechung wird nicht erkannt; sie erfüllt im gewählten 6+6-Vergleich die festgelegten Typkriterien nicht. Die vier zusätzlichen automatischen Ereignisse sind mangels vollständiger unabhängiger Referenz keine belegten Fehlalarme. Vier Workflowbewertungen bleiben deshalb unsicher; eine dokumentiert eine Beschreibungslücke am Referenzfall. B-Ausschluss entfernt drei Aufträge in drei Kundenmonaten; monatliche Profile und einzelne Fensterwerte ändern sich, während die abschließenden Fensterstatus und Evidenz-Gates, vier konsolidierte Ereignisse, ihre Mitgliedschaften, Typen, Ereignisbelege und Texte gleich bleiben. Betroffene B-Kunden haben in keiner Variante ein erkanntes Ereignis. Dies ist ein lokaler Befund mit drei ausgeschlossenen Aufträgen, keine allgemeine Robustheitsgarantie und keine Klärung der B-Betragssemantik. Matching ±1/±3 verändert nur die kontrollierte Bewertung, nicht die Erkennung; primäre Einstellungen bleiben unverändert.

Evidence: outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/workflow_reviews.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/workflow_reference_correspondence.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/b_excluded_orders.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/b_profiles.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/b_pipeline_comparisons.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/sensitivity_correspondence.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/sensitivity_membership.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/controlled_summary.csv

### revisions_distinguishable

Ursprüngliche Publikationen, Referenzformulare und Siegel bleiben erhalten; nachträgliche technische Korrekturen und die Reviewer-Richtigstellung sind separat dokumentiert. Die Exact-Match-Korrektur ersetzt fehlende skalare Labelwerte durch leere Mengen, ohne positive Referenzen oder fehlgeschlagene Fälle zu begünstigen; die ursprüngliche falsche Kennzahl bleibt historisch erhalten, die korrigierte 1/1-Kennzahl wurde vom Forschenden neu ausgeführt. Die B-Eingangskorrektur normalisiert nur Integer-Skalare einer Kopie. Ein eng gebundener vollständiger Quellrekonstruktionsnachweis erhält bestehende Evidenzidentitäten; aktuelle Publikationen binden den tatsächlichen neuen Quellhash. Es handelt sich nicht um unabhängige Neureplikation oder Ergebnisverbesserung durch Taxonomie-/Schwellenanpassung. Die Evaluation wurde KI-gestützt vorbereitet und vom Forschenden umfassend durchgesehen; der Forschende kennt und entwickelte die Methodik, ein davon unabhängiger menschlicher Zweitreview fehlt.

Evidence: docs/superpowers/plans/2026-12-18-phase6-decimal-repair.json; docs/superpowers/plans/2026-12-18-phase6-benchmark-count-repair.json; docs/superpowers/plans/2026-12-18-phase6-exact-match-repair.json; docs/superpowers/plans/2026-12-19-phase6-native-count-repair.json; outputs/exports/phase6/runs/20261214T115412269435Z-311143fe/editorial_correction_record.json; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/run_record.json

## Research-question assessment

### MAIN

What types of significant changes in purchasing behavior among B2B wholesale customers can be automatically identified, classified, and described in an explainable manner based on ERP order data?

Das entwickelte Verfahren kann anhand monatlicher ERP-Auftragsprofile gerichtete Änderungen der Bestellaktivität (ACT_UP/ACT_DOWN), des erfassten Nettoauftragswerts (VAL_UP/VAL_DOWN) sowie ein ganzes auftragsfreies Vergleichsfenster (ACT_ZERO als ACT_DOWN-Untertyp) regelbasiert erkennen, zuordnen und anhand tatsächlicher Fenster-/Maß-/Regelbelege beschreiben. Kombinationen der beiden Kerndimensionen sind vorgesehen. Die empirische Leistungsfähigkeit ist jedoch bedingungsabhängig: Kontrollierte Erkennung schwankt deutlich zwischen Szenarien; die zurückgehaltenen Historien liefern vier automatisch zugewiesene Ereignisse, aber nur einen unabhängig vorab beurteilten, vollständig negativen Typenreferenzfall. Beschreibungen sind in den 89 geprüften faktischen Claims korrekt, erfüllen jedoch nur 19/35 erforderliche Text- und 14/20 Evidenzitems vollständig. Damit ist die implementierte und nachvollziehbare Durchführung belegt, eine allgemein zuverlässige Erkennung oder unabhängige Bestätigung sämtlicher positiver Typen und ihres praktischen Nutzens hingegen nicht.

**Evidence:** outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/controlled_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_assignments.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_types.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/description_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/taxonomy_review.csv

**Limitations:** 24 Monate Beispielhistorien eines Unternehmenskontexts; zwölf ausgewählte Kunden und eine kleine initiale Referenzbasis; empirisch nur EUR, monetäre Beispielwerte randomisiert; unbekannte B-Betragssemantik; mathematisch abhängige Maße sowie überlappende Fenster/Ereignisse; KI-Unterstützung und methodenkundiger alleiniger menschlicher Reviewer. Keine Nutzendenstudie. Die drei Maße liefern keine unabhängige Bestätigung; AVGORDERNETVALUE bleibt beschreibend. B-Ausschluss erhält hier alle vier Ereignisresultate, betrifft aber nur drei Aufträge.

**Unsupported claims:** Keine generelle oder unternehmensübergreifende Zuverlässigkeit; keine unabhängige Validierung aller fünf positiven Typen; keine kausalen Kundenmotive, realisierten Umsätze, Gewinn-/Churnaussagen, statistische Signifikanz oder nachgewiesene Nutzbarkeit.

### SQ1

To what extent can purchasing behaviour changes be detected through time-window-based comparisons of customer profiles derived from ERP data, according to the defined significance criteria?

Die festen angrenzenden Sechsmonatsfenster erkennen ausgewählte Veränderungen unter ausreichender Beobachtung und Evidenz, decken aber nicht jede Abweichung ab. Über 27 kontrollierte Konfigurationen mit je 200 Realisationen treten keine Verarbeitungsfehler auf. Bei primär ±2 Monaten reicht der Recall abrupter Konfigurationen von 22,5 bis 75,5 %, schwacher Änderungen von 19,5 bis 29,5 %; das spärliche Änderungsszenario erreicht 3,0 %. Gewöhnliche Nullkontrollen S01–S04 erzeugen 328 Alarme in 1600 beobachteten Historienjahren (0,205/Jahr); Einzelauftrags- und Saisonstress bleiben getrennt. Kurze temporäre Zustände, nahe Änderungen, fehlende Evidenz und nicht vollständig beobachtbare Randlagen begrenzen die Erfassung. Die Matching-Sensitivität liefert für ±1/±2/±3 insgesamt 1409/1806/2180 Treffer bei identischen erkannten Ereignissen; das ist eine Bewertungsänderung. In den realen Beispielhistorien erlaubt die unvollständige Referenz keine umfassende Erkennungsgenauigkeit.

**Evidence:** outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/controlled_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/workflow_reference_correspondence.csv; outputs/exports/phase6/analysis/20261218T221414272672Z-e739d65a/benchmark_interpretation.md

**Limitations:** Szenariomix und EUR-Generator erlauben keine universelle Accuracy. MCSE beschreibt Simulationsstreuung unter dem jeweiligen Szenario, keine Kundenpopulationsunsicherheit. Das allmähliche Szenario nutzt ein sechsmonatiges Referenzintervall; sein Recall 83,5 % ist nicht direkt mit punktuellen Referenzen vergleichbar. Die Randfälle liegen außerhalb vollständig beobachtbarer 6+6-Vergleiche. Überlappende Fenster sind abhängig.

**Unsupported claims:** Keine allgemeine Vollständigkeit oder statistische Signifikanz; kein tatsächlicher Fehlalarmnachweis für die vier zusätzlichen realen Detektionen; keine Gleichsetzung ausbleibender Erkennung mit unverändertem Verhalten.

### SQ2

Which interpretable change types can be developed from the examined behavioural patterns and conceptual and domain-informed reasoning, and which characteristics distinguish these types and support their combination?

Die Taxonomie trennt gerichtete Aktivitäts- und Nettoauftragswertänderungen und erlaubt gleichzeitige dimensionsübergreifende Typen. ACT_ZERO präzisiert den Aktivitätsrückgang durch ein ganzes auftragsfreies Vergleichsfenster; Durchschnittswerte ergänzen die Beschreibung. Diese Unterscheidungen sind definiert und an Development-Fällen konstruiert. Die zurückgehaltene Referenz zeigt als Gegenbeispiel eine dreimonatige Unterbrechung mit Wiederaufnahme: Über das feste Vergleichshalbjahr bleiben drei Aufträge, der Aktivitätsrückgang übersteigt die doppelte AAD nicht strikt, und der Wert-Rückgang erreicht die Variabilitätsbedingung nicht. Kein Typ qualifiziert. Das dokumentiert eine Reichweitengrenze der festen Aggregation und Signifikanzoperationalisierung. Die vier automatischen Ereignisse illustrieren Einzeltypen und ACT_UP mit VAL_UP, bestätigen deren unabhängige Angemessenheit jedoch nicht.

**Evidence:** outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/taxonomy_review.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/reference_measurements.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/reference_type_outcomes.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_assignments.csv; data/data-example/processed/phase5_classification/current/phase6_handoff.json

**Limitations:** Nur ein bestimmbar negativer isolierter Referenzfall und keine unabhängig vorab gelabelten positiven Typen. Kombinationen, Hierarchie und Unterscheidbarkeit sind dadurch nicht umfassend empirisch geprüft. Der Forschende ist zugleich Methodenentwickler; automatische Zuordnungen sind keine unabhängige Taxonomievalidierung.

**Unsupported claims:** Keine vollständige Taxonomievalidität, repräsentative Typverteilung oder allein aus diesem Nichttreffer nachgewiesene konzeptionelle Lücke; keine nachträgliche Umdeutung der Unterbrechung zu ACT_ZERO.

### SQ3

How reliably can detected change events be assigned to the developed types using documented rules, and which cases remain ambiguous or unassigned?

Im isolierten Vergleich des direkt vorgegebenen manuellen Referenzereignisses stimmen automatische und manuelle positive Typenmengen exakt überein: beide sind leer, Exact Match daher 1/1. Für jeden der fünf Typen liegt genau ein bestimmbar negatives Referenzurteil vor; TP, FP und FN sind jeweils null, Referenzpositive null, typspezifische Precision und Recall undefiniert. Der Fall bleibt mit begründet nicht erfüllten Kriterien unzugewiesen (1/1); es liegen dort weder Mehrdeutigkeit noch technischer Fehler vor. Im automatischen Workflow werden vier Ereignisse ohne Konflikt zugewiesen, eines mit partieller Beurteilbarkeit der anderen Dimension. Diese Ausführung ist dokumentiert, positive unabhängige Zuordnungszuverlässigkeit bleibt mangels positiver Referenzen offen.

**Evidence:** outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_types.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/reference_rule_conditions.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_assignments.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_type_outcomes.csv

**Limitations:** Ein einzelner leerer Referenzsatz kann keine positive Sensitivität/Präzision, Klassenunterscheidung oder allgemeine Genauigkeit belegen. Die vier offengelegten automatischen Ereignisse sind keine unabhängig gebildeten Referenzlabels. Technische Vertragstests und Development-Konformität ersetzen diese Evidenz nicht.

**Unsupported claims:** Keine Interpretation von 1/1 als allgemeine 100-%-Accuracy, keine Nullwerte für undefinierte positive Typmetriken und keine erzwungene Zuordnung bei fehlenden Kriterien oder unzureichender Evidenz.

### SQ4

To what extent do the generated descriptions represent the detected changes and the rationale for their type assignments accurately, completely and in a manner traceable to the underlying data?

Die fünf bewerteten Beschreibungen enthalten 89 als korrekt quellengestützt bewertete faktische Claims, darunter 28 numerische; die faktische Textkorrektheit beträgt 89/89. Es wurden keine falschen Werte/Einheiten oder unbelegten kausalen bzw. dauerhaften Aussagen festgestellt. Vollständigkeit ist deutlich geringer: 19 von 35 erforderlichen Textitems (54,3 %) und 14 von 20 Evidenzitems (70,0 %) sind vollständig erfüllt. Zusammen bleiben 21 Items teilweise und eines unerfüllt. Tatsächliche Maßfenster und verknüpfte Drei-Maß-Werte sind nachvollziehbar, aber quantitative Kriterienbegründungen und relevante Einschränkungen werden teilweise nicht vollständig kommuniziert. Besonders der negative Referenzkurztext enthält keine vollständige quantitative Vorher-/Nachher-Erklärung. Faktische Korrektheit koexistiert daher mit relevanten Auslassungen.

**Evidence:** outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/description_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/claims.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/required_items.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_description_evidence.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/reference_description_records.csv; outputs/exports/phase6/analysis/20261218T225909381091Z-df807bc2/description_review.md

**Limitations:** Projektbezogene atomare Claim- und binäre Itemprüfung unter vorgegebener Rundung; fünf Texte, kleine und abhängige Fallbasis, methodenkundiger menschlicher Review mit KI-Unterstützung. Evidenzschicht und Textschicht sind unterschiedliche Nenner, nicht zwei unabhängige faktische Korrektheitsscores. Beim Referenz-Description-Record fehlt eine direkte Codebook-Version-/Hashangabe; die globale eingefrorene Kette ist vorhanden, die lokale Vollständigkeit wurde konservativ bewertet.

**Unsupported claims:** Keine nachgewiesene Verständlichkeit, Nützlichkeit oder Akzeptanz im Vertrieb; keine originale FineSurE-Evaluation, keine unabhängige intersubjektive Übereinstimmung und keine aus 89 korrekten Claims abgeleitete vollständige Erklärung.

## Final artifacts and retention

[Final handoff](outputs/exports/phase6/current/phase6_handoff.json) links the protocol, controlled results, real-case assessment, workflow/sensitivity results, answers, exact final release and integrity inventory. Paths inside that handoff are relative to its publication directory.

[Evidence index](outputs/exports/phase6/README.md) records the retained benchmark, staged publications, original sealed reviews and correction chain. Keep those dependencies; current is only the latest replaceable publication copy. No snapshot or session handover is generated.

## Complete table inventory

- [primary_comparisons](outputs/exports/phase6/current/tables/primary_comparisons.csv): 312 rows
- [primary_events](outputs/exports/phase6/current/tables/primary_events.csv): 4 rows
- [primary_event_links](outputs/exports/phase6/current/tables/primary_event_links.csv): 8 rows
- [primary_feature_evidence](outputs/exports/phase6/current/tables/primary_feature_evidence.csv): 12 rows
- [primary_cases](outputs/exports/phase6/current/tables/primary_cases.csv): 0 rows
- [primary_type_outcomes](outputs/exports/phase6/current/tables/primary_type_outcomes.csv): 20 rows
- [primary_rule_conditions](outputs/exports/phase6/current/tables/primary_rule_conditions.csv): 324 rows
- [primary_assignments](outputs/exports/phase6/current/tables/primary_assignments.csv): 4 rows
- [reference_events](outputs/exports/phase6/current/tables/reference_events.csv): 1 rows
- [reference_comparisons](outputs/exports/phase6/current/tables/reference_comparisons.csv): 2 rows
- [reference_event_links](outputs/exports/phase6/current/tables/reference_event_links.csv): 0 rows
- [reference_feature_evidence](outputs/exports/phase6/current/tables/reference_feature_evidence.csv): 3 rows
- [reference_cases](outputs/exports/phase6/current/tables/reference_cases.csv): 0 rows
- [reference_type_outcomes](outputs/exports/phase6/current/tables/reference_type_outcomes.csv): 5 rows
- [reference_rule_conditions](outputs/exports/phase6/current/tables/reference_rule_conditions.csv): 81 rows
- [reference_assignments](outputs/exports/phase6/current/tables/reference_assignments.csv): 1 rows
- [reference_classification_exclusions](outputs/exports/phase6/current/tables/reference_classification_exclusions.csv): 0 rows
- [classification_types](outputs/exports/phase6/current/tables/classification_types.csv): 5 rows
- [classification_cases](outputs/exports/phase6/current/tables/classification_cases.csv): 1 rows
- [classification_summary](outputs/exports/phase6/current/tables/classification_summary.csv): 1 rows
- [reference_measurements](outputs/exports/phase6/current/tables/reference_measurements.csv): 2 rows
- [initial_reference_events](outputs/exports/phase6/current/tables/initial_reference_events.csv): 1 rows
- [taxonomy_review](outputs/exports/phase6/current/tables/taxonomy_review.csv): 1 rows
- [primary_description_records](outputs/exports/phase6/current/tables/primary_description_records.csv): 4 rows
- [primary_description_components](outputs/exports/phase6/current/tables/primary_description_components.csv): 26 rows
- [primary_description_evidence](outputs/exports/phase6/current/tables/primary_description_evidence.csv): 12 rows
- [primary_descriptions](outputs/exports/phase6/current/tables/primary_descriptions.csv): 4 rows
- [reference_description_records](outputs/exports/phase6/current/tables/reference_description_records.csv): 1 rows
- [reference_description_components](outputs/exports/phase6/current/tables/reference_description_components.csv): 4 rows
- [reference_description_evidence](outputs/exports/phase6/current/tables/reference_description_evidence.csv): 3 rows
- [reference_descriptions](outputs/exports/phase6/current/tables/reference_descriptions.csv): 1 rows
- [all_descriptions](outputs/exports/phase6/current/tables/all_descriptions.csv): 5 rows
- [description_descriptions](outputs/exports/phase6/current/tables/description_descriptions.csv): 10 rows
- [description_summary](outputs/exports/phase6/current/tables/description_summary.csv): 2 rows
- [claims](outputs/exports/phase6/current/tables/claims.csv): 89 rows
- [required_items](outputs/exports/phase6/current/tables/required_items.csv): 55 rows
- [workflow_reviews](outputs/exports/phase6/current/tables/workflow_reviews.csv): 5 rows
- [b_profiles](outputs/exports/phase6/current/tables/b_profiles.csv): 288 rows
- [b_quality](outputs/exports/phase6/current/tables/b_quality.csv): 288 rows
- [b_eligibility](outputs/exports/phase6/current/tables/b_eligibility.csv): 644 rows
- [b_excluded_orders](outputs/exports/phase6/current/tables/b_excluded_orders.csv): 3 rows
- [b_summary](outputs/exports/phase6/current/tables/b_summary.csv): 1 rows
- [b_pipeline_comparisons](outputs/exports/phase6/current/tables/b_pipeline_comparisons.csv): 312 rows
- [b_pipeline_events](outputs/exports/phase6/current/tables/b_pipeline_events.csv): 4 rows
- [b_pipeline_event_links](outputs/exports/phase6/current/tables/b_pipeline_event_links.csv): 8 rows
- [b_pipeline_feature_evidence](outputs/exports/phase6/current/tables/b_pipeline_feature_evidence.csv): 12 rows
- [b_pipeline_cases](outputs/exports/phase6/current/tables/b_pipeline_cases.csv): 0 rows
- [b_pipeline_type_outcomes](outputs/exports/phase6/current/tables/b_pipeline_type_outcomes.csv): 20 rows
- [b_pipeline_rule_conditions](outputs/exports/phase6/current/tables/b_pipeline_rule_conditions.csv): 324 rows
- [b_pipeline_assignments](outputs/exports/phase6/current/tables/b_pipeline_assignments.csv): 4 rows
- [b_pipeline_description_records](outputs/exports/phase6/current/tables/b_pipeline_description_records.csv): 4 rows
- [b_pipeline_description_components](outputs/exports/phase6/current/tables/b_pipeline_description_components.csv): 26 rows
- [b_pipeline_description_evidence](outputs/exports/phase6/current/tables/b_pipeline_description_evidence.csv): 12 rows
- [b_pipeline_descriptions](outputs/exports/phase6/current/tables/b_pipeline_descriptions.csv): 4 rows
- [sensitivity_correspondence](outputs/exports/phase6/current/tables/sensitivity_correspondence.csv): 4 rows
- [sensitivity_membership](outputs/exports/phase6/current/tables/sensitivity_membership.csv): 6 rows
- [workflow_reference_correspondence](outputs/exports/phase6/current/tables/workflow_reference_correspondence.csv): 5 rows
- [research_questions](outputs/exports/phase6/current/tables/research_questions.csv): 5 rows
- [controlled_summary](outputs/exports/phase6/current/tables/controlled_summary.csv): 81 rows
- [completion](outputs/exports/phase6/current/tables/completion.csv): 7 rows

Controlled and held-out findings remain separate. Initial references and later adjudication must not be overwritten.

## Figures

![classification_counts.png](outputs/exports/phase6/current/figures/classification_counts.png)
![description_item_counts.png](outputs/exports/phase6/current/figures/description_item_counts.png)
