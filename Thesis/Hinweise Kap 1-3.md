# Hinweise Kapitel 1 bis 3 (aus dem Exposé)

Stand 09.12.2026. Grundlage: Exposé v4 (`Expose/Expose_v4/sections/01_problemstellung.tex`, `02_forschungsfragen.tex`, `03_methodik.tex`) gegen den Stand der Thesis im PDF vom 08.12. (Kap. 4 bis 6, 7.1) und die Studienergebnisse (`Studienergebnisse-Besprechung.md`).

Kapitel 1 bis 3 entstehen weitgehend aus dem Exposé. Das Exposé wurde vor den Ergebnissen geschrieben. Unverändert übernommen passen Anfang und Ende der Arbeit nicht zusammen. Der Betreuer kennt das Exposé.

Reihenfolge: 1.5 und 3.5 erst nach Kap. 8 endgültig fassen, damit sie zu den Antworten passen.

Nicht jede Planaussage im Exposé war mit dem Betreuer abgestimmt (Beispiel: unabhängige Prüfung des Referenzkontexts durch den Betreuer, A3). Beim Übernehmen jede Zusage in 1.5 und 3.5 darauf prüfen, ob sie tatsächlich gilt. Was nie geplant war, wird gestrichen und nicht als Abweichung berichtet.

## Zuordnung Exposé → Thesis

| Exposé | Thesis | Zustand |
| --- | --- | --- |
| 1 Problemstellung / Motivation | 1.1 | übernehmen, Schluss anpassen |
| 1.1 Reaktivitätsproblem | 1.2 | übernehmen, passt zu 5.5 |
| 1.2 Strukturproblem | 1.3 | umformulieren (Punkt A4) |
| 1.3 Transparenzproblem | 1.4 | übernehmen |
| 1.4 Zielsetzung | 1.5 (Anfang) | an umgesetzten Stand anpassen (A5) |
| 3 Forschungsfragen | 1.5 | Leitfrage und FF anpassen (A1–A3, A5) |
| – | 1.6 Aufbau | neu |
| 2.1 Coding-Agents und Aufgabenrahmen | 2.1 | übernehmen |
| – | 2.2 Token und Kontextfenster | neu |
| – | 2.3 Semantische und lexikalische Suche | neu |
| 2.2 Kontext als Erfolgsfaktor | 3.1 | übernehmen |
| 2.3 Graphbasierte Kontextbereitstellung | 3.2 | übernehmen |
| 2.4 Grenzen langer Kontexte | 3.3 | übernehmen, kürzen |
| 2.5 Nachvollziehbarkeit, menschliche Beteiligung | 3.4 | übernehmen, kürzen, Strang Verständnis ergänzen (B3) |
| 4 Abgrenzung | 3.5 | übernehmen, Schluss neu, OFFEN-Kästen auflösen (A4, B1) |

## A. Widersprüche zwischen Exposé und Ergebnissen

### A1 Leitfrage und Hauptfrage der Studie sind verschiedene Fragen

- [ ] Exposé-Leitfrage: Wirkung der kuratierten Kontextbereitstellung „auf die Kontextgüte und die Aufgabenlösung eines Coding-Agents“ und der Interaktionsaufwand.
- Hauptfrage in 6.1: wie gut der Proband die Zusammenhänge versteht und die Änderung des Agenten nachvollziehen kann.
- Verständnis kommt im Exposé nur als „möglicher Nebennutzen“ unter FF6 vor („Wer den Kontext selbst zusammenstellt, setzt sich dabei mit der Codebase auseinander und kennt sie hinterher womöglich besser“).
- Der Schwenk ist in 5.6 und 6.1 begründet (Probeläufe: automatischer Abruf deckt den Referenzkontext schon fast ganz).
- Zu tun: In 1.5 die Leitfrage so fassen, dass Verständnis vorkommt, oder nach der Leitfrage einen Satz ergänzen, dass die Studie ihren Schwerpunkt aus den Benchmark-Messungen ableitet (Verweis 5.6). Sonst beantwortet die Arbeit eine Frage, die in Kap. 1 nicht gestellt wird.

### A2 Das eigene Falsifikationskriterium greift

