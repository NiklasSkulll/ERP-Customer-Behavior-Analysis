# Phase 6: Inhaltsversiegelung und Korrektur des Mengenvergleichs

Der nutzergeführte Lauf `20261218T224518118529Z-6ce1d78f` versiegelt alle 55 erforderlichen Inhaltsitems. Die Publikation, History-, Referenz- und Item-Receipts sowie die unveränderten elf initialen Items sind geprüft. Der Forschende stellt ausdrücklich klar: Seine gemeldete Durchsicht umfasst jeweils sämtliche bereitgestellten Inhalte. Die vor dem Review gespeicherte Entwurfsprovenienz wird durch die spätere menschliche Versiegelung ergänzt; ihre ursprünglichen Bytes bleiben erhalten.

## Fehler und Korrektur

Der Exact-Match-Auswerter behandelte fehlende automatische Typenmengen als Text `None`, `nan` oder `<NA>`. Das konnte bei einer vollständig bestimmbaren leeren Referenzmenge fälschlich einen Nicht-Match erzeugen. Fehlende Skalare werden jetzt als leere Mengen normalisiert. Unbestimmte oder fehlgeschlagene automatische Typentscheidungen bleiben vom exakten Treffer ausgeschlossen; ein leerer Output bei positiver Referenz bleibt falsch. Die Normalisierung der Unassigned-Zählung behandelt dieselben Skalarformen ohne ungeeignete Typkonvertierung.

Der Fehler wurde vor der Korrektur an erfundenen Daten reproduziert und durch fehlschlagende Regressionstests belegt. Die reparierten Tests prüfen fehlende Skalare, unbestimmte Outputs und verfehlte positive Referenzen. Der ursprüngliche Offenlegungslauf einschließlich fehlerhafter Kennzahl bleibt historisch erhalten. Erst der nächste vom Forschenden ausgeführte Lauf veröffentlicht die neu berechnete Kennzahl. Für den bisher beobachteten vollständig negativen Referenzfall ist nach Mengenvergleich 1/1 Übereinstimmung zu erwarten; positive Typgenauigkeit ist damit weiterhin nicht belegt.

## Erhalt gültiger Evidenz

Die Quelländerung erhält einen tatsächlichen neuen `implementation_hash`. Eine separate, eng gebundene Evidenzidentität ermöglicht den Erhalt der bisherigen Reviews und des kontrollierten Benchmarks. Dazu rekonstruiert eine Prüfung den vollständigen alten Notebook-Quellstand: Sie kehrt ausschließlich die deklarierte Änderung des Mengenvergleichs und die zwei dafür notwendigen Aufrufstellen zurück und entfernt ihre eigene, ebenfalls AST-gebundene Prüfdefinition. Der rekonstruierte vollständige Quellhash muss exakt dem bisherigen Implementierungshash entsprechen. Der Korrekturdatensatz und die drei zulässigen reparierten Funktionen sind ebenfalls gebunden. Jede weitere Code- oder Markdown-Änderung, auch an der Prüfdefinition, verhindert die Wiederverwendung.

Damit bleiben Erkennung, Generator, Seeding, Referenzmessungen, Typzuordnung, Beschreibungen, Schwellen, Auswahlregeln und übrige Gates nachweislich unverändert. Kein bisheriges Receipt, Reviewurteil oder historischer Ergebniswert wurde umgeschrieben. Die Kontrolle des Benchmarks umfasst weiterhin Manifest, Protokoll und Methode. Dessen alter Quellhash wird nur über diesen exakten Kompatibilitätsnachweis akzeptiert. Neue Publikationen und die abschließende Bestätigung binden weiterhin den tatsächlichen neuen Quellhash.

Dies ist eine nach Ergebnisoffenlegung dokumentierte Korrektur des Evaluators, keine neue unabhängige Bewertung oder nachträgliche Kalibrierung der Taxonomie. Das Phase-6-Notebook und reservierte analytische Funktionen wurden vom Agenten nicht ausgeführt. Die Testdaten sind erfundene Fixtures.

## Fortsetzung

Das Notebook ist auf `MODE = "review"` und das gültige Item-Receipt eingestellt. Der Forschende lädt es neu, startet den Kernel neu, führt Run All aus und speichert. Danach werden tatsächliche Texte, Claims, Vollständigkeit und Workflow geprüft. Der lange kontrollierte Benchmark und die drei vorliegenden Versiegelungen müssen bei unveränderter enger Quellkompatibilität nicht wiederholt werden. Phase 6 bleibt bis Text-/Workflowprüfung, B-Sensitivität, Forschungsfragenbewertung und Schlussbestätigung offen.
