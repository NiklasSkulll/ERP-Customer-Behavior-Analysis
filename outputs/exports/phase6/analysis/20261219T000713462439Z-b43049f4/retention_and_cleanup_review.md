# Phase 6: Run-Prüfung, Aufbewahrung und redaktionelle Bereinigung

Prüfdatum: 2026-12-19 (Europe/Berlin). Neuester Nutzerlauf: `20261219T000713462439Z-b43049f4`.

## Ergebnis der Abschlussprüfung

Der neue Abschlusslauf ist gültig: `run_record.phase_complete=True`, bestätigte finale Bindung und alle sieben tatsächlichen Review-Abschlusswerte True. Der vollständige Phasenbericht und `phase6_handoff.json` sind vorhanden und manifestgebunden. Alle Handoff-Artefaktverweise existieren. Das gespeicherte Notebook passt zur tatsächlichen ausgeführten Quelle; alle zehn Codezellen sind ohne gespeicherte Ausnahme ausgeführt. Die 59 wissenschaftlichen Tabellen und die akzeptierten Bewertungen sind gegenüber dem vorher bestätigten Stand unverändert. Die finale Bindung wurde unabhängig nachgerechnet; alle vier Review-Receipts sind gültig. Kein analytischer Lauf wurde durch den Agenten ausgeführt.

Alle 16 Run-Verzeichnisse und current wurden vor der Bereinigung über ihre Publikationsmanifeste geprüft. Nach den angeforderten direkten redaktionellen Anpassungen wurden sämtliche Run-/Current-Manifeste erneut geprüft. Ausgenommen von den ausdrücklich benannten Berichts-/Attributions-/Manifestdateien und dem hinzugefügten redaktionellen Nachweis bleiben alle vorhandenen Dateien bytegleich. Das schließt Tabellen, Protokolle, Ausführungsrecords, bestätigte Bewertungs-Payloads, Freigaben und Receipt-Payloads ein.

## Müssen alle Runs bleiben?

**Empfehlung: Die vorhandenen 16 Run-Verzeichnisse zusammen aufbewahren.** Sie dokumentieren verschiedene Stufen, Referenzgrundlagen, Freigaben und Korrekturen. Die vier finalen Stände sind keine vier unabhängigen empirischen Replikationen; sie zeigen tatsächliche Sensitivitätsberechnung, ausgefüllte Bewertung, Bestätigung und abschließende Veröffentlichungskorrektur. Die vorhandenen Runs beanspruchen vor dieser kleinen Metadatenbereinigung zusammen etwa 133,25 MiB, davon etwa 123,14 MiB der kontrollierte Benchmark.

Nicht jeder technische Zwischenstand ist zwingend ein eigenständiger wissenschaftlicher Leistungsnachweis. Die Vorprüfung ist beispielsweise technische Provenienz. Entscheidend für die Aufbewahrung ist hier die vollständige nachvollziehbare tatsächliche Arbeits-/Korrekturkette; bloßes Gleichsein wissenschaftlicher Tabellen bedeutet nicht, dass die zugehörigen Freigaben und Quellenstände austauschbar sind. Es wurde deshalb kein Run gelöscht.

Die Referenzzählung in run_inventory.json ist eine Textfundstellenhilfe. Ein fehlender Run-ID-Textbezug belegt keine fehlende Abhängigkeit: Reviews und weitere Bindungen können über Hashes statt über Run-IDs referenzieren.

| Run | Stufe | Aufbewahrungsgrund |
| --- | --- | --- |
| `20261214T115412269435Z-311143fe` | `readiness` | Vorprüfung; zusätzlich Ablage des gemeinsamen redaktionellen Nachweises. Historischer technischer Nachweis; kein empirischer Leistungsbeleg. |
| `20261214T115709244845Z-0e5fb09f` | `blind` | Blinde Auswahl, vollständige Profile/Qualität und Diagramme als ursprüngliche Reviewgrundlage. Primäre initiale Referenzgrundlage. |
| `20261214T125915744946Z-3c978877` | `seal_history` | Ursprüngliches History-Siegel vor technischen Korrekturen. Bestandteil der überprüfbaren Bindungs-/Korrekturkette. |
| `20261218T123901888354Z-3c978877` | `seal_history` | History-Siegel nach Decimal-Korrektur. Zwischenstand der technischen Quellenbindung. |
| `20261218T131520445101Z-3c978877` | `seal_history` | Tatsächlich weiterverwendete History-Versiegelung nach Eingangstypkorrektur. Aktiver Reviewbeleg; Zugehörigkeit beruht auch auf Hashbezügen, nicht nur Run-ID-Text. |
| `20261218T221414272672Z-e739d65a` | `benchmark` | 27 × 200 kontrollierte Realisationen einschließlich Referenzen, Ereignissen und Scores. Zentrale kontrollierte Erkennungsevidenz; nachfolgende finale Läufe übernehmen daraus die Summary. |
| `20261218T222409646128Z-f8f9d689` | `reference` | Primitive Referenzmessungen vor automatischer Label-/Textoffenlegung. Belegt Reihenfolge und Messgrundlage der isolierten Referenzbewertung. |
| `20261218T223047333482Z-79a708bf` | `seal_reference` | Versiegelte Typ-/Taxonomie-/Inhaltsreferenz. Unveränderter initialer Reviewbeleg. |
| `20261218T223721109069Z-a3849f29` | `disclose` | Erste Offenlegung von vier automatischen Ereignissen; Texte noch verborgen. Originalzustand vor Exact-Match-Korrektur bleibt als solcher dokumentiert. |
| `20261218T224518118529Z-6ce1d78f` | `seal_items` | Versiegelung aller 55 erforderlichen Inhalte vor Textprüfung. Belegt von der Textoffenlegung getrennte Inhaltsanforderungen. |
| `20261218T225909381091Z-df807bc2` | `review` | Beschreibungsoffenlegung und korrigierter isolierter Exact-Match-Vergleich. Ausgangspunkt der Claim-/Item-/Workflowprüfung. |
| `20261218T231248306055Z-ef0c700b` | `seal_description` | Versiegeltes tatsächliches Beschreibungsreview. Aktiver Reviewbeleg für 89 Claims, 55 Item- und fünf Workflowbewertungen. |
| `20261218T233120525453Z-b43049f4` | `final` | Erster finaler Entwurf mit tatsächlicher B-Sensitivität und konsolidierten Tabellen. Erste publizierte Sensitivitätsgrundlage vor Formulierung der finalen Antworten. |
| `20261218T234344125975Z-b43049f4` | `final` | Ausgefüllte Forschungsfragen- und Abschlussbewertungen vor technischer Schlussfreigabe. Belegt den zur Durchsicht veröffentlichten Bewertungsstand. |
| `20261218T234956626382Z-b43049f4` | `final` | Exakt bestätigte Bewertung vor Korrektur der Statusveröffentlichung. Historischer fachlicher Abschluss mit dokumentiertem Metadaten-/Darstellungsfehler. |
| `20261219T000713462439Z-b43049f4` | `final` | Aktueller bestätigter Abschluss mit korrigiertem Status, vollständigem Bericht und Handoff. Maßgeblicher abschließender Ergebnisstand. |