- [ ] Exposé, Abschnitt „Zuordnung“ (02_forschungsfragen.tex, letzter Absatz): „Bleibt der […] Ausschöpfungsgrad nahe null und zeigt die kuratierte Bedingung gegenüber der automatischen keinen Vorteil beim Anteil erfüllter Akzeptanzkriterien, so gilt die Annahme, dass menschliche Kuratierung die Kontextbereitstellung verbessert, als nicht gestützt. Dieser Fall wird als Ergebnis berichtet und nicht durch nachträgliche Änderung der Auswertung umgangen.“
- Ergebnis: alle 16 Agentenläufe bestehen Gate und Klickprobe, kein Unterschied C gegen D. Spielraum für die Kontextgüte war vorab schon klein (5.6, Tab. 6.2).
- Zu tun:
  - [ ] Den Satz in 1.5 behalten (er ist eine Stärke).
  - [ ] In 8.1 ausdrücklich sagen, dass dieser Fall eingetreten ist und die Annahme in diesem Sinn nicht gestützt ist.
  - [ ] Den Wechsel zur Verständnisfrage in 8.1 davon getrennt darstellen: als Frage, die vor der Studie aus den Probeläufen begründet wurde, nicht als Ersatz für das verfehlte Kriterium.

### A3 Stufe 1, FF2 und weitere geplante Teile sind entfallen

Das Exposé (03_methodik.tex) plant Teile, die nicht umgesetzt wurden. Der Betreuer kennt den Plan. Jede Abweichung braucht in der Arbeit einen Satz mit Grund (kein Sammelkapitel, Regel vom 26.10.: jeweils dort, wo das Thema steht).

- [ ] **Stufe 1 / Bedingung D′ / FF2.** Geplant: automatisch gegen den Referenzkontext optimierte Auswahl D′, Zerlegung in nur Entfernen, nur Ergänzen, nur Umsortieren, Ausschöpfungsgrad als Maß für FF2. Für den Fall „kein Spielraum“ sieht das Exposé vor: „das Aufgabenmaterial ist anzupassen, solange dafür noch Zeit bleibt.“ Tatsächlich wurde der Schwerpunkt der Studie geändert, nicht die Aufgaben. In der Thesis liefert FF2 nur noch den Referenzkontext (6.1). Grund nennen (Zeit? kleine Codebasis, Aufgaben aus dem Teamprojekt gebunden?). Ort: 5.6 oder 6.1, FF2 in 1.5 entsprechend umformulieren oder als nicht beantwortet kennzeichnen.
- [ ] **Stufe 3.** Geplant: Bedingungen A, B, C, D′ auf den drei Studienaufgaben, mehrfach, mit Akzeptanzkriterien, Schrittzahl, Tokenverbrauch, Dauer. Umgesetzt: Agentenmessung auf SWE-bench (5.5, nur Suchweg) und Probeläufe auf teamable. Ort: 5.1 oder 5.5.
- [ ] **Stufe 4, Nachfahren der D-Auswahlen.** Geplant: die kuratierten Auswahlen der Studie unter den Bedingungen der Stufe 3 mehrfach nachfahren, um Streuung der Agentenläufe und Streuung zwischen Personen zu trennen. Nicht umgesetzt. Ort: 6.6 oder 8.2.
- [ ] **Rangtest.** Exposé: „ein Rangtest für verbundene Stichproben wird ergänzend berichtet“. Thesis 6.6: kein statistischer Test. Ort: 6.6.
- [ ] **Unabhängige Prüfung des Referenzkontexts.** Exposé: „Für mindestens eine Aufgabe beurteilt der Betreuer den Referenzkontext unabhängig; der Grad der Übereinstimmung wird berichtet.“ Fand nicht statt und war nie abgestimmt (Betreuer hat dafür keine Zeit). Nicht als Planabweichung berichten. Unabhängig davon in 8.2 als Grenze nennen: Der Referenzkontext wurde von einer Person festgelegt und nicht von einer zweiten geprüft. Gilt für alle Maße der Kontextgüte und für die Schlüssel der Bögen.
- [ ] **Referenzkontext versioniert vor dem ersten Abruf.** Exposé verlangt das. Prüfen, ob es für #74 und E so war (Daten in 6.3: #74 am 12.09., E am 05.10.; erster Abruf auf E ebenfalls 05.10.). Wenn ja, in 6.3 einen Satz dazu.
- [ ] **Mechanismus „Kuratieren wirkt vor allem über Entfernen“.** Im Exposé als prüfbare Annahme formuliert („Wirkt allein das Ergänzen, ist der hier unterstellte Mechanismus widerlegt“). Mit den Exportdaten in 7.4 beantwortbar (Abwahlen gegen Hinzufügungen je Person). In 7.4 berichten und in 8.1 aufgreifen.
- [ ] **Projektkenntnis als untere Schranke.** Exposé: Effekt „als untere Schranke dessen zu lesen, was auf vertrautem Code erreichbar wäre“. Passt zu den Ergebnissen (schwache Programmierer, zweiter Sprint). In 8.2 aufgreifen.

