# Plan: FF5-Messung in die Thesis einbauen (Stand 04.12.)

Noch nichts eingebaut. Konzept geprüft durch Codex und einen unabhängigen Subagenten, Korrekturen sind eingearbeitet.
Quelle aller Zahlen: Werkzeug-Repo `docs/eval-2026-11-26-ff5-messung.md` (Befund), Tokenzahlen aus der Nachzählung vom 04.12. (Abschnitt 6).

## 1. Aussage der Messung

- Ob der Agent einen Kontextblock bekommt, macht einen Unterschied: ohne Block beginnt er auf der Messmenge bei 17 von 21 Aufgaben mit einer Suche, mit Block bei 6 bis 8. Er erreicht die Gold-Datei mit weniger Aufrufen. Gefunden wird am Ende dasselbe. Wiederholt das Ergebnis von AP8 mit neuen Blöcken.
- In welcher Form er ihn bekommt, macht keinen nachweisbaren Unterschied: Liste mit Herkunft gegen Baum (Kern von FF5) nein, flache Liste gegen Liste mit Herkunft nein, JSON nein (ein Einzeltreffer auf der Messmenge, auf der Holdout-Menge nicht).
- Die Literatur beschreibt den Verlust der Struktur als Problem, prüft ihn aber nicht isoliert. Diese Messung prüft ihn isoliert und kann den erwarteten Vorteil nicht nachweisen.
- Reichweite: nur Lokalisieren (nicht Lösen), nur Sonnet 5, ein Lauf je Aufgabe, flache Bäume, auch die Listen enthielten die Kanten.

## 2. Entscheidungen (Autor, 04.12.)

- [x] Ort: 5.3, nach AP8, Zwischenüberschrift ohne Nummer `\subsection*{Form der Übergabe (FF5)}`
- [x] Sprechende Namen statt N/L/F/T/J (ohne Kontext, flache Liste, Liste mit Herkunft, Baum, JSON; geändert 06.12., vorher "Liste ohne Weg" und "Liste mit Weg"). Buchstaben nur im Anhang für die Serien
- [x] Kleine Tabelle in 5.3
- [x] Durchsickern (Fehlerberichte nennen die Gold-Datei) weglassen, wie bei AP8
- [x] Tokens mit Haiku 4.5 nachgezählt (Abschnitt 6)
- [x] In 8.1 gegen die Literatur stellen: „mit meiner Messung nicht nachweisbar, obwohl die Literatur es erwarten lässt“
- [ ] Literatur zu Formeffekten (He et al. 2024, Sclar et al. 2024): erst prüfen, dann entscheiden (Abschnitt 5)

## 3. Roter Faden

In 5.3:
1. AP8 wie bisher. Absatz „mehrfaches Testen“ (05_benchmark.tex Z. 517) vor den B/C-Absatz ziehen, damit AP8 geschlossen ist.
2. B gegen C kurz, beantwortet FF5 nicht (Text 4.1).
3. Zwischenüberschrift, dann FF5-Messung: Aufbau → Panne kurz → Ergebnis Liste mit Herkunft gegen Baum zuerst → Herkunftsangabe → JSON → Vergleich mit „ohne Kontext“ als Beleg, dass die Messung Unterschiede erkennen kann → Einordnung.
4. Agentenanfrage und teamable-Läufe wie bisher, Schlussabsatz um einen Satz ergänzt.

Über das Kapitel hinaus:
- 5.6 und Vorspann Kapitel 5: FF5 nur als Befund, **nicht** als Grund für den Schwerpunkt der Studie. Das Design stand am 19.10., die Messung lief am 26.11. nach der Studie.
- 8.1: FF5 gegen die Literatur (Text 4.11).
- 9.1 ein Satz zum Beitrag, 9.2 Ausblick (tiefere Bäume, weitere Modelle, Wiederholungen).

## 4. Formulierungen

Stil: keine Semikolons, kein erklärendes „also“, konkrete Zahlen. Neues rot im `ungelesen`-Block.

### 4.1 5.3, Ende AP8 (ersetzt Z. 514)

