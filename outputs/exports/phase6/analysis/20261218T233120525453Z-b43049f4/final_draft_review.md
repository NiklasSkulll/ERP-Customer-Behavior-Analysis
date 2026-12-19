# Phase 6: Abschlussentwurf und Forschungsfragenbewertung

Stand: 2026-12-19 (Europe/Berlin). Grundlage ist der vom Forschenden ausgeführte und vollständig gesichtete finale Entwurf `20261218T233120525453Z-b43049f4`.

Die folgende Synthese wurde anschließend KI-gestützt aus den verifizierten Ergebnissen formuliert. Sie ist eine neue Abschlussbewertung zur Durchsicht; die bereits abgeschlossenen menschlichen Reviews und ihre Siegel bleiben anerkannt und unverändert. Eine endgültige Bestätigung dieser neu formulierten Schlussfolgerungen wird nicht vorweggenommen.

## Ergebnisprüfung

Beide Publikationsmanifeste sowie alle 60 CSV/Parquet/Schema-Tripel sind gültig. Das vom Forschenden gespeicherte Notebook passte vor der nachfolgenden Vorbereitung der neuen Laufkonfiguration exakt zur veröffentlichten authored-source-Bindung; alle zehn Codezellen sind ohne gespeicherte Ausnahme ausgeführt. Alle vier Receipts sind gültig. Die konsolidierte kontrollierte Ergebnistabelle entspricht in allen geprüften Tabellenwerten dem verifizierten Benchmark. Es wurde keine Analyse erneut ausgeführt.

## B-Ausschluss

Drei B-Aufträge betreffen drei unterschiedliche Kundenmonate und zusammen 155342,68 EUR erfassten Nettoauftragswert. Die monatliche Vergleichsgrundlage bleibt mit 288 Zeilen für zwölf Kunden gleich. Die Nachrechnung bestätigt für jeden Monat, dass die Anzahldifferenz genau der Zahl ausgeschlossener Aufträge und die Summendifferenz genau deren erfassten Beträgen entspricht; Durchschnittswerte werden aus den verbleibenden Summen/Anzahlen berechnet. Ein auftragsfrei werdender Monat hat einen undefinierten Durchschnitt und keinen Null-Durchschnitt. Details der betroffenen Monate stehen in `verification.json`.

Die vier konsolidierten Ereignisse bleiben identisch, einschließlich Zeitpunkt, Mitgliedschaften, Labels, Beurteilbarkeit, Maß-/Regelbelegen und Texten. Einzelne Fensterwerte und untergeordnete Kriterien ändern sich bei den von B betroffenen Kunden; die abschließenden Fensterstatus und Evidenz-Gates bleiben unverändert. Insgesamt ändern sich 30 der 312 Maß-Fenstervergleichszeilen. In vier Zeilen wechselt die relative Referenzbeurteilung, in vier Zeilen die Variabilitätsbedingung von nicht erfüllt zu erfüllt; die endgültigen Nichttrefferentscheidungen bleiben bestehen. Die geänderten untergeordneten Kriterien sind in verification.json gezählt. Die B-betroffenen Kunden sind andere als die beiden Kunden mit automatischen Ereignissen. Die Befunde zeigen deshalb lokale Stabilität bei dieser konkreten geringen B-Exposition und keine allgemeine Robustheit oder geklärte ERP-Betragssemantik. Die unveränderten Ereignistexte sind keine zusätzliche unabhängige Beschreibungsevaluation.

Die Matching-Varianten ±1/±2/±3 Monate liefern über den festgelegten Szenariomix 1409/1806/2180 TP, 2334/1937/1563 FP und 3191/2794/2420 FN. Referenzen und Detektionen bleiben gleich; nur die Bewertungszuordnung ändert sich. Szenarienspezifische Resultate sind maßgeblich; die Gesamtsummen sind keine universellen Leistungswerte.

## Einordnung des vollständigen Workflows

Die eine initiale manuelle Beobachtung entspricht keiner automatischen Detektion. Im isolierten festen Fenstervergleich erfüllt sie keinen Typ; daher ist der fehlende Workflowtreffer kein nachgewiesener Zuordnungsfehler. Vier automatische Detektionen haben keine passende initiale manuelle Referenz. Mangels vollständiger Ground Truth dürfen sie nicht als vier nachgewiesene Fehlalarme bezeichnet werden. Vier Workflowreviews bleiben entsprechend unsicher. Ausführliche Evidenz stützt die ausgeführten Zuordnungen, kann aber keine fehlende unabhängige Verhaltensreferenz ersetzen. Die Beschreibungslücken bleiben eigenständige negative Befunde.

## Forschungsfragen