### A4 Strukturproblem widerspricht sich im Exposé selbst

- [ ] 1.3 (Exposé 1.2) begründet das Strukturproblem mit Pusch u. a.: Systeme zerlegen den Graphen vor der Übergabe in flache Listen.
- Die Abgrenzung (Exposé 4, „Abgrenzung und Beitrag“) sagt selbst: Das Einebnen sei bei Pusch „eine Motivationsbehauptung, die die Autoren aus der Literatur weiterreichen, ohne sie selbst zu prüfen; sie wird hier deshalb nicht als Befund übernommen“.
- FF5 ergab keinen nachweisbaren Unterschied zwischen flacher Liste, Liste mit Herkunft, Baum und JSON (5.5).
- Die Traversierung ergänzte nur selten eine Gold-Datei (5.6: 1 von 21, 4 von 24).
- Zu tun:
  - [ ] 1.3 als offene Frage fassen: ob die Struktur bei der Übergabe etwas bringt, ist ungeprüft, und genau das prüft FF5. Dann ist der Nullbefund eine Antwort und kein gescheitertes Versprechen.
  - [ ] Den Satz in 1.1 „Dabei geht die im Graphen angelegte Beziehungsstruktur bei der Übergabe […] teilweise wieder verloren“ entsprechend abschwächen.
  - [ ] In 3.5 den Absatz zur Strukturerhaltung an den umgesetzten Stand anpassen: Die Gruppierung nach Traversierungsdistanz (dritter Bestandteil) ist entfallen (4.2, erste Abweichung). Die Übergabe ist jetzt JSON mit Verweis auf den Vorgänger und Kantenliste (4.5).

### A5 Aussagen, die nach den Ergebnissen nicht mehr stimmen

- [ ] **Schluss der Abgrenzung** (letzter Absatz vor dem Hinweis zur Aktualität): „…um durch eine verbesserte, strukturierte Kontextübergabe eine effizientere Lösung von Programmieraufgaben zu ermöglichen.“ Widerspricht den Ergebnissen direkt (FF5 ohne Unterschied, FF4 kein Unterschied C/D). Ersetzen durch eine Aussage über das, was der Ansatz ist (Auswahl vor der Übergabe sichtbar und veränderbar), nicht über seine Wirkung.
- [ ] **Neuheitsbehauptung** in 3.5: „…darin, dass der Beitrag der Strukturerhaltung erstmals bei identischem Knotensatz und identischem Feldbestand auf Quellcode isoliert geprüft wird.“ Prüfen, ob „erstmals“ haltbar ist. Außerdem hält die FF5-Messung den Feldbestand nicht vollständig gleich: Das JSON enthält keinen Ähnlichkeitswert und keine Commits und ordnet anders (5.5). Gleich sind nur Liste mit Herkunft und Baum. Satz entsprechend eingrenzen.
- [ ] **Zielsetzung** beschreibt das Konzept, nicht den umgesetzten Stand: Der Entwickler gibt vor, „welchen Abhängigkeiten gefolgt wird“ (Kantentypen, umgesetzt nicht wählbar), der Graph geht „in strukturierter Form“ samt Gruppierung an den Agenten. In 1.5 entweder auf den Stand bringen oder als Konzept kennzeichnen und auf die fünf Abweichungen in 4.2 verweisen.
- [ ] **Zielsetzung, letzter Satz**: „…prüft die Arbeit in einer kontrollierten Studie, die das kuratierte Retrieval mit einem rein automatischen vergleicht“, dort mit Blick auf „die Ergebnisse eines Coding-Agenten“. Die Studie misst vor allem Verständnis. Anpassen (A1).
- [ ] **FF4** nennt Lösungsqualität, Schrittzahl und Tokenverbrauch. Die Studie wertet nach 6.6 die Prüfliste aus. Schrittzahl und Tokenverbrauch: entweder in 7.5 aus den Transkripten berichten oder in 1.5 streichen. Die Regel „Akzeptanzkriterien vorrangig, Schritte und Tokens nachgeordnet“ kann bleiben.
- [ ] **FF5** fragt nach der Wirkung auf die „Aufgabenlösung“. Gemessen wurde das Auffinden der Fehlerstelle (Suchweg, nur Lesen, kein Patch). In 1.5 oder 5.5 benennen.
- [ ] **FF6** fragt nach Nachvollziehbarkeit, Kontrolle und Vertrauenswürdigkeit. Prüfen, ob Interview und SUS das abdecken (`jian2000trust` steht in der Bib, wird es eingesetzt?). Sonst FF6 auf Aufwand und Bewertung der Oberfläche eingrenzen.
- [ ] **Tabelle der Teilfragen** (Exposé Tab. „Teilfragen und die zugehörigen Vergleiche“) mit den Bedingungen A bis D′ und Stufen 1 bis 4: in dieser Form nicht übernehmen. Tab. 6.1 der Thesis ersetzt sie für die Studie. In 1.5 höchstens eine Zuordnung FF → Kapitel.
- [ ] **Annahme zum Hebel des Entfernens** stützt sich auf „dem Modell schadet weniger das Fehlende als das Mitgeführte“ (Liu, Du). Passt weiterhin, aber in der Studie war der Kontext bei #74 schon vollständig. In 8.1 einordnen.

