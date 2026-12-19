# Phase 6: Offenlegung und erforderliche Inhalte vor Textsichtung

Geprüfter Nutzerlauf: `20261218T223721109069Z-a3849f29`, Stufe `disclose`. Der Nutzer meldet Ausführung und anschließende Durchsicht. Die ergänzende KI-Prüfung validiert Publikationsmanifeste, alle 23 CSV/Parquet/Schema-Tripel und beide vorausgehenden Review-Receipts. Alle zehn Codezellen sind ohne gespeicherte Ausnahme ausgeführt. Es liegen keine erzeugten Beschreibungen vor.

## Offengelegte Ergebnisse

Zwölf ausgewählte Kundenhistorien ergeben vier automatische Ereignisse bei zwei Kunden, mit 20 typenspezifischen Entscheidungen. Die Zuordnungen sind:

| Kunde | Automatische Grenze | Logische Typen | Relevante Einschränkung |
| --- | --- | --- | --- |
| CU570555929181 | 2025-06-01 | ACT_UP; VAL_UP | Zunahmen nicht in disjunkter dreimonatiger Nachbeobachtung gestützt |
| CU570555929181 | 2025-12-01 | VAL_DOWN | Aktivitätsrückgang verfehlt relative Mindestgröße; Geldrückgang in begrenzter Folgeperiode gestützt |
| CU987253511383 | 2025-07-01 | ACT_DOWN | Geldrückgang verfehlt Variabilitätsbedingung; keine volle Nullaktivität |
| CU987253511383 | 2025-09-01 | ACT_UP | Geldtypen wegen nur drei statt sechs Referenzaufträgen unbestimmt; nahe gegensätzliche Aktivitätsrichtungen und nicht gestützte Fortdauer |

Die Grenzen sind operative Vergleichsanker. Überlappende Fenster und mehrere Ereignisse desselben Kunden liefern keine unabhängigen Bestätigungen. Ein großer numerischer Geldunterschied bei vorhandenen Werten reicht bei zu schwacher Referenzunterstützung nicht für eine Geldtypisierung. Keine Zuordnung ist hier eine kausale Erklärung oder Churn-Aussage.

Die initiale manuelle Pause betrifft einen anderen Kunden. Dort gibt es keinen automatischen Kandidaten; bei der manuell gewählten 6+6-Grenze sind alle fünf Typen beurteilbar nicht erfüllt und die automatische Zuordnung bleibt leer. Die Beobachtung einer dreimonatigen Pause ist von einem ganzen auftragsfreien Vergleichsfenster zu unterscheiden. Die übrigen Historien bilden keine vollständigen negativen Referenzen; die vier zusätzlichen automatischen Ereignisse dürfen daher nicht pauschal als falsche Positive gezählt werden. Die jetzt offengelegten Labels sind keine nachträglich unabhängigen Referenzlabels.

## Offener Fehler der Kennzahlenberechnung

Die publizierte Exact-Match-Zeile ist sachlich falsch: `classification_cases` enthält PREDICTED_LABELS=`None` als Text und EXACT=False, obwohl tatsächliche automatische und manuelle positive Typenmengen beide leer sind und keine Typentscheidung unbestimmt ist. Ursache ist `str(None)` in `classification_scores`. Mit fünf negativen Referenz-/Systementscheidungen lässt sich das an erfundenen Daten reproduzieren: fehlender Labelwert `None` liefert False, leerer String liefert True.

Für diesen einen Fall ergibt der Mengenvergleich 1/1 Übereinstimmung. Das ist eine Nachprüfung der publizierten Zeile, kein Beleg für positive Typgenauigkeit. Alle fünf typenspezifischen Präzisions-/Recallwerte haben weiterhin leere positive Nenner und sind NA. Der Originalscore 0/1 darf nicht als gültiger Befund übernommen werden. Originalpublikation und Siegel wurden nicht überschrieben; `exact_match_defect.json` hält Fehler, erwartete Bilanz und ausstehende Quellcodekorrektur fest. Item-Versiegelung behebt oder bestätigt diese Kennzahl nicht. Vor endgültiger Bewertung müssen Fehler und betroffene Implementierungs-/Reviewbindungen nachvollziehbar bereinigt sein.

## Vorbereitung des nächsten Schrittes

44 zusätzliche erforderliche Inhaltsitems wurden KI-gestützt anhand der offengelegten Messwerte, Bedingungen und Codebook-Regeln entworfen, bevor generierte Texte sichtbar waren. Sie verlangen richtigen Kontext/Währung, tatsächliche Fenster, Vorher-/Nachherwerte und Änderungen, Typdarstellung, entscheidende Gründe, Status der anderen Dimension und relevante Grenzen; der Evidenzteil zusätzlich alle drei abhängigen Kernmaße. Alle 55 Items sind erforderlich und nur bei vollständiger korrekter Vermittlung gutzuschreiben. Die elf initialen Referenzitems sind unverändert erhalten. Quellen sind auflösbar.

Diese Inhaltsreferenz für Texttreue ist keine unabhängige positive Typreferenz. Die neuen Items müssen vom Forschenden durchgesehen werden, bevor er sie in `MODE = "seal_items"` versiegelt. Der genaue Formularpfad steht in der unveränderten Veröffentlichung unter `review_location`. Das Notebook ist auf diese Stufe vorbereitet; kein Item-Receipt oder späterer Text-/Abschlussnachweis wurde erzeugt. Nach dem nutzergeführten Item-Seal folgt die gesonderte Freigabe zur Textsichtung und atomaren Claim-/Item-Prüfung. Der vorhandene kontrollierte Benchmark bleibt erhalten.

## Spätere Quellkorrektur

Nach dem folgenden nutzergeführten Item-Seal wurde der hier festgestellte Auswertungsfehler im Quellcode behoben und mit erfundenen Fixtures getestet. Die historische Darstellung oben bleibt erhalten; ihre Aussage „Quellcodekorrektur ausstehend“ beschreibt den damaligen Stand. [Korrektur und Evidenzerhalt](outputs/exports/phase6/analysis/20261218T224518118529Z-6ce1d78f/scoring_correction.md) dokumentieren den neuen Stand. Die erneute Berechnung anhand des reparierten Evaluators erfolgt ausschließlich im nächsten Nutzerlauf.