> Forschungsfrage FF5 (Abschnitt~\ref{sec:forschungsfragen}) fragt, ob eine strukturierte Übergabe desselben Knotensatzes dem Agenten mehr hilft als eine flache Liste. Der Vergleich von B und C beantwortet sie nicht. Beide Listen enthielten dieselben Knoten und Kanten und unterschieden sich in der Reihenfolge, in der Rangangabe und im Ort der Kanten. In beiden standen die Knoten auf einer Ebene, und kein Nachbar nannte den Knoten, über den er erreicht wurde. Von den 30 Vorzeichentests zwischen B und C lagen zwei unter $p = 0{,}05$, beide bei Sonnet auf der Messmenge. Mit C brauchte Sonnet dort bei 14 Aufgaben weniger Suchen als mit B, bei drei mehr und bei vier gleich viele ($p = 0{,}0127$). Bei der Gesamtzahl der Werkzeugaufrufe stand es 13 zu 2 bei sechs gleichen ($p = 0{,}0074$). In den übrigen fünf Messreihen lag kein Test unter dieser Schwelle.

### 4.2 5.3, Aufbau

> Für FF5 wurde deshalb am 26.11.2026 eine eigene Messung durchgeführt, nach den Sitzungen der Nutzerstudie und unabhängig von ihr. Agent, Werkzeuge, Zuggrenze und Aufgaben blieben gleich, ebenso die fünf Größen zum Suchweg. Gemessen wurde nur mit Sonnet~5 und mit einem Lauf je Aufgabe und Bedingung. Die Kontextblöcke entstanden neu, mit dem Abrufcode der Studie und dem Fehlerbericht als Anfrage. Jeder Block enthielt 30 Knoten, davon sieben Seeds.
>
> Aus demselben Abruf entstanden je Aufgabe vier Fassungen. Die flache Liste führte jeden Knoten mit Datei, Zeilen, Beschreibung und Hop-Tiefe und sammelte die Kanten am Ende. Die Liste mit Herkunft nannte zusätzlich bei jedem Nachbarn den Knoten, über den er erreicht wurde. Der Baum enthielt dieselben Angaben, rückte aber jeden Nachbarn unter diesen Knoten ein. Beide Markdown-Fassungen stammen aus einer für die Messung angepassten Kopie der Darstellung aus Abschnitt~\ref{sec:betriebsmodi}. Die vierte Fassung war das JSON der Nutzerstudie, dessen Legende hier im Prompt stand statt in der Werkzeugbeschreibung. Es unterscheidet sich auch in einzelnen Feldern und in der Reihenfolge. In der fünften Bedingung erhielt der Agent keinen Kontextblock.
>
> Den Schnitt von FF5 trifft der Vergleich von Liste mit Herkunft und Baum. Beide enthalten dieselben Knoten, dieselben Angaben und dieselben Kanten, nur die Anordnung ist verschieden. Der Vergleich der beiden Listen zeigt, ob es hilft, den Weg am Knoten auszuschreiben. Hop-Tiefe und Kantenliste standen in allen Fassungen.

### 4.3 5.3, Panne (Pflicht nach CLAUDE.md, Zeiten und Prüfung in den Anhang)

> Die Bedingung ohne Kontextblock war nicht geplant. An ihrer Stelle sollte im ersten Durchgang die flache Liste stehen, die den Agenten durch einen Fehler im Messskript in keinem der 33 Läufe erreichte. Aufgefallen ist das bei der Prüfung der gespeicherten Prompts, nachdem eine erste Auswertung den Unterschied fälschlich der Herkunftsangabe zugeschrieben hatte. Die 33 Läufe gingen danach als Bedingung ohne Kontext in die Auswertung ein, und die flache Liste wurde am selben Tag mit denselben gespeicherten Blöcken nachgeholt.

### 4.4 5.3, Tabelle

