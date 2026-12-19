# Phase 6: Outputs, Evidenz und Reviewer-Angabe

KI-gestützter Entwurf mit anschließender menschlicher Durchsicht durch den Forschenden.

Die Sichtung wurde KI-gestützt vorbereitet und vom Forschenden menschlich durchgesehen. Die Richtigstellung dokumentiert beide Rollen. Typ-/Text-/Workflowprüfungen und die finale Bewertung sind inzwischen tatsächlich ausgeführt und bestätigt; ihre Evidenzgrenzen bleiben dokumentiert.

## Verzeichnisstruktur

- `current/` ist eine ersetzbare Arbeitskopie des neuesten veröffentlichten Laufs. Sie ist kein zusätzlicher unabhängiger Evidenzbestand und enthält jeweils nur die gewählte Stufe.
- `runs/<run_id>/` erhält die Ergebnisse einer Ausführungsstufe samt Zeitstempel, Quell-/Methoden-/Protokollbindung und Prüfmanifest. Dadurch bleiben frühere Stufen verfügbar, wenn `current/` ersetzt wird.
- Review-Eingaben und hashgebundene Siegel liegen zusätzlich unter `data/data-example/processed/phase6_evaluation/reviews/`. Sie sind keine vollständigen Duplikate der Ergebnisberichte.
- `analysis/<run_id>/` enthält ergänzende Auswertungen und Prüfvermerke zu einem identifizierten Lauf; ursprüngliche Veröffentlichungen werden dafür nicht überschrieben.
- Redaktionelle Richtigstellungen und ihre Nachweise liegen direkt in den betroffenen `runs/`-Verzeichnissen. Der separate Sicherungsordner wurde auf ausdrücklichen Nutzerwunsch entfernt; fachliche Werte und Siegel bleiben unverändert.

## Bisherige Läufe und Aufbewahrung

| Lauf | Stufe | Bedeutung für die Evidenz |
| --- | --- | --- |
| `20261214T115412269435Z-311143fe` | `readiness` | Ergänzender technischer Vorprüfnachweis; keine empirischen Ergebnisse. |
| `20261214T115709244845Z-0e5fb09f` | `blind` | Auswahl, vollständige blinde Profile/Qualität und zwölf Diagramme als Grundlage der initialen Sichtung. Aufbewahren. |
| `20261214T125915744946Z-3c978877` | `seal_history` | Ursprüngliche Versiegelung vor der technischen Decimal-Korrektur; Bestandteil der dokumentierten Übertragungskette. Aufbewahren. |
| `20261218T123901888354Z-3c978877` | `seal_history` | Versiegelung nach Decimal-Korrektur; Bestandteil der Bindungskette. Aufbewahren. |
| `20261218T131520445101Z-3c978877` | `seal_history` | Gültige aktuelle History-Versiegelung nach der technischen Benchmark-Eingangskorrektur; menschlicher Reviewer. Aufbewahren. |
| `20261218T221414272672Z-e739d65a` | `benchmark` | Finaler kontrollierter Lauf: 27 × 200 Realisationen, keine Verarbeitungsfehler. Aufbewahren. |
| `20261218T222409646128Z-f8f9d689` | `reference` | Primitive Messwerte vor Offenlegung automatischer Typen und Texte; C2-Entwurf fachlich bestätigt. Aufbewahren. |
| `20261218T223047333482Z-79a708bf` | `seal_reference` | Vom Forschenden versiegelte C2-Referenz: fünf Typurteile, eine Taxonomiebewertung und elf erforderliche Inhalte. Receipt geprüft. Aufbewahren. |
| `20261218T223721109069Z-a3849f29` | `disclose` | Vier automatische Ereignisse bei zwei Kunden; Texte zurückgehalten. Historische Exact-Match-Kennzahl fehlerhaft; Quellkorrektur dokumentiert. Aufbewahren. |
| `20261218T224518118529Z-6ce1d78f` | `seal_items` | Alle 55 erforderlichen Inhalte nach umfassender menschlicher Durchsicht versiegelt. Receipt geprüft. Aufbewahren. |
| `20261218T225909381091Z-df807bc2` | `review` | Fünf Beschreibungen; korrigierter Referenzvergleich 1/1. Ergänzende Prüfung: 89 Claims, 55 Inhaltsitems; Vollständigkeitsgrenzen dokumentiert. Aufbewahren. |
| `20261218T231248306055Z-ef0c700b` | `seal_description` | Alle 89 Claim-, 55 Item- und fünf Workflowbewertungen menschlich versiegelt; Formulardateien unverändert gegenüber der geprüften Bewertung. Receipt geprüft. Aufbewahren. |
| `20261218T233120525453Z-b43049f4` | `final` | Erster unbestätigter Abschlussentwurf: konsolidierte Ergebnisse und tatsächliche B-Ausschluss-Sensitivität. Beide Manifeste und alle 60 Tabellentripel geprüft. Forschungsfragenbewertung in dieser Publikation noch leer. Aufbewahren. |
| `20261218T234344125975Z-b43049f4` | `final` | Ausgefüllte Antworten auf MAIN/SQ1–SQ4 und sieben Abschlussbewertungen veröffentlicht und umfassend menschlich durchgesehen. Alle sieben Kriterien unterstützt; Schlussfreigabe im gespeicherten Lauf noch False. 59 wissenschaftliche Tabellen unverändert. Aufbewahren. |
| `20261218T234956626382Z-b43049f4` | `final` | Schlussfreigabe tatsächlich ausgeführt: Bindung bestätigt und alle sieben Review-Abschlusswerte True. Ergebnisse unverändert. Technische Status-/Dokumentationslücken separat analysiert. Aufbewahren. |
| `20261219T000713462439Z-b43049f4` | `final` | Maßgeblicher bestätigter Abschluss: phase_complete=True, sieben bestätigte Kriterien, vollständiger Bericht und manifestgebundener Handoff. Wissenschaftliche Ergebnisse unverändert. Aufbewahren. |