## Welche Ordner welche Rolle haben

- **runs/** enthält die aufbewahrten tatsächlichen Ausführungsstände einschließlich direkt korrigierter Berichte. Alle 16 bleiben erhalten.
- **current/** ist die ersetzbare Arbeitskopie des neuesten bestätigten Runs. Für die wissenschaftliche Langzeitaufbewahrung ist es kein zusätzlicher unabhängiger Nachweis. Es ist aber der von Notebook und Dokumentation verwendete aktuelle Einstieg und bleibt bestehen.
- **analysis/** enthält ergänzende Prüfungen, Interpretation und Berichte. Das sind keine zusätzlichen analytischen Ausführungen. Die Nachweise für Matching, Fehlerkorrekturen, Reviews, Sensitivitäten und finale Schlussfolgerungen sollten mitaufbewahrt werden. Nicht jede überholte Vorschau ist einzeln zwingend; hier wurde kein solcher Bestand gelöscht.
- **Reviewformulare und Siegel außerhalb des Exportordners** unter `data/data-example/processed/phase6_evaluation/reviews/` sind ebenfalls zu behalten. Die Run-Berichte ersetzen diese Originaleingaben und Freigaben nicht.
- **Quellen-/Protokoll-/Reparaturrecords** unter `docs/superpowers/plans/` gehören zur Quellenbindung. Insbesondere die gepinnten Reparaturrecords dürfen nicht als bloße Hilfsnotizen gelöscht werden.

## Direkte redaktionelle Korrektur und entfernter Ordner

Die Reviewer-Korrekturen standen bereits seit 2026-12-18 direkt in den vier betroffenen Run-Berichten. Der gesonderte editorial_corrections-Ordner enthielt alte Berichts-/Manifest-Sicherungskopien und die gemeinsame Aufzeichnung; er war nicht der einzige Ort der Korrektur.

Auf ausdrücklichen Nutzerwunsch wurde dieser Ordner nun vollständig entfernt. Die identische gemeinsame [Korrekturaufzeichnung](outputs/exports/phase6/runs/20261214T115412269435Z-311143fe/editorial_correction_record.json) liegt direkt im ersten betroffenen Run. Die vier lokalen reviewer_attribution.json-Dateien und die Berichte zeigen jetzt auf diesen direkten Ablageort. Die originalen Sicherungskopien der fehlerhaften Textfassungen/Manifeste wurden entfernt; ursprüngliche Prüfsummen und die dokumentierte menschliche Durchsicht bleiben in den direkten Run-Nachweisen erhalten. Es gibt keinen neuen separaten Sicherungsordner.

Ein [Pfadumzugsnachweis](outputs/exports/phase6/runs/20261214T115412269435Z-311143fe/editorial_path_relocations.json) dokumentiert den alten und neuen Record-Pfad mit identischer Inhaltsprüfsumme. Einige bereits bestätigte Bewertungsdateien enthalten den ursprünglichen Pfad als historischen Evidenzverweis. Sie bleiben bytegleich, damit keine Review-/Abschlussbindung verändert wird; dieser historische Verweis ist über den Umzugsnachweis eindeutig auflösbar. Sichtbare Berichts- und aktuelle Dokumentationsverweise verwenden den neuen Ablageort. Das ist eine dokumentierte Dateiumordnung, keine Änderung fachlicher Urteile oder neue Evaluation.

Die Integritätsmanifeste aller redaktionell geänderten Runs und der aktuellen Kopie wurden an die korrigierten Berichte/Ergänzungen angepasst und danach verifiziert. Werte, Unsicherheitsurteile, Receipt-Akteure und Siegel werden durch redaktionelle Richtigstellung nicht rückdatiert oder stillschweigend neu geschrieben.

## Konsequenz

Für diese Bereinigung ist **kein erneuter Notebooklauf** nötig. Die letzte tatsächliche Veröffentlichung ist abgeschlossen und bleibt wissenschaftlich unverändert. Die vorhandenen Runs und ihre referenzierten Originalreviews/Quellenbindungen werden gemeinsam aufbewahrt. Neue Korrektur- oder Umzugsnachweise liegen direkt bei den betroffenen Runs.
