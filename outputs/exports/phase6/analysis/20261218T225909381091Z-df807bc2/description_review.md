# Phase 6: Analyse der tatsächlichen Beschreibungen

Prüfdatum: 2026-12-19 (Europe/Berlin). Quelle: nutzergeführter und vom Forschenden vollständig durchgesehener Lauf `20261218T225909381091Z-df807bc2`, Stufe `review`. Die ergänzende KI-gestützte Prüfung bezieht sich auf gespeicherte Ergebnisse; Notebook und analytische Pipeline wurden nicht durch den Agenten ausgeführt.

## Technischer und fachlicher Laufstand

Die Veröffentlichung und alle 32 CSV/Parquet/Schema-Tripel sind gültig. Fünf Beschreibungen liegen vor: vier für automatische Ereignisse bei zwei Kunden und eine für das isoliert zugeführte manuelle Referenzereignis. Die vollständigen Ereignis-, Vergleichs-, Zuordnungs-, Bedingungs- und Featuretabellen stimmen mit der ursprünglichen Offenlegung überein. Alle drei vorausgehenden Review-Receipts bleiben gültig. Der tatsächliche neue Quellhash und die eng geprüfte unveränderte Evidenzidentität werden weiterhin getrennt gehalten.

Die Exact-Match-Korrektur ist jetzt auch im gespeicherten Nutzerlauf bestätigt: `EXACT_CORRECT=1`, `EXACT_DENOMINATOR=1`, `EXACT_MATCH=1.0`, beide gespeicherten Typenmengen sind leer. Es handelt sich um einen vollständig bestimmbaren negativen Referenzfall. Für alle fünf Typen fehlen positive Referenzen; typenspezifische Präzision/Recall bleiben daher NA. Vier positive automatische Zuordnungen sind ohne unabhängige positive Referenz kein zusätzlicher Genauigkeitsnachweis.

## Claim- und Vollständigkeitsprüfung

Das ausgefüllte, noch unversiegelte Reviewprotokoll inventarisiert 89 atomare faktische Claims, darunter 28 numerische Claims. Für diese Prüfung wurden alle 89 als korrekt und quellengestützt bewertet; falsche, irreführende, unbelegte oder nicht beurteilbare faktische Claims wurden nicht identifiziert. Zahlen wurden gegen exakte Rohwerte mit der vorab festgelegten HALF_UP-Rundung geprüft. Währung, Richtung, Maßeinheit, tatsächliche Fenster und die Bedingungen wurden dabei inhaltlich abgeglichen. Dieser Befund ist eine projektspezifische Prüfung dieses kleinen Bestands, kein allgemeiner Korrektheitsnachweis.

Wiederholte identische Fenster-/Labelkontexte werden nicht mehrfach als unabhängige Claims gezählt. Rein epistemische Nichtfolgerungen (keine nachgewiesene Stabilität oder ununterbrochene Persistenz) wurden geprüft und bei den Inhaltsgrenzen berücksichtigt, erhöhen aber nicht als zusätzliche Welttatsachen den Korrektheitsnenner. Die einzelnen Textspannen und Quellen stehen im Reviewformular.

| Teil | Vollständig korrekt | Teilweise | Fehlend | Erforderlich | Vorläufiger binärer Anteil |
| --- | ---: | ---: | ---: | ---: | ---: |
| Kurztext | 19 | 15 | 1 | 35 | 19/35 = 54,3 % |
| Verknüpfte Evidenz | 14 | 6 | 0 | 20 | 14/20 = 70,0 % |

Diese Anteile sind einfache Nachzählungen des vorbereiteten manuellen Reviewprotokolls. Teilweise erfüllte erforderliche Items erhalten entsprechend der vorab versiegelten Regel keinen Vollständigkeitskredit. Erwartungen und REQUIRED-Flags wurden nach Textoffenlegung nicht geändert. Die offizielle Aggregation im Notebook folgt erst nach der nutzergeführten Versiegelung und im finalen Modus; diese Analyse führt die Scoringfunktion nicht selbst aus.

| Beschreibung / Typen | Korrekte Textitems | Korrekte Evidenzitems |
| --- | ---: | ---: |
| CU987253511383, ACT_DOWN | 4/7 | 3/4 |
| CU570555929181, ACT_UP + VAL_UP | 5/7 | 3/4 |
| CU570555929181, VAL_DOWN | 4/7 | 3/4 |
| CU987253511383, ACT_UP mit unbestimmter Gelddimension | 5/7 | 3/4 |
| Referenz, leere Typenmenge | 1/7 | 2/4 |