Der aktuelle bestätigte Abschluss ist `20261219T000713462439Z-b43049f4`. Alle 16 tatsächlichen Runs und current sind manifestgeprüft, die 60 aktuellen Tabellentripel gültig, alle vier Review-Siegel und die exakt nachgerechnete Abschlussbindung bestätigt. Der vollständige Phasenbericht und Handoff sind vorhanden und verknüpfen die erforderlichen Ergebnisgruppen. Die [Aufbewahrungs- und Bereinigungsanalyse](outputs/exports/phase6/analysis/20261219T000713462439Z-b43049f4/retention_and_cleanup_review.md) erläutert jeden Run und die Rollen der übrigen Ordner.

**Die vorhandenen 16 Runs gemeinsam behalten.** Sie bilden eine dokumentierte Ausführungs-, Review- und Korrekturkette und sind keine 16 unabhängigen empirischen Replikationen. current ist die austauschbare aktuelle Kopie; analysis enthält ergänzende Prüf-/Interpretationsnachweise. Originalreviews/Siegel und gepinnte Quellen-/Reparaturrecords außerhalb dieses Exportordners gehören ebenfalls zur Evidenz.

Die Reviewer-Richtigstellungen stehen direkt in den betroffenen Runs. Der ehemalige separate Sicherungsordner wurde auf Nutzerwunsch entfernt. Die [inhaltlich unveränderte Korrekturaufzeichnung](outputs/exports/phase6/runs/20261214T115412269435Z-311143fe/editorial_correction_record.json) und der [Pfadumzugsnachweis](outputs/exports/phase6/runs/20261214T115412269435Z-311143fe/editorial_path_relocations.json) liegen jetzt direkt im ersten betroffenen Run. Historische gebundene Bewertungsdateien behalten ihre ursprünglichen Evidenzpfad-Strings; der Umzugsnachweis löst sie eindeutig auf. Fachliche Tabellen, Run-Records, Review-/Bewertungs-/Freigabe-Payloads und Siegel bleiben bytegleich. Betroffene redaktionelle Manifeste wurden aktualisiert und sämtliche Run-/Current-Manifeste erneut verifiziert. Kein Run wurde gelöscht; kein neuer Notebooklauf ist erforderlich.

## Grundsatz für spätere Aufräumarbeiten

Nicht jede technisch identische Wiederholung muss dauerhaft als eigene Forschungsevidenz erhalten bleiben. Erforderlich sind die tatsächlich verwendeten Referenz-/Review-Stände, kontrollierten Ergebnisse, offengelegten automatischen Ergebnisse, Sensitivitäten und Abschlussauswertungen einschließlich ihrer Quellen und Abhängigkeiten. Methodische Änderungen, Korrekturen und entscheidungsrelevante abweichende oder fehlgeschlagene Läufe gehören ebenfalls in die nachvollziehbare Historie.
Vor einer Bereinigung sind Run-IDs in Receipts, Review-Provenienz, Korrekturaufzeichnungen und Abschlussauswertungen zu prüfen. Das aktuelle Notebook sucht den kontrollierten Benchmark ausdrücklich unter `runs/`. Referenzierte Laufordner nicht entfernen. Bei dieser Bereinigung wurde kein Lauf gelöscht.

## Redaktionelle Richtigstellung

- [Korrekturaufzeichnung](outputs/exports/phase6/runs/20261214T115412269435Z-311143fe/editorial_correction_record.json)
- [Reviewer-Ergänzung zum ursprünglichen History-Seal](outputs/exports/phase6/runs/20261214T125915744946Z-3c978877/reviewer_attribution.json)
- [Aktueller Bericht](outputs/exports/phase6/current/phase6_report.md)

Historische technische Receipts behalten ihren originalen `actor`-Wert, damit ihre Signaturen und Review-Gates gültig bleiben. Dieser Wert dokumentiert die damalige Konfiguration und ist kein vollständiger aktueller Nachweis aller beteiligten Reviewer. Die verlinkten Ergänzungen halten die menschliche Durchsicht ausdrücklich fest.
