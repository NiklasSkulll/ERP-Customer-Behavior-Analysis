# Phase 6: Auswertung des gespeicherten kontrollierten Benchmarks

Quelle: `outputs/exports/phase6/runs/20261218T221414272672Z-e739d65a/`. Auswertung des vom Forschenden ausgeführten und gesichteten Laufs; keine erneute analytische Ausführung.

## Umfang und Prüfung

27 vorab festgelegte Konfigurationen × 200 Realisationen = 5.400 Historien mit je 24 Monaten. 4.600 Referenzereignisse, 3.743 erkannte Ereignisse; 140.400 Kernmaß-Fenstervergleiche. Keine protokollierten Verarbeitungsfehler. Alle zehn gespeicherten CSV/Parquet/Schema-Tripel und beide Publikationsmanifeste sind gültig. Alle zehn Codezellen des gespeicherten Notebooks wurden ohne gespeicherte Ausnahme ausgeführt.

Die Nachprüfung bestätigt Maßkonsistenz, Matching-Bilanzen, Nenner und Recall-Monte-Carlo-Standardfehler. Für alle 16.200 Historien/Toleranz-Kombinationen wurde maximale Matching-Kardinalität mit minimaler gesamter Intervallentfernung unabhängig aus den gespeicherten Referenz- und Ereigniszeilen nachgerechnet. Das prüft die Auswertung; es erzeugt keine neue empirische Evidenz. Details: `verification.json`.

## Ergebnisse bei primär ±2 Monaten

| Szenario | Gruppe | TP | FP | FN | Präzision | Recall | F1 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| S01 | no_change | 0 | 108 | 0 | 0.000 | NA | 0.000 |
| S02 | no_change | 0 | 129 | 0 | 0.000 | NA | 0.000 |
| S03 | no_change | 0 | 6 | 0 | 0.000 | NA | 0.000 |
| S04 | no_change | 0 | 85 | 0 | 0.000 | NA | 0.000 |
| S05 | weak | 53 | 61 | 147 | 0.465 | 0.265 | 0.338 |
| S06 | abrupt | 132 | 51 | 68 | 0.721 | 0.660 | 0.689 |
| S07 | weak | 43 | 68 | 157 | 0.387 | 0.215 | 0.277 |
| S08 | abrupt | 70 | 61 | 130 | 0.534 | 0.350 | 0.423 |
| S09 | abrupt | 151 | 20 | 49 | 0.883 | 0.755 | 0.814 |
| S10 | weak | 59 | 68 | 141 | 0.465 | 0.295 | 0.361 |
| S11 | abrupt | 122 | 61 | 78 | 0.667 | 0.610 | 0.637 |
| S12 | weak | 39 | 60 | 161 | 0.394 | 0.195 | 0.261 |
| S13 | abrupt | 47 | 69 | 153 | 0.405 | 0.235 | 0.297 |
| S14 | abrupt | 146 | 54 | 54 | 0.730 | 0.730 | 0.730 |
| S15 | abrupt | 45 | 68 | 155 | 0.398 | 0.225 | 0.288 |
| S16 | abrupt | 145 | 59 | 55 | 0.711 | 0.725 | 0.718 |
| S17 | abrupt | 134 | 84 | 66 | 0.615 | 0.670 | 0.641 |
| S18 | sparse | 6 | 12 | 194 | 0.333 | 0.030 | 0.055 |
| S19 | outlier_stress | 0 | 138 | 0 | 0.000 | NA | 0.000 |
| S20 | temporary | 96 | 58 | 304 | 0.623 | 0.240 | 0.347 |
| S21 | gradual | 167 | 35 | 33 | 0.827 | 0.835 | 0.831 |
| S22 | nearby | 226 | 37 | 174 | 0.859 | 0.565 | 0.682 |
| S23 | edge | 0 | 105 | 200 | 0.000 | 0.000 | 0.000 |
| S24 | edge | 0 | 144 | 200 | 0.000 | 0.000 | 0.000 |
| S25 | missingness | 125 | 60 | 75 | 0.676 | 0.625 | 0.649 |
| S26 | missingness | 0 | 5 | 200 | 0.000 | 0.000 | 0.000 |
| S27 | seasonal_stress | 0 | 231 | 0 | 0.000 | NA | 0.000 |

Jede Tabellenzeile beruht auf 200 Realisationen. Szenarienspezifische Recall-Monte-Carlo-Standardfehler und weitere Nenner bleiben in der originalen `summary` erhalten. Sie beschreiben Simulationsunsicherheit unter dem jeweiligen Generator, keine Unsicherheit über Kunden einer Grundgesamtheit.

Die Ergebnisse sind deutlich szenarioabhängig. Bei den abrupten Konfigurationen reicht Recall von 0,225 bis 0,755; schwache Änderungen erreichen 0,195 bis 0,295. Spärliche Aktivität erreicht nur 0,030. Damit ist eine allgemeine zuverlässige Erkennung durch diesen Lauf nicht belegt.

S21 (gradual) erreicht Recall 0,835 und Präzision 0,827. Seine Referenz ist ein Übergangsintervall über sechs Monate; die Toleranz gilt zusätzlich zum Intervall. Das ist ein anderes zeitliches Referenzproblem als ein einzelner abrupt gesetzter Änderungsmonat und belegt keine generelle Überlegenheit bei allmählichen Änderungen. S20 mit zwei Grenzen einer kurzen temporären Änderung erreicht Recall 0,240; S22 mit zwei nahe gelegenen Änderungen 0,565. Überlappende Fenster, kurze Zustände und Konsolidierung begrenzen die getrennte Erfassung.