### MAIN

What types of significant changes in purchasing behavior among B2B wholesale customers can be automatically identified, classified, and described in an explainable manner based on ERP order data?

Das entwickelte Verfahren kann anhand monatlicher ERP-Auftragsprofile gerichtete Änderungen der Bestellaktivität (ACT_UP/ACT_DOWN), des erfassten Nettoauftragswerts (VAL_UP/VAL_DOWN) sowie ein ganzes auftragsfreies Vergleichsfenster (ACT_ZERO als ACT_DOWN-Untertyp) regelbasiert erkennen, zuordnen und anhand tatsächlicher Fenster-/Maß-/Regelbelege beschreiben. Kombinationen der beiden Kerndimensionen sind vorgesehen. Die empirische Leistungsfähigkeit ist jedoch bedingungsabhängig: Kontrollierte Erkennung schwankt deutlich zwischen Szenarien; die zurückgehaltenen Historien liefern vier automatisch zugewiesene Ereignisse, aber nur einen unabhängig vorab beurteilten, vollständig negativen Typenreferenzfall. Beschreibungen sind in den 89 geprüften faktischen Claims korrekt, erfüllen jedoch nur 19/35 erforderliche Text- und 14/20 Evidenzitems vollständig. Damit ist die implementierte und nachvollziehbare Durchführung belegt, eine allgemein zuverlässige Erkennung oder unabhängige Bestätigung sämtlicher positiver Typen und ihres praktischen Nutzens hingegen nicht.

**Evidenz:** outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/controlled_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_assignments.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_types.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/description_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/taxonomy_review.csv

**Grenzen:** 24 Monate Beispielhistorien eines Unternehmenskontexts; zwölf ausgewählte Kunden und eine kleine initiale Referenzbasis; empirisch nur EUR, monetäre Beispielwerte randomisiert; unbekannte B-Betragssemantik; mathematisch abhängige Maße sowie überlappende Fenster/Ereignisse; KI-Unterstützung und methodenkundiger alleiniger menschlicher Reviewer. Keine Nutzendenstudie. Die drei Maße liefern keine unabhängige Bestätigung; AVGORDERNETVALUE bleibt beschreibend. B-Ausschluss erhält hier alle vier Ereignisresultate, betrifft aber nur drei Aufträge.

**Nicht gestützte Aussagen:** Keine generelle oder unternehmensübergreifende Zuverlässigkeit; keine unabhängige Validierung aller fünf positiven Typen; keine kausalen Kundenmotive, realisierten Umsätze, Gewinn-/Churnaussagen, statistische Signifikanz oder nachgewiesene Nutzbarkeit.

### SQ1

To what extent can purchasing behaviour changes be detected through time-window-based comparisons of customer profiles derived from ERP data, according to the defined significance criteria?

Die festen angrenzenden Sechsmonatsfenster erkennen ausgewählte Veränderungen unter ausreichender Beobachtung und Evidenz, decken aber nicht jede Abweichung ab. Über 27 kontrollierte Konfigurationen mit je 200 Realisationen treten keine Verarbeitungsfehler auf. Bei primär ±2 Monaten reicht der Recall abrupter Konfigurationen von 22,5 bis 75,5 %, schwacher Änderungen von 19,5 bis 29,5 %; das spärliche Änderungsszenario erreicht 3,0 %. Gewöhnliche Nullkontrollen S01–S04 erzeugen 328 Alarme in 1600 beobachteten Historienjahren (0,205/Jahr); Einzelauftrags- und Saisonstress bleiben getrennt. Kurze temporäre Zustände, nahe Änderungen, fehlende Evidenz und nicht vollständig beobachtbare Randlagen begrenzen die Erfassung. Die Matching-Sensitivität liefert für ±1/±2/±3 insgesamt 1409/1806/2180 Treffer bei identischen erkannten Ereignissen; das ist eine Bewertungsänderung. In den realen Beispielhistorien erlaubt die unvollständige Referenz keine umfassende Erkennungsgenauigkeit.

**Evidenz:** outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/controlled_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/workflow_reference_correspondence.csv; outputs/exports/phase6/analysis/20261218T221414272672Z-e739d65a/benchmark_interpretation.md

**Grenzen:** Szenariomix und EUR-Generator erlauben keine universelle Accuracy. MCSE beschreibt Simulationsstreuung unter dem jeweiligen Szenario, keine Kundenpopulationsunsicherheit. Das allmähliche Szenario nutzt ein sechsmonatiges Referenzintervall; sein Recall 83,5 % ist nicht direkt mit punktuellen Referenzen vergleichbar. Die Randfälle liegen außerhalb vollständig beobachtbarer 6+6-Vergleiche. Überlappende Fenster sind abhängig.