## B. Literatur

### B1 OFFEN-Kästen aus dem Exposé sind noch offen

- [ ] **Belege für „auch etablierte graphbasierte Verfahren übergeben typisierte und gewichtete Strukturen“** (3.5). Fehlen in `bibliography.bib`: GraphRAG (Microsoft, Local Search), LightRAG (2024), PathRAG (Chen u. a., arXiv 2502.14902, AAAI 2026). Ohne sie bleibt die schwächste Stelle der Abgrenzung unbelegt.
- [ ] **Huang, Zhang, Mei, Ma: „Can LLMs Effectively Leverage Graph Structural Information through Prompts, and Why?“** (TMLR, arXiv 2309.16595). Fehlt in der Bib. Befund: Linearisieren ohne Strukturmarker ändert die Leistung kaum (71,1 gegen 70,9 Prozent). Nach dem FF5-Ergebnis besonders wertvoll: in 3.3 oder 3.5 als Gegenbefund nennen und in 8.1 zur Einordnung des Nullbefunds nutzen. Die Eingrenzung aus dem Exposé-Kasten (Kante als Homophilie-Proxy gegenüber Aufgabeninhalt bei Code, Strukturnutzen bei dünnem Knotentext) mitnehmen.
- [ ] **Formeffekte modellabhängig** (Exposé-Kasten zu FF5): He u. a. 2024 (arXiv 2411.10541), Sclar u. a., FormatSpread (ICLR 2024, arXiv 2310.11324). Fehlen in der Bib. In 8.2 als Gültigkeitsgrenze von FF5: Befund gilt für Sonnet 5, nicht allgemein.
- [ ] **Delegation und Einarbeitung**: Exposé FF6 kündigt an, den Vergleich mit der Einweisung in Entwicklungsteams „anhand der Literatur zu Delegation und Einarbeitung“ zu prüfen. Entweder Quelle ergänzen oder den Absatz streichen.

### B2 Veröffentlichte Fassungen statt Preprints

Fast alle Einträge sind `@misc` (arXiv). Wo es eine begutachtete Fassung gibt, diese zitieren. Zu prüfen mindestens:

- [ ] `jimenez2024swebench` (ICLR 2024)
- [ ] `yang2024sweagent` (NeurIPS 2024)
- [ ] `xia2024agentless` (FSE 2025?)
- [ ] `ouyang2024repograph` (ICLR 2025?)
- [ ] `liu2025codexgraph` (NAACL 2025?)
- [ ] `yao2023react` (ICLR 2023)
- [ ] `chen2021codex`, `peng2023copilot` (bleiben vermutlich Preprints)
- [ ] `liu2023lostmiddle` ist schon `@article` (TACL 2024), Jahr im Text ist 2024, prüfen ob Schlüssel und Jahr stimmen
- [ ] übrige 2025/2026-Preprints: Stand prüfen, ggf. als Preprint kennzeichnen

### B3 Fehlender Strang: Verständnis und Übervertrauen

- [ ] Für die neue Hauptfrage (Verständnis der Zusammenhänge) gibt es in Kap. 3 keine Literatur. Ergänzen, kurz (etwa 0,5 bis 1 Seite, in 3.4 oder als eigener Unterabschnitt):
  - Programmverständnis beim Lesen fremden oder generierten Codes
  - Review von KI-generiertem Code
  - Automation Bias, Übervertrauen in KI-Assistenten
- Anlass: Unter D seltener „weiß ich nicht“ (12 gegen 19), aber doppelt so viele falsche Antworten (12 gegen 6). Der Betreuer hat am 30.11. Befunde zur KI-Nutzung außerhalb der Forschungsfragen ausdrücklich begrüßt (Beispiel Lint-Aufgabe: Anweisung stand wörtlich überall, trotzdem falsch gelöst). Ohne Literatur lassen sich diese Befunde in 8.1 nicht einordnen.

### B4 Weitere Quellen