```latex
\begin{table}[H]
  \centering
  \caption{Messung zur Form der Übergabe vom 26.11.2026 mit Sonnet~5, ein Lauf je Aufgabe und Bedingung. Tokens: mittlere Größe des Kontextblocks auf der Messmenge, gezählt mit Haiku~4.5, JSON ohne die Legende (mit Legende 4.941). Zuerst Suche: Aufgaben, in denen der erste Aufruf eine Suche war. Bis Gold-Datei: mittlere Zahl der Aufrufe, nur Läufe, die eine Gold-Datei erreichten.}
  \label{tab:ff5}
  \footnotesize
  \begin{tabular}{@{}lrrrrr@{}}
    \toprule
    & & \multicolumn{2}{c}{Messmenge (21)} & \multicolumn{2}{c}{Holdout-Menge (12)} \\
    \cmidrule(lr){3-4}\cmidrule(l){5-6}
    Bedingung & Tokens & zuerst Suche & bis Gold-Datei & zuerst Suche & bis Gold-Datei \\
    \midrule
    Liste mit Herkunft  & 4.507 &  7 & 2,4 &  2 & 1,3 \\
    Baum           & 3.702 &  6 & 1,9 &  3 & 1,4 \\
    flache Liste & 3.839 &  8 & 2,5 &  3 & 1,2 \\
    JSON           & 4.130 &  8 & 2,6 &  3 & 1,3 \\
    ohne Kontext   & --    & 17 & 3,0 & 10 & 2,3 \\
    \bottomrule
  \end{tabular}
\end{table}
```

### 4.5 5.3, Ergebnis

> Zwischen Liste mit Herkunft und Baum lag keiner der zehn Vorzeichentests unter $p = 0{,}05$. Den Agenten unterschied in beiden Aufgabenmengen weder, wie oft er mit einer Suche begann, noch wie schnell er die Gold-Datei erreichte (Tabelle~\ref{tab:ff5}). Auch die Herkunftsangabe am Knoten änderte nichts Nachweisbares, der kleinste p-Wert zwischen den beiden Listen lag bei 0,125. Von den 60 Vergleichen zwischen den vier Fassungen lag einer unter $p = 0{,}05$. Mit JSON las der Agent auf der Messmenge die Startzeile einer geänderten Funktion bei sechs Aufgaben später als mit der flachen Liste und bei keiner früher ($p = 0{,}031$). Auf der Holdout-Menge zeigte sich das nicht ($p = 1{,}0$).
>
> Dass die Messung trotz eines Laufs je Aufgabe Unterschiede erkennt, zeigt der Vergleich mit der Bedingung ohne Kontextblock. Ohne Block begann der Agent auf der Messmenge bei 17 von 21 Aufgaben mit einer Suche, mit den vier Fassungen bei sechs bis acht. Auf der Holdout-Menge waren es zehn von zwölf gegen zwei bis drei. Alle acht Vergleiche lagen unkorrigiert unter $p = 0{,}05$. Bis zur Gold-Datei oder zur Startzeile einer geänderten Funktion brauchte er mit jeder Fassung weniger Aufrufe, und in jeder Aufgabenmenge lag dafür mindestens einer der beiden Tests unter dieser Schwelle. Wie oft er eine Gold-Datei öffnete, lag in allen Bedingungen nahe beieinander, bei 19 bis 20 von 21 und 11 bis 12 von 12 Aufgaben. Das Ergebnis der Hauptmessung zeigt sich damit auch mit den neuen Kontextblöcken.

### 4.6 5.3, Einordnung

> Für FF5 heißt das: Ob der Agent einen Kontextblock erhält, verändert seinen Suchweg. Ob darin der Weg zu jedem Knoten steht und ob die Knoten als Liste, Baum oder JSON ankommen, machte beim Lokalisieren der Fehlerstelle keinen nachweisbaren Unterschied. Ausgeschlossen sind kleine Unterschiede damit nicht. Zudem waren die Bäume flach. 73~Prozent der Nachbarn lagen einen Hop von einem Seed entfernt, und 70~Prozent der ersten Wegschritte verbanden eine Funktion mit ihrer Datei, die auch jede Liste am Knoten nennt. Auch in der flachen Liste standen 555 von 622 Wegschritten als Kante am Ende des Blocks. Ob tiefere Bäume oder eine vollständige Lösung der Aufgabe etwas ändern, prüft die Messung nicht.

### 4.7 5.3, Schlussabsatz (Z. 527)

> In der Hauptmessung suchte der Agent mit Kontextblock weniger, bis er die erste Gold-Datei öffnete. Über den gesamten Lauf ließ sich in keinem der zwölf Vergleiche mit A ein Rückgang der Werkzeugaufrufe nachweisen. In welcher Form der Block übergeben wird, spielte in der Messung vom 26.11. keine nachweisbare Rolle. Abschnitt~\ref{sec:hard-slice} untersucht …

