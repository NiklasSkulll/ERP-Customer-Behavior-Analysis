# Phase 6: Prüfung der Referenzmesswerte

Quelle: `outputs/exports/phase6/runs/20261218T222409646128Z-f8f9d689/`. Der Forschende hat den Lauf ausgeführt, gespeichert und seine Durchsicht im Chat bestätigt. Diese ergänzende KI-gestützte Prüfung vergleicht veröffentlichte Messwerte mit dem vorab vorbereiteten verblindeten C2-Entwurf; sie erzeugt keine automatische Typreferenz.

Alle zehn Codezellen sind ausgeführt, ohne gespeicherte Ausnahme. Aktueller und ursprünglicher Publikationsbestand bestehen die Manifestprüfung; alle fünf CSV/Parquet/Schema-Tripel stimmen überein. Das unveränderte History-Receipt ist gültig. Die zwölf History-Einträge und das eine Referenzereignis wurden im C2-Formular unverändert erhalten. Elf erforderliche Inhaltsitems haben auflösbare Quellen. Zwei Kernmaß-Vergleiche sind verfügbar; kein Referenzfenster wurde ausgeschlossen. Sie betreffen dasselbe Ereignis und sind keine zwei unabhängigen Referenzfälle.

## Fachlicher Abgleich

Manuell gewählte Grenze: 1. November 2025, Kunde `CU325528539473`, EUR. Referenz Mai–Oktober 2025; Vergleich November 2025–April 2026.

| Größe | Referenz | Vergleich |
| --- | ---: | ---: |
| Aufträge | 9 | 3 |
| Aktive Monate | 6 | 2 |
| Aufträge/Monat | 1,50 | 0,50 |
| Erfasster Nettobestellwert insgesamt, EUR | 499.539,12 | 216.006,78 |
| Erfasster Nettobestellwert/Monat, EUR | 83.256,52 | 36.001,13 |
| Aggregierter durchschnittlicher Auftragswert, EUR | 55.504,35 | 72.002,26 |

Die veröffentlichten Werte wurden aus den blinden Monatsprofilen nachgerechnet und bestätigen den C2-Entwurf. Die Anzahl-AAD beträgt 0,50; die Änderungsmagnitude 1,00 ist genau zweimal AAD, während die Definition eine strikte Überschreitung verlangt. Die Geld-AAD beträgt rund 30.670,90 EUR/Monat; die Änderungsmagnitude 47.255,39 liegt unter zweimal AAD von rund 61.341,79. Beide Rückgänge sind damit beurteilbare Nicht-Matches. Zunahmerichtungen fehlen. ACT_ZERO ist zusätzlich durch die drei Vergleichsaufträge ausgeschlossen; die dreimonatige Pause ist kein vollständig auftragsfreies Sechsmonatsfenster.

Alle fünf vorab entworfenen Urteile `criteria_not_met` bleiben fachlich begründet. Es wurde kein Label aus einer automatischen Zuordnung übernommen. Höhere aggregierte Durchschnittswerte sind beschreibend; die drei Maße sind abhängig. Für diesen Vergleich sind keine B-Aufträge oder ungeklärten Eligibility-Fälle ausgewiesen. Daraus folgt keine allgemeine Entwarnung für andere Historien.

## Konsequenz und nächster Schritt

Der Entwurf benötigt keine fachliche Korrektur. Die gemeldete menschliche Durchsicht und die ergänzende Prüfung sind von einer extern unabhängigen Zweitbewertung zu unterscheiden. Die formale Referenzversiegelung steht noch aus. Das Notebook ist auf `seal_reference` vorbereitet; Reviewer und History-Receipt bleiben erhalten. Es wurden weder ein Referenz-Receipt erzeugt noch spätere Freigaben gesetzt.

Nach dem nutzergeführten Versiegelungslauf folgt die gesonderte Freigabe zur Offenlegung der automatischen Zuordnungen (`disclose`). Erst danach können neue erforderliche Inhaltsitems vor Textsichtung ergänzt werden. Der vorhandene kontrollierte Benchmark bleibt erhalten. Der eine Referenzfall mit leerer positiver Typenmenge erlaubt keine Aussage zur Trefferleistung positiver Typzuordnungen oder zur allgemeinen Taxonomievalidität. Phase 6 bleibt bis Zuordnungs-/Textreview, Workflow-/B-Sensitivitätsprüfung, Forschungsfragenbewertung und Schlussbestätigung offen.