S23/S24 erreichen bei ±2 Monaten keinen Treffer. Die gesetzten Änderungen liegen außerhalb des Bereichs vollständig beobachtbarer angrenzender 6+6-Monatsfenster. Sie sind bewusst ausgewiesene Randfälle; die Nullwerte dürfen nicht als allgemeines Versagen bei vollständig beobachtbaren Änderungen interpretiert werden. S25 mit fehlenden Geldwerten erreicht Recall 0,625; S26 mit unbekannter Abdeckung 0,000. Fehlende Evidenz und ausbleibende Erkennung bleiben verschieden.

## Kontrollen, Stressfälle und Beurteilbarkeit

Die gewöhnlichen stationären Kontrollen S01–S04 erzeugen zusammen 328 Alarme in 1.600 beobachteten Historienjahren, also 0,205 Alarme pro Historienjahr. Pro Konfiguration: S01 0,2700; S02 0,3225; S03 0,0150; S04 0,2125. Mehrere Alarme pro Historie sind möglich; das sind keine Anteile betroffener Kunden.

Das niedrige Alarmniveau der spärlichen Nullkontrolle S03 belegt nicht allein gute Spezifität: Ihre Beurteilbarkeit ist eingeschränkt. Die zusätzlich gespeicherte Normierung an beurteilbaren Grenzmonaten ist eine Expositionsnormierung; diese überlappenden Fenster sind keine unabhängigen Versuche.

Einzelauftrags-Stress S19 erzeugt 138 Alarme in 400 Historienjahren (0,345/Jahr), saisonaler Stress S27 231 (0,5775/Jahr). Diese getrennt geplanten Stressfälle dürfen nicht mit gewöhnlichen Nullkontrollen vermischt werden. Ihre Referenz beschreibt keine dauerhafte Strukturänderung; ein Alarm kann dennoch eine reale vorübergehende Profilabweichung betreffen. Fehlalarmaussagen gelten relativ zum jeweiligen vorab definierten Szenarioziel.

## Toleranzsensitivität

| Toleranz | TP | FP | FN |
| --- | ---: | ---: | ---: |
| ±1 Monate | 1409 | 2334 | 3191 |
| ±2 Monate | 1806 | 1937 | 2794 |
| ±3 Monate | 2180 | 1563 | 2420 |

Diese Summen dienen nur der Bilanz über den festgelegten Szenariomix, nicht als universeller Leistungswert. Die 3.743 erkannten und 4.600 Referenzereignisse bleiben bei allen Toleranzen gleich. Die Sensitivität verändert ausschließlich die Zuordnung für die Bewertung. Für die 1.806 primären Treffer beträgt die mittlere absolute Entfernung zum Referenzintervall 0,772 Monate, die mittlere vorzeichenbehaftete Entfernung −0,012 Monate. Beide Werte sind auf gematchte Ereignisse bedingt; verfehlte Referenzen gehen nicht als Nullabweichung ein.

## Reichweite und noch offene Phase-6-Arbeit

Der Benchmark bewertet die eingefrorene Erkennung und Konsolidierung auf kontrollierten Profilen. Er prüft für sich weder die inhaltliche Gültigkeit aller fünf Taxonomietypen noch die automatische Typzuordnung oder die Qualität erzeugter Beschreibungen. Die drei Maße bleiben mathematisch abhängig. Die kontrollierten EUR-Szenarien ersetzen keine empirische Prüfung von GBP oder Produktionsdaten. Es wird keine Schwelle nachträglich optimiert und kein beliebiger Bestehensgrenzwert eingeführt.

| Backlog / Framework | Verifizierter Stand | Verbleibend |
| --- | --- | --- |
| P6.01–P6.04 / 6.3.1 | Protokoll, eingefrorene Kette, Sampling, Matching und Reviewregeln vorhanden | Entscheidungen und Evidenzrollen beibehalten |
| P6.05–P6.09 / 6.3.2 | Finaler kontrollierter Lauf und szenariospezifische Auswertung vorhanden | Befunde in abschließende Forschungsfragenbewertung übernehmen |
| P6.10–P6.14 / 6.3.3–6.3.4 | Zwölf blinde Historien menschlich durchgesehen und versiegelt; ein Referenzereignis, C2-Entwurf vorhanden | Primitive Messwerte im Modus reference ausgeben, C2 menschlich prüfen und versiegeln |
| P6.15–P6.16 / 6.3.4 | Bewertungslogik implementiert | Automatische Zuordnungen erst nach C2-Freigabe offenlegen und vergleichen |
| P6.17–P6.19 / 6.3.5 | Claim-/Item-Regeln implementiert | Zusätzliche erforderliche Inhalte vor Textsichtung festlegen; tatsächliche Texte prüfen |
| P6.20–P6.23 / 6.3.6 | Toleranzsensitivität ausgewertet | Vollständigen Ablauf, Unsicherheitsketten und B-Ausschluss-Sensitivität prüfen |
| P6.24–P6.27 / 6.3.7–6.5 | Kontrollierte Befunde verfügbar | MAIN/SQ1–SQ4 beantworten, finalen Bericht und Abschlusskriterien prüfen, menschliche Schlussbestätigung |

Der bestehende BACKLOG-Status „not yet implemented“ bildet den aktuellen Arbeitsstand nicht ab. Diese Zuordnung dokumentiert die geprüfte fachliche Lage, ohne die Abschluss-Checkboxen vor den verbleibenden Reviews zu setzen. Phase 6 bleibt unvollständig. Ein einzelner bestimmbarer Referenzfall mit leerer positiver Typenmenge kann keine Leistung für positive Typzuordnungen belegen; diese Referenzbegrenzung muss auch im Abschluss erhalten bleiben.