**Nicht gestützte Aussagen:** Keine allgemeine Vollständigkeit oder statistische Signifikanz; kein tatsächlicher Fehlalarmnachweis für die vier zusätzlichen realen Detektionen; keine Gleichsetzung ausbleibender Erkennung mit unverändertem Verhalten.

### SQ2

Which interpretable change types can be developed from the examined behavioural patterns and conceptual and domain-informed reasoning, and which characteristics distinguish these types and support their combination?

Die Taxonomie trennt gerichtete Aktivitäts- und Nettoauftragswertänderungen und erlaubt gleichzeitige dimensionsübergreifende Typen. ACT_ZERO präzisiert den Aktivitätsrückgang durch ein ganzes auftragsfreies Vergleichsfenster; Durchschnittswerte ergänzen die Beschreibung. Diese Unterscheidungen sind definiert und an Development-Fällen konstruiert. Die zurückgehaltene Referenz zeigt als Gegenbeispiel eine dreimonatige Unterbrechung mit Wiederaufnahme: Über das feste Vergleichshalbjahr bleiben drei Aufträge, der Aktivitätsrückgang übersteigt die doppelte AAD nicht strikt, und der Wert-Rückgang erreicht die Variabilitätsbedingung nicht. Kein Typ qualifiziert. Das dokumentiert eine Reichweitengrenze der festen Aggregation und Signifikanzoperationalisierung. Die vier automatischen Ereignisse illustrieren Einzeltypen und ACT_UP mit VAL_UP, bestätigen deren unabhängige Angemessenheit jedoch nicht.

**Evidenz:** outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/taxonomy_review.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/reference_measurements.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/reference_type_outcomes.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_assignments.csv; data/data-example/processed/phase5_classification/current/phase6_handoff.json

**Grenzen:** Nur ein bestimmbar negativer isolierter Referenzfall und keine unabhängig vorab gelabelten positiven Typen. Kombinationen, Hierarchie und Unterscheidbarkeit sind dadurch nicht umfassend empirisch geprüft. Der Forschende ist zugleich Methodenentwickler; automatische Zuordnungen sind keine unabhängige Taxonomievalidierung.

**Nicht gestützte Aussagen:** Keine vollständige Taxonomievalidität, repräsentative Typverteilung oder allein aus diesem Nichttreffer nachgewiesene konzeptionelle Lücke; keine nachträgliche Umdeutung der Unterbrechung zu ACT_ZERO.

### SQ3

How reliably can detected change events be assigned to the developed types using documented rules, and which cases remain ambiguous or unassigned?

Im isolierten Vergleich des direkt vorgegebenen manuellen Referenzereignisses stimmen automatische und manuelle positive Typenmengen exakt überein: beide sind leer, Exact Match daher 1/1. Für jeden der fünf Typen liegt genau ein bestimmbar negatives Referenzurteil vor; TP, FP und FN sind jeweils null, Referenzpositive null, typspezifische Precision und Recall undefiniert. Der Fall bleibt mit begründet nicht erfüllten Kriterien unzugewiesen (1/1); es liegen dort weder Mehrdeutigkeit noch technischer Fehler vor. Im automatischen Workflow werden vier Ereignisse ohne Konflikt zugewiesen, eines mit partieller Beurteilbarkeit der anderen Dimension. Diese Ausführung ist dokumentiert, positive unabhängige Zuordnungszuverlässigkeit bleibt mangels positiver Referenzen offen.

**Evidenz:** outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/classification_types.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/reference_rule_conditions.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_assignments.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_type_outcomes.csv

**Grenzen:** Ein einzelner leerer Referenzsatz kann keine positive Sensitivität/Präzision, Klassenunterscheidung oder allgemeine Genauigkeit belegen. Die vier offengelegten automatischen Ereignisse sind keine unabhängig gebildeten Referenzlabels. Technische Vertragstests und Development-Konformität ersetzen diese Evidenz nicht.

**Nicht gestützte Aussagen:** Keine Interpretation von 1/1 als allgemeine 100-%-Accuracy, keine Nullwerte für undefinierte positive Typmetriken und keine erzwungene Zuordnung bei fehlenden Kriterien oder unzureichender Evidenz.

### SQ4

To what extent do the generated descriptions represent the detected changes and the rationale for their type assignments accurately, completely and in a manner traceable to the underlying data?