### 4.8 5.1 (Z. 226–228)

- „… zeigt, ob es auf die Darstellung ankommt.“ → „… zeigt, ob es auf die Anordnung der Knoten ankommt.“ (nicht optional, sonst widerspricht 5.3)
- Nach dem Absatz mit den 891 Läufen:
> Eine eigene Messung mit Sonnet~5 vergleicht für FF5 außerdem eine Liste und einen Baum mit denselben Angaben (Abschnitt~\ref{sec:agentenverhalten}).
- Bei den Rollen der Messungen (Z. 236) einordnen: Entwicklungsmessung, nicht vorregistriert.

### 4.9 4.5 (04_werkzeug.tex Z. 376)

- „In den Kontextblöcken dieser Messungen fehlte die Einrückung“ → „In den Kontextblöcken der Hauptmessung …“
- Ab „Zwischen den beiden Markdown-Darstellungen B und C …“ bis Absatzende samt Fußnote ersetzen:
> Die Entscheidung für JSON fiel vor der Messung, die es mit einer Liste und einem Baum derselben Knoten verglich. Im Suchweg des Agenten zeigte sich dort kein nachweisbarer Unterschied zwischen den Formen (Abschnitt~\ref{sec:agentenverhalten}). Ohne die Legende, die in der Studie in der Werkzeugbeschreibung steht, war das JSON im Mittel rund 12~Prozent länger als der Baum (4.130 gegen 3.702 Tokens).
- Kürzt Kapitel 4 (AP8-Fußnote fällt weg, steht in 5.3).

### 4.10 6.1 (06_nutzerstudie.tex Z. 121)

Ersetzen ab „FF5 fragt nach …“ bis „FF5 bleibt damit unbeantwortet.“:
> FF5 fragt nach einer strukturierten gegenüber einer flachen Übergabe desselben Knotensatzes. Eine eigene Agentenmessung nach der Studie untersucht das für das Lokalisieren von Fehlern (Abschnitt~\ref{sec:agentenverhalten}). Zwischen Liste, Baum und JSON zeigte sich dort kein nachweisbarer Unterschied. Die Studie verwendet in beiden Bedingungen das JSON aus Abschnitt~\ref{sec:betriebsmodi}.

### 4.11 8.1, FF5 gegen die Literatur

> Das Strukturproblem (Abschnitt~\ref{sec:strukturproblem}) beruht auf der Annahme, dass ein Modell die Beziehungen zwischen den Knoten besser nutzt, wenn die Übergabe sie erhält. \textcite{pusch2026hitlkgqa} beschreiben das Einebnen des Graphen zu einer flachen Liste als Schwäche graphbasierter Systeme, prüfen diese Annahme aber nicht für sich. RepoGraph vergleicht zwei Formen desselben Teilgraphen, ungekürzt und von einem Sprachmodell zusammengefasst~\parencite{ouyang2024repograph}. Dabei ändert sich aber auch der Inhalt. \textcite{huang2024graphprompts} ließen ChatGPT wissenschaftliche Artikel mit und ohne Angaben zur Graphstruktur zuordnen. Der Anteil richtiger Zuordnungen unterschied sich nur um 0,2 bis 1,8~Prozentpunkte. Die Messung in Abschnitt~\ref{sec:agentenverhalten} vergleicht verschiedene Formen bei gleichem Knotensatz und einem Coding-Agenten. Bei gleichem Knotensatz ließ sich dort kein Vorteil der strukturierten Übergabe nachweisen. Weder die Angabe des Wegs an jedem Knoten noch die Anordnung als Baum veränderte, wie schnell der Agent die Fehlerstelle fand. Ob der Agent überhaupt einen Kontextblock erhielt, veränderte seinen Suchweg dagegen deutlich. Die Erwartung aus der Literatur bestätigt sich damit für das Lokalisieren mit Sonnet~5 nicht. Widerlegt ist sie nicht, denn die Bäume waren flach und auch die Listen enthielten die Kanten zwischen den Knoten.

Optional, nur wenn Abschnitt 5 geprüft ist:
> Dazu passt, dass Unterschiede durch die Formatierung eines Prompts bei stärkeren Modellen deutlich kleiner ausfallen als bei schwächeren~\parencite{he2024promptformat,sclar2024formatspread}.