- [ ] Quelle für RAG fehlt (KLÄREN-Marker in 4.2). Exposé erklärt RAG in der Zielsetzung ohne Beleg. Eine Quelle für beide Stellen (z. B. Lewis u. a. 2020, NeurIPS).
- [ ] 2.2 und 2.3 sind neu und brauchen eigene Belege (Tokenizer/Kontextfenster; BM25 und Einbettungssuche: Robertson/Zaragoza und Manning sind schon da).

## C. Form

- [ ] Zeitform: Exposé im Futur und Plan („wird geprüft“, „soll“). Für Kap. 1 bis 3 auf Präsens beziehungsweise Bericht umstellen.
- [ ] Gedankenstriche `---` und `--` aus dem Exposé entfernen (FF1-Text in 1.5 hat sie noch, sichtbar im PDF).
- [ ] Begriffe an die Thesis angleichen:

| Exposé | Thesis |
| --- | --- |
| Codebase | Codebasis |
| Teilnehmende, Entwickler (in der Studie) | Probanden |
| Coding-Agents | Coding-Agent, Agent |
| Kuratierung | Kuratieren (prüfen, wo die Thesis welches Wort nutzt) |
| Retrieval | Abruf |
| Subgraph | Kontextblock, Kontext |
| Startknoten, Einstiegspunkte | Seeds |
| Bedingungen A bis D′ | A/B/C nur Kap. 5, C/D nur Studie |
| Schwellwert | Schnittgrenze |

- [ ] Englische Fachwörter im Exposé (Chunks, Ground Truth, Missing Recalls, thoughts) beim ersten Auftreten erklären oder ersetzen, wie in Kap. 4 bis 6.
- [ ] Lange Sätze des Exposés kürzen (Stil der Kap. 4 bis 6: kurze Sätze, ein Gedanke je Satz).
- [ ] Abschnitt „Einleitung“ der Abgrenzung (Exposé 4.1) entfällt als eigener Unterabschnitt, Inhalt in den Anfang von 3.5.
- [ ] Hinweis auf die Aktualität des Forschungsstands („spiegeln den Zeitpunkt wider, zu dem das Thema dieser Masterarbeit festgelegt wurde“) behalten, passt zum Beschluss vom 26.10. („Stand vom Anfang der Arbeit, wird nicht nachgezogen“).
- [ ] Die zwei Aussagen zu SWE-bench (Exposé: 2.294 Aufgaben aus zwölf Repositories) und Kap. 5 (SWE-bench Verified, 500 Aufgaben) auseinanderhalten, Verified in 2.1 oder 3.1 kurz einführen.
- [ ] Zahlen aus dem Exposé zu eigenen Messungen (FF5-Kasten: 118 von 3.350 Token) nicht übernehmen, die Thesis hat neuere Werte (Tab. 5.9).

## D. Neu zu schreiben

- [ ] 1.6 Aufbau der Arbeit (Gliederung hat sich geändert, Kap. 7 nur Nutzerstudie). Dazu Kennzeichnung der KI-Nutzung nach HTWG-Regel (siehe TODO.md, 6.4/1.6).
- [ ] 2.2 Token und Kontextfenster als relevante Währung (2 S.)
- [ ] 2.3 Semantische und lexikalische Suche (etwa 0,75 S.). Kap. 4 verweist für Einbettung und Cosinus schon auf 2.3.
- [ ] Verweise prüfen: Kap. 4 und 5 verweisen auf 1.2, 1.5, 2.1, 2.2, 2.3, 3.5. Jeder Verweis muss nach dem Einbau auf passenden Inhalt zeigen (Regel: unpassende Verweise in TODO.md unter „Verweise“).

## E. Was gut ist und bleiben soll

- Drei Stränge im Forschungsstand mit kritischer Einordnung je Strang. Abgrenzung zu Pusch, LinkQ und XGraphRAG (Kuratieren des Abrufs statt der Anfrage, vorab statt im Nachhinein).
- E1 bis E3 nach Hevner, mit dem Satz, dass ein verfehltes E3 aufschlussreicher wäre als seine Bestätigung.
- Offen benannte Annahme, dass ein Entwickler die Auswahl überhaupt verbessern kann, mit prüfbarem Mechanismus.
- Vorab festgelegtes Kriterium, wann die Annahme als nicht gestützt gilt (A2).
- Zuschnitt von FF5 auf gleichen Knotensatz und gleichen Feldbestand.
- Reaktivitätsproblem: passt direkt zu 5.5 (seltener zuerst Suche, kürzerer Weg zur Gold-Datei). In 1.2 kann ein Satz auf 5.5 vorausweisen.