Die fünf bewerteten Beschreibungen enthalten 89 als korrekt quellengestützt bewertete faktische Claims, darunter 28 numerische; die faktische Textkorrektheit beträgt 89/89. Es wurden keine falschen Werte/Einheiten oder unbelegten kausalen bzw. dauerhaften Aussagen festgestellt. Vollständigkeit ist deutlich geringer: 19 von 35 erforderlichen Textitems (54,3 %) und 14 von 20 Evidenzitems (70,0 %) sind vollständig erfüllt. Zusammen bleiben 21 Items teilweise und eines unerfüllt. Tatsächliche Maßfenster und verknüpfte Drei-Maß-Werte sind nachvollziehbar, aber quantitative Kriterienbegründungen und relevante Einschränkungen werden teilweise nicht vollständig kommuniziert. Besonders der negative Referenzkurztext enthält keine vollständige quantitative Vorher-/Nachher-Erklärung. Faktische Korrektheit koexistiert daher mit relevanten Auslassungen.

**Evidenz:** outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/description_summary.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/claims.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/required_items.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/primary_description_evidence.csv; outputs/exports/phase6/runs/20261218T233120525453Z-b43049f4/tables/reference_description_records.csv; outputs/exports/phase6/analysis/20261218T225909381091Z-df807bc2/description_review.md

**Grenzen:** Projektbezogene atomare Claim- und binäre Itemprüfung unter vorgegebener Rundung; fünf Texte, kleine und abhängige Fallbasis, methodenkundiger menschlicher Review mit KI-Unterstützung. Evidenzschicht und Textschicht sind unterschiedliche Nenner, nicht zwei unabhängige faktische Korrektheitsscores. Beim Referenz-Description-Record fehlt eine direkte Codebook-Version-/Hashangabe; die globale eingefrorene Kette ist vorhanden, die lokale Vollständigkeit wurde konservativ bewertet.

**Nicht gestützte Aussagen:** Keine nachgewiesene Verständlichkeit, Nützlichkeit oder Akzeptanz im Vertrieb; keine originale FineSurE-Evaluation, keine unabhängige intersubjektive Übereinstimmung und keine aus 89 korrekten Claims abgeleitete vollständige Erklärung.

## Abgleich mit Framework und Backlog

Die fünf geforderten Ergebnisgruppen aus Framework 6.4 sind vorhanden: eingefrorenes Protokoll, kontrollierter Benchmark, tatsächliche Fall-/Zuordnungs-/Beschreibungsevaluation, Workflow und vorab festgelegte Sensitivitäten sowie diese Forschungsfragensynthese. P6.01–P6.09 sind durch Protokoll und Benchmark dokumentiert. P6.10–P6.16 wurden mit der tatsächlich verfügbaren blinden Referenz durchgeführt, erreichen aber keine breite positive unabhängige Taxonomie-/Zuordnungsvalidierung; die Folgen werden ausdrücklich begrenzt, statt vollständige Fallabdeckung zu behaupten. P6.17–P6.23 sind durch versiegelte Claim-/Item-/Workflowbewertungen und tatsächliche Sensitivitäten belegt. Für P6.24–P6.27 liegt nun eine ausgefüllte Bewertung vor; deren Veröffentlichung und abschließende menschliche Bestätigung stehen aus. Die Backlog-Datei wird hier nicht als laufende Sessionpflege umgeschrieben.

Die sieben Abschlusskriterien sind in `final_assessment_draft.json` ausgefüllt. Das erste Kriterium nutzt `infeasible_with_consequences` ausdrücklich für die mit dieser Referenzbasis nicht erreichbare positive Validierungsbreite; es behauptet keine technische Unmöglichkeit und ersetzt keine fehlgeschlagene Berechnung. Die übrigen Kriterien bewerten nachvollziehbare Bearbeitung, keine erwünschten Leistungswerte. Negative oder nicht entscheidbare Ergebnisse verhindern laut Framework 6.5 den Abschluss nicht, sofern Grenzen und Folgen offengelegt und bestätigt werden.

## Nächster Schritt

Das Notebook enthält die vollständige Bewertungsstruktur in FINAL_ASSESSMENTS. MODE bleibt final, RUN_FINAL_BENCHMARK=False und FINAL_RESEARCHER_CONFIRMED=False; die exakte Abschlussbindung bleibt vorerst leer. Notebook von der Festplatte neu laden, Kernel neu starten, Run All ausführen und speichern. Dieser Lauf veröffentlicht die ausgefüllten Forschungsfragenantworten und erzeugt deren exakte neue Abschlussbindung. Danach sind die konkreten Schlussfolgerungen und die sieben Kriterien zu prüfen und ausdrücklich abschließend zu bestätigen. Benchmark und vorangegangene Versiegelungen müssen nicht wiederholt werden. Die derzeitige Ausgabe current bleibt bis dahin der unveränderte, noch unbestätigte erste finale Entwurf.