## Konkrete Befunde

- Der Referenztext nennt die richtigen Fenster, die leere Zuordnung und die nicht erfüllten Variabilitätsbedingungen. Er lässt aber sämtliche vorab geforderten Anzahl-/Geldraten und Änderungen weg. Außerdem fehlen die konkrete Gleichheit an der Anzahl-AAD-Grenze, die Geld-AAD-Relation und die Erklärung, warum die dreimonatige Pause kein auftragsfreies Sechsmonatsfenster ist.
- Die vier operationalen Texte nennen ihre zugeordneten Typen und die betreffenden Werte korrekt. Die Kriterien werden teilweise nur als erfüllt/nicht erfüllt bezeichnet, obwohl die versiegelten Inhaltsanforderungen konkrete Schwellenrelationen oder differenziertere Gründe verlangen.
- Die partielle Geldauswertbarkeit wird beim ACT_UP-Fall korrekt erklärt: drei Referenzaufträge, sechs erforderlich. Das ist fehlende Unterstützung für eine Geldtypisierung trotz vorhandener Geldwerte, kein Nullwert und keine unveränderte Gelddimension.
- Nachbeobachtungsvorbehalte sind angemessen: nicht gestützte Fortdauer wird nicht als dauerhaftes Wachstum/Abbruch dargestellt; ein gestützter aggregierter Geldkontrast belegt keine ununterbrochene Persistenz. Weitere erforderliche Grenzen fehlen jedoch teilweise: randomisierte Beispielgeldwerte, Maßabhängigkeit, kleine Referenzbasis und nahe gegensätzliche Aktivitätsrichtungen.
- Die verknüpfte Evidenz enthält alle drei Kernmaße mit richtigen Fenstern und ankerbeschreibenden Gesamtwert/Anzahl-Durchschnitten. Für den Referenz-Description-Record fehlen Codebook-Version/-Hash explizit in VERSIONS_JSON; die eingefrorene übergeordnete Kette erlaubt die Rückverfolgung. Der geforderte explizite Versionsbezug wurde deshalb konservativ nur als teilweise erfüllt bewertet.

## Einordnung des Gesamtworkflows

Der eine manuell beobachtete Pausenfall erhält im primären Workflow keinen automatischen Kandidaten. Bei seiner unabhängig gewählten Grenze sind die Typbedingungen tatsächlich nicht erfüllt. Daraus allein folgt weder eine erwiesene konzeptionelle Lücke noch eine allgemeine Fehlerrate. Die übrigen Historien sind keine vollständigen negativen Referenzen; zusätzliche automatische Ereignisse werden deshalb nicht pauschal als falsche Positive gewertet. Überlappende Fenster, Rebound und nahe Gegenrichtungen bleiben in den fünf Workflowbewertungen dokumentiert.

Faktisch korrekte Kurztexte können nach den projektspezifischen Anforderungen unvollständig sein. Die Evidenz ist ausführlicher als der Kurztext, ersetzt aber fehlende erforderliche Textinhalte nicht. Die 89/89 Claim-Bewertung belegt weder Taxonomievalidität noch Verständlichkeit/Nützlichkeit für Vertriebsmitarbeitende. Dies ist kein Einsatz des originalen FineSurE-Evaluators und keine externe unabhängige Reviewer-Studie. Die menschliche Durchsicht durch den Forschenden ist anerkannt; die hier ergänzte strukturierte Claim-/Itemprüfung ist KI-gestützt und formal noch zu versiegeln.

Die eingefrorenen Texte und Regeln werden für diese Evaluation nicht nachträglich auf bessere Scores angepasst. Eventuelle spätere Verbesserungen wären als Weiterentwicklung mit offengelegter Evidenzwiederverwendung auszuweisen.

## Noch erforderlich

Die strukturierte Reviewdatei enthält alle fünf Claim-Inventare, 89 Claims, 55 Itembewertungen und fünf Workflowbewertungen. Nächster formaler Schritt ist `seal_description`, danach `final` mit dem gültigen Beschreibungs-Receipt. Erst dort folgen B-Ausschluss-Sensitivität, aggregierte Abschlussauswertung, MAIN/SQ1–SQ4 und die endgültige Forschendenbestätigung. Der vorhandene kontrollierte Benchmark bleibt erhalten. Phase 6 ist noch nicht abgeschlossen.