Weitere Punkte für 8.1 (Stichpunkte, noch kein Text):
- Den Weg zu einem Knoten braucht in diesem Aufbau nachweisbar nicht der Agent. Wenn er nützt, dann dem Menschen, der den Kontext prüft (E1, E3). Als Deutung formulieren, nicht als Ergebnis.
- Chronik der Fragestellung (08_diskussion.tex Z. 10) um 23.11. (Fehler in B/C erkannt) und 26.11. (FF5-Messung) ergänzen.

## 5. MUSS GEPRÜFT WERDEN: Literatur zu Formeffekten

Stehen im Exposé nur als OFFEN-Notiz (`Expose/Expose_v4/sections/02_forschungsfragen.tex` Z. 72), nicht zitiert, in keiner .bib. Die Zahlen aus der Notiz sind nicht am Original geprüft.

- [ ] **He et al. 2024**, „Does Prompt Formatting Have Any Impact on LLM Performance?“, arXiv 2411.10541. Laut Notiz: GPT-3.5-turbo schwankt je nach Format um bis zu 40 %, GPT-4 deutlich robuster. Prüfen: Autoren, Jahr, Venue (nur arXiv?), Zahl und genaue Aussage, ob es um Format des ganzen Prompts geht und ob das auf Kontextblöcke übertragbar ist.
- [ ] **Sclar et al. 2024**, „Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design“ (FormatSpread), ICLR 2024, arXiv 2310.11324. Laut Notiz: bis zu 76 Accuracy-Punkte Spanne durch reine Oberflächenvariation. Prüfen: Titel, Zahl, bei welchen Modellen, ob dort auch gesagt wird, dass stärkere Modelle robuster sind (sonst den Satz in 4.11 nur auf He et al. stützen).
- [ ] Danach BibTeX-Einträge in `Thesis/bibliography.bib` (Schlüssel `he2024promptformat`, `sclar2024formatspread` sind nur Platzhalter).
- [ ] Entscheiden, ob der Satz in 8.1 aufgenommen wird. Er ist eine mögliche Erklärung, kein Beleg: Die Messung hat nur ein Modell und kann den Einfluss der Modellstärke selbst nicht zeigen.

Ebenfalls prüfen, bevor 4.11 eingebaut wird:
- [ ] pusch2026hitlkgqa: Steht dort wirklich nur die Beschreibung des Problems und kein eigener Vergleich flach gegen strukturiert? (Exposé Z. 67 sagt es so.)
  - Erster Befund 06.12. (Volltextsuche im PDF, nicht vollständig gelesen): S. 2 „Linearised triples erase graph structure.“ Passt zum Entwurf 4.11. Ob es keinen eigenen Vergleich gibt, ist noch offen.
- [x] ouyang2024repograph: Ist die Aussage „verändern Abruf und Übergabeform zugleich“ für RepoGraph haltbar?
  - Erster Befund 06.12.: **So nicht haltbar.** RepoGraph vergleicht selbst Übergabeformen desselben abgerufenen Teilgraphen, Abschnitt 5.2, Tabelle 4 auf S. 9 (Varianten in Anhang B.1, S. 18): Ego-Graph „flatten“ (flach in den Prompt) gegen „summ.“ (vorher vom LLM zusammengefasst), je mit 1 und 2 Hops. Resolve rate 1-hop + flatten 29,67, 1-hop + summ. 28,33, 2-hop + flatten 26,00, 2-hop + summ. 28,67. Tokens 2.310,7 / 717,5 / 10.505,3 / 1.229,2. Die Autoren deuten das flache 2-Hop-Ergebnis als Folge der Kontextlänge.
  - [x] Satz in 4.11 umformuliert, Huang et al. aus 3.5 ergänzt (02.01.)
  - Für 4.11 heißt das: RepoGraph prüft die Form der Übergabe durchaus, aber flach gegen zusammengefasst, nicht strukturiert gegen flach bei gleichem Inhalt (die Zusammenfassung verändert den Inhalt). Satz im Entwurf entsprechend umformulieren, bevor 8.1 geschrieben wird.

## 6. Nachzählung Tokens (04.12.)

Messmenge, 21 Aufgaben, `eval/token-count.js` über claude.exe 2.1.322 mit Haiku 4.5 (eingefrorenes 2.1.251 liegt nicht auf diesem Rechner, der Tokenizer hängt am Modell), Grundlast 8.795 abgezogen.

| Fassung | Tokens Haiku | alte Schätzung (3,8 Zeichen/Token) |
|---|---:|---:|
| flache Liste | 3.839 | 2.711 |
| Liste mit Herkunft | 4.507 | 3.149 |
| Baum | 3.702 | 2.640 |
| JSON ohne Legende | 4.130 | 3.251 |
| JSON mit Legende (wie im Prompt) | 4.941 | 4.117 |

- JSON ohne Legende gegen Baum: +12 %, wie die bisherige Zahl in 4.5 (4.130 gegen 3.682). Die 56 % im Befund kamen aus der Schätzung und der mitgezählten Legende.
- [x] Als Beleg im Werkzeug-Repo abgelegt (04.12.): `eval/results-ff5-sonnet-20261126j/tokens-haiku/` mit README.md, TOKEN-COUNT.md, token-count.csv, prep.js. Noch nicht committet (Autor).
- [ ] Zeile im Anhang D.
- [ ] Im Befund `docs/eval-2026-11-26-ff5-messung.md` die Blockgrößen als Schätzung kennzeichnen oder die Haiku-Zahlen nachtragen.

## 7. Weitere Stellen nach dem Einbau

Fließtext:
- [ ] 5.3 Einstieg (Z. 471): Halbsatz zur Frage nach der Form
- [ ] 5.5 (Z. 736): „der Vergleich der Kontextblöcke in 5.3 liefen vor der Umstellung“ → „die Hauptmessung zum Agentenverhalten …“, FF5-Messung als Lauf auf neuem Stand ergänzen
- [ ] Vorspann Kapitel 5 (Z. 89) und 5.6: FF5 nicht als Grund für das Studiendesign
- [ ] 7.1: FF5 in die Zeile „Agentenverhalten“, keine sechste Zeile
- [ ] 8.2 (Z. 43): „Wiederholte automatisierte Läufe mit verschiedenen Arten von Kontext wurden nicht durchgeführt“ auf kuratiert gegen automatisch begrenzen
- [ ] 9.1 und 9.2 (siehe Abschnitt 3)
- [ ] Falls 3.5 die Neuheitsbehauptung des Exposés übernimmt („erstmals isoliert geprüft“, 01_problemstellung Z. 125), dort den Nullbefund nennen
- [ ] Kosten (22,31 USD) nur im Anhang, sonst Widerspruch zur Kostenbegründung für Stufe 3 (6.1 Z. 96, 8.2 Z. 43)
- [ ] Anhang D: „Die Agentenmessung besteht aus sechs Serien“ (anhang.tex Z. 308, 387) → „Hauptmessung“. Eigene Tabelle für `results-ff5-sonnet-20261126j` und `results-ff5-holdoutsonnet-20261126j`: Codestände 4f57d3d (Blöcke), 3e23755 (Korrektur, flache Liste), cbd20df/cda6f6b (Ergebnisse), Binary 8d1229a28128, Zeitablauf (ohne Kontext 6–7 h, flache Liste 8–11 h nach den übrigen), Kosten, Buchstaben N/L/F/T/J
- [x] Branch `ff5Messung` pushen: nicht nötig. Die Commits 4f57d3d, 3e23755, cbd20df und cda6f6b liegen auf `studienmodus` und auf `origin/studienmodus` (geprüft 04.12.). Im Anhang deshalb `studienmodus` als Branch nennen
- [ ] Ordner `eval/results-ff5-sonnet-20261126j/tokens-haiku/` committen und pushen (Autor)

Kommentare, die danach falsch sind:
- [ ] 06_nutzerstudie.tex Z. 52–53, 96 und **Z. 61** (Grenzenliste für 8.2: „FF5 bleibt ohne eigenen Vergleich“)
- [ ] 05_benchmark.tex Z. 38, 448, 452, 455, 515, Z. 74 (Grenzen für 8.2 um FF5 ergänzen)
- [ ] 04_werkzeug.tex Z. 377–378
- [ ] TODO.md Z. 16, 21, 228–240, 264 abhaken
