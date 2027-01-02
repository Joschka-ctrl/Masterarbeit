# Quellenprüfung zu Kapitel 2

Geprüft sind alle 134 Sätze der überarbeiteten Fassung von [Kapitel 2](chapters/02_grundlagen.tex), alle 17 darin zitierten Einträge der [Thesis-Bibliografie](bibliography.bib) und die Fundstellen in den zugehörigen lokalen PDFs. Die Zeilennummern beziehen sich auf die LaTeX-Datei. Die Satznummer beginnt in jedem Absatz bei 1. Seitenangaben bezeichnen die Seite ab Beginn der lokalen PDF-Datei, sofern ausdrücklich keine Druckseite oder Abschnittsnummer angegeben ist.

## Wichtigste Befunde

- **Z. 38 und 41, Versuchsaufbau:** Die 40 Züge und die Beschränkung auf Glob, Grep und Read stehen in Abschnitt 5.5 bei der Hauptmessung. Die zusätzlichen Läufe zu den Studienaufgaben nutzten auch die Shell und erlaubten Codeänderungen.
- **Z. 41, Suchbedarf:** Wenn der Aufgabentext die Stelle offenlässt, kann der Agent sie aus dem übergebenen Kontext entnehmen. Den Suchbedarf an den Kenntnisstand des Agenten knüpfen.
- **Z. 77, Zähleinheit:** „Jeder Schritt beginnt mit einem Aufruf des Sprachmodells“ setzt Schritt und Modellaufruf gleich. Der folgende Satz über SWE-agent und das Rechenbeispiel verwenden bereits den konkreten Modellaufruf als Einheit.
- **Erledigt in der überarbeiteten Fassung:** Der Einstieg grenzt die Aussagen zu Texteingabe und Textausgabe ein. Die Beschreibung der Messaufgaben ist auf SWE-bench Verified zugeschnitten. Die Sätze zu semantischer Suche, Training, Rangfusion und zur RAG-Bezeichnung sind gedeckt.
- **Bibliografie:** Manning ist als Buch von 2008 korrekt erfasst. Das lokale PDF ist die Online-Entwurfsfassung vom 1. April 2009. Für SWE-bench, SWE-agent, Agentless und Raggy gibt es veröffentlichte Fassungen. Die vorhandenen arXiv-Einträge lassen sich als Verweise auf die geprüften Fassungen verwenden.
- **Abrufdaten:** Alle fünf PDF-Ausdrucke wurden laut PDF-Metadaten am 2. Januar 2027 erstellt. Die aktualisierten Abrufdaten für Neo4j und OpenAI passen zu den Ausdrucken. Neo4j verweist auf den aktuellen Pfad.

## BibTeX und lokale Originale

Alle 17 Schlüssel sind in der eingebundenen Bibliografie vorhanden. Die lokalen Dateien liegen in [Expose/Expose_v4/pdfLiteratur](../Expose/Expose_v4/pdfLiteratur/). Darunter sind zwölf Werkfassungen und fünf PDF-Ausdrucke der jeweiligen Original-Webseite. Bei den Online-Einträgen bezeichnet `urldate` den Zugriffstag. Die PDF-Erstellungsdaten wurden mit `pdfinfo` geprüft. Der Preis-Ausdruck weist den 2. Januar 2027 zusätzlich im Fußbereich aus.

| Schlüssel und Bib-Zeile | Lokale Datei und Fassung | Metadatenabgleich |
|---|---|---|
| [yang2024sweagent](bibliography.bib#L10) | [PDF](../Expose/Expose_v4/pdfLiteratur/yang2024sweagent.pdf), arXiv v3 | Titel, Autoren, Jahr, ID und Fachklasse passen. Die referenzierte arXiv-Fassung von 2024 ist korrekt. Veröffentlichte Fassung in *Advances in Neural Information Processing Systems* 37 mit DOI `10.52202/079017-1601`. [arXiv](https://arxiv.org/abs/2405.15793v3), [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2024/hash/5a7c947568c1b1328ccc5230172e1e7c-Abstract-Conference.html) |
| [jimenez2024swebench](bibliography.bib#L22) | [PDF](../Expose/Expose_v4/pdfLiteratur/jimenez2024swebench.pdf), arXiv v3 mit ICLR-Kopf | Titel, Autoren, ID und Fachklasse passen. 2024 ist das Konferenzjahr und das Jahr der lokalen Revision. Die erste arXiv-Fassung erschien 2023. Ein Konferenzeintrag kann ICLR 2024 ergänzen. [arXiv](https://arxiv.org/abs/2310.06770v3), [ICLR-Fassung](https://openreview.net/pdf?id=VTF8yNQM66) |
| [xia2024agentless](bibliography.bib#L34) | [PDF](../Expose/Expose_v4/pdfLiteratur/xia2024agentless.pdf), arXiv v2 | Die Angaben passen zum Preprint. Bei einem Wechsel auf die publizierte Fassung ändern sich Titel und Jahr zu *Demystifying LLM-Based Software Engineering Agents* (2025), DOI `10.1145/3715754`. [arXiv](https://arxiv.org/abs/2407.01489v2), [FSE 2025](https://conf.researchr.org/details/fse-2025/fse-2025-research-papers/85/Demystifying-LLM-based-Software-Engineering-Agents) |
| [li2026contextbench](bibliography.bib#L45) | [PDF](../Expose/Expose_v4/pdfLiteratur/li2026contextbench.pdf), arXiv v3 | Titel, alle zehn Autoren in der richtigen Reihenfolge, Jahr, ID und Fachklasse stimmen. [arXiv](https://arxiv.org/abs/2602.05892v3) |
| [romerolauro2025raggy](bibliography.bib#L284) | [PDF](../Expose/Expose_v4/pdfLiteratur/romerolauro2025raggy.pdf), arXiv v1 | Titel, Autorenfolge, Jahr, ID und Fachklasse passen. Das Titelblatt nennt „Aditya G. Parameswaran“, der Bib-Eintrag folgt der kürzeren Namensform im arXiv-Katalog. CHI 2026 führt die publizierte Fassung unter *RAG Without the Lag: Enabling “What-If” Analysis for Retrieval-Augmented Generation Pipelines*, DOI `10.1145/3772318.3790874`. [arXiv](https://arxiv.org/abs/2504.13587), [CHI-Eintrag](https://hcirxiv.org/2026.chi.595/) |
| [robertson2009bm25](bibliography.bib#L346) | [PDF](../Expose/Expose_v4/pdfLiteratur/robertson2009bm25.pdf), Zeitschriftenfassung | Titel, Autoren, Jahr, Band 3, Heft 4, S. 333–389 und DOI stimmen mit dem Kopf des Originals überein. Das heutige Emerald-Portal zeigt für dieselbe DOI abweichend Band 4, Heft 1–2. Maßgeblich für den Eintrag ist die Originalzählung. [Originalsatz](https://www.ccs.neu.edu/home/vip/teach/IRcourse/IR_surveys/robertson_foundations.pdf), [Emerald](https://doi.org/10.1561/1500000019) |
| [cormack2009rrf](bibliography.bib#L357) | [PDF](../Expose/Expose_v4/pdfLiteratur/cormack2009rrf.pdf), Autorenfassung mit eigener Seitenzählung | Autoren, Titel, Tagung, Jahr, Verlag, DOI und Proceedings-Seiten 758–759 stimmen. Die lokale PDF-Seite 1 entspricht der Fundstelle auf der ersten Seite des Beitrags. [DBLP](https://dblp.org/rec/conf/sigir/CormackCB09.html), [Autorenfassung](https://cormack.uwaterloo.ca/cormack/cormacksigir09-rrf.pdf) |
| [manning2008ir](bibliography.bib#L367) | [PDF](../Expose/Expose_v4/pdfLiteratur/manning2008ir.pdf), Online-Entwurf vom 01.04.2009 | Autoren, Titel, Verlag, Jahr und ISBN stimmen für das Buch von 2008. Bei Seitenzitaten die geprüfte Fassung kenntlich machen oder Abschnittsnummern verwenden. [Cambridge University Press](https://www.cambridge.org/highereducation/books/introduction-to-information-retrieval/669D108D20F556C5C30957D63B5AB65C) |
| [neo4jvector](bibliography.bib#L443) | [PDF-Ausdruck](../Expose/Expose_v4/pdfLiteratur/neo4jvector.pdf) des Cypher Manual | Autor und Seitentitel stimmen. Die URL verwendet den aktuellen Pfad `search-indexes`. Das Abrufdatum passt zum lokalen Ausdruck vom 02.01.2027. [Cypher Manual](https://neo4j.com/docs/cypher-manual/current/indexes/search-indexes/vector-indexes/) |
| [openai2024sweverified](bibliography.bib#L520) | [PDF-Ausdruck](../Expose/Expose_v4/pdfLiteratur/openai2024sweverified.pdf) der Ankündigung | Autor, Titel, URL und Veröffentlichungsdatum 13.08.2024 stimmen. Die Seite kennzeichnet den 24.02.2025 als Aktualisierungstag. Das Abrufdatum passt zum lokalen Ausdruck vom 02.01.2027. [OpenAI](https://openai.com/index/introducing-swe-bench-verified/) |
| [lewis2020rag](bibliography.bib#L610) | [PDF](../Expose/Expose_v4/pdfLiteratur/lewis2020rag.pdf), NeurIPS-Fassung | Titel, alle zwölf Autoren, Band 33, Jahr, Verlag und S. 9459–9474 stimmen. Die eingetragene PDF-URL gehört zum Beitrag. [NeurIPS](https://proceedings.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html) |
| [sennrich2016bpe](bibliography.bib#L625) | [PDF](../Expose/Expose_v4/pdfLiteratur/sennrich2016bpe.pdf), ACL-Tagungsfassung | Titel, Autoren, Band, Jahr, Verlag, S. 1715–1725 und DOI stimmen. [ACL Anthology](https://aclanthology.org/P16-1162/) |
| [karpukhin2020dpr](bibliography.bib#L635) | [PDF](../Expose/Expose_v4/pdfLiteratur/karpukhin2020dpr.pdf), EMNLP-Tagungsfassung | Titel, Autorenfolge, Tagung, Jahr, Verlag, S. 6769–6781 und DOI stimmen. Die Schreibweise Oğuz im Bib-Eintrag entspricht dem Titelblatt. [ACL Anthology](https://aclanthology.org/2020.emnlp-main.550/) |
| [reimers2019sbert](bibliography.bib#L645) | [PDF](../Expose/Expose_v4/pdfLiteratur/reimers2019sbert.pdf), EMNLP-IJCNLP-Tagungsfassung | Titel, Autoren, Tagung, Jahr, Verlag, S. 3982–3992 und DOI stimmen. [ACL Anthology](https://aclanthology.org/D19-1410/) |
| [githubglossary](bibliography.bib#L655) | [PDF-Ausdruck](../Expose/Expose_v4/pdfLiteratur/githubglossary.pdf) des GitHub-Glossars | Institution, Titel und URL stimmen. Das Abrufdatum passt zum lokalen Ausdruck. [GitHub Docs](https://docs.github.com/en/get-started/learning-about-github/github-glossary) |
| [claudecodetools](bibliography.bib#L663) | [PDF-Ausdruck](../Expose/Expose_v4/pdfLiteratur/claudecodetools.pdf) der Tool-Referenz | Institution, Titel und URL stimmen. Das Abrufdatum passt zum lokalen Ausdruck. Die archivierte Fassung enthält die verwendeten Werkzeugbeschreibungen. Die Versuchskonfiguration steht in Abschnitt 5.5. [Claude Code Docs](https://code.claude.com/docs/en/tools-reference) |
| [claudepricing](bibliography.bib#L671) | [PDF-Ausdruck](../Expose/Expose_v4/pdfLiteratur/claudepricing.pdf) der Preisübersicht | Institution, Titel, URL und die im Ausdruck sichtbare Abrufdatierung stimmen. [Claude Platform Docs](https://platform.claude.com/docs/en/about-claude/pricing) |

## Satzprüfung

**Gedeckt** bezeichnet eine direkt belegte Aussage. **Ableitung** bezeichnet eine nachvollziehbare Folgerung oder ein selbst gewähltes Beispiel. **Intern** verweist auf Definitionen, Entscheidungen und Befunde der Arbeit. **Präzisieren** kennzeichnet Formulierungen, die über den Beleg hinausgehen oder mehrdeutig werden. Die kurzen Satzkennungen folgen der Reihenfolge im Kapitel.

### 2.1 Coding-Agent-Systeme

#### [Z. 35](chapters/02_grundlagen.tex#L35) · Sprachmodell und Agent

1. **Gedeckt im Rahmen der Arbeit.** Der Einstieg bezieht sich auf die textbasierten Läufe der Arbeit. Yang Abb. 1 und S. 3–4 zeigt denselben Eingabe- und Ausgabekreislauf bei SWE-agent.
2. **Gedeckt im beschriebenen Aufbau.** Dateioperationen übernimmt die Computerumgebung über die Schnittstelle, Yang S. 1–3, Abb. 1–2.
3. **Gedeckt im beschriebenen Aufbau.** Die Software führt die vom Modell vorgeschlagenen Befehle aus und liefert Rückmeldungen, Yang S. 2–3.
4. **Intern.** „Coding-Agent“ ist hier eine Arbeitsdefinition. „Programm, das Befehle ausführt“ allein wäre weit genug für einen gewöhnlichen Befehlsinterpreter. Die Kombination aus Modell, Werkzeugen und Rückmeldung ergibt sich im Folgesatz.
5. **Gedeckt.** Suchen, Anzeigen und Editieren über die Schnittstelle, Yang S. 1 und 3–4.
6. **Gedeckt.** „Bei einem solchen Agenten“ bindet die Rollenverteilung an den beschriebenen Typ. Yang S. 2–4 belegt die Rollen an SWE-agent.
7. **Gedeckt als Möglichkeit.** Yang S. 2 beschreibt die Übertragbarkeit der SWE-agent-Schnittstelle auf ein anderes Modell.
8. **Gedeckt.** Beide Modelle werden in Yang S. 5, Abschnitt 4.1, ausdrücklich genannt.

#### [Z. 38](chapters/02_grundlagen.tex#L38) · Ablauf eines Laufs

1. **Intern.** „Lauf“ bezeichnet hier die Bearbeitung einer einzelnen Aufgabe.
2. **Gedeckt für den beschriebenen Ablauf.** Yang S. 4 und der Anhang erläutern die anfänglichen Prompts.
3. **Gedeckt als Begriffsvereinfachung.** Yang S. 4 beschreibt Prompts als Eingaben, die Anweisungen, Dokumentation und Beispiele enthalten können.
4. **Gedeckt.** Systemanweisungen und Aufgabenbeschreibung stehen in Yang S. 4 und in den Prompt-Vorlagen. „Die anfänglichen Prompts enthalten …“ erfasst die Möglichkeit mehrerer Nachrichten.
5. **Gedeckt.** Werkzeugdokumentation gehört bei SWE-agent zu den Eingaben, Yang S. 3–4.
6. **Gedeckt.** Yang S. 3–4 und die Prompt-Vorlagen zeigen verfügbare Befehle samt Argumenten.
7. **Gedeckt.** Yang S. 3–4 beschreibt den erzeugten Befehl und das Öffnen per `open`.
8. **Gedeckt.** Yang S. 3–4 zeigt Rückgabe und Dateiausschnitt, insbesondere den File Viewer in Abb. 3.
9. **Gedeckt.** Yang S. 3 beschreibt, dass die Rückmeldung in den nächsten Schritt eingeht.
10. **Gedeckt.** Yang S. 2–4 belegt die Schleife. SWE-agent beendet Läufe auch bei Erreichen eines Kostenlimits (Yang S. 5).
11. **Präzisieren.** [Abschnitt 5.5](chapters/05_benchmark.tex#L680) belegt höchstens 40 Züge pro Lauf für die Hauptmessung. „In der Hauptmessung sind pro Lauf höchstens 40 Züge erlaubt“ entspricht dem Beleg.
12. **Intern belegt.** Eine Änderungszusammenfassung ist für die Nutzerstudie dokumentiert, [Abschnitt 6.4](chapters/06_nutzerstudie.tex#L369).
13. **Intern belegt.** Das tatsächliche Lesen der Zusammenfassungen steht ausdrücklich in [Kapitel 7](chapters/07_ergebnisse.tex#L134).

#### [Z. 41](chapters/02_grundlagen.tex#L41) · Suche und Agentless

1. **Gedeckt.** Yang S. 3 beschreibt die Lokalisierung der relevanten Stellen bei einer Änderung.
2. **Präzisieren.** Die Stelle kann aus dem übergebenen Kontext hervorgehen. „Sind die passenden Stellen noch unbekannt, kann der Agent danach suchen“ erfasst diesen Ablauf.
3. **Gedeckt.** Beide Sucharten sind in Yang S. 3 beschrieben.
4. **Gedeckt.** Yang S. 3 nennt `find_file` für Dateinamen und `search_file`/`search_dir` für Inhalte.
5. **Präzisieren.** [Abschnitt 5.5](chapters/05_benchmark.tex#L680) legt die drei Werkzeuge für die Hauptmessung fest. Der Satz behauptet nur, dass die Werkzeuge erlaubt waren. „In der Hauptmessung“ macht trotzdem klar, dass er die dort beschriebene Konfiguration einführt. Weitere Läufe nutzten beispielsweise die Shell.
6. **Gedeckt.** Claude Code Tools Reference S. 2–3 und 20 beschreibt die Werkzeuge.
7. **Gedeckt.** Li S. 7 zeigt einen einfachen Agenten mit Bash-Kommandos als Suchweg.
8. **Gedeckt.** Li S. 7 belegt einfache Bash-Kommandos, S. 32–33 zeigen `find` und `grep` in den Beispielverläufen.
9. **Gedeckt für die dargestellten Suchentscheidungen.** Yang S. 3 und Li S. 32–33 zeigen Befehle bzw. Suchmuster aus den Modellausgaben.
10. **Gedeckt.** Xia S. 1–3 stellt Agentless den Systemen mit einem vom Modell gewählten nächsten Schritt gegenüber.
11. **Gedeckt.** Xia S. 1–3 gibt Lokalisierung, Reparatur und Patch-Validierung als feste Phasen vor.
12. **Gedeckt.** Xia S. 2–4 erläutert die Eingrenzung von Dateien über Funktionen oder Klassen bis zu konkreten Änderungsstellen.
13. **Gedeckt als Kurzfassung.** Xia S. 3 beschreibt mehrere Kandidaten, Tests zur Validierung und die anschließende Rangbildung zur Auswahl eines Patches.

#### [Z. 44](chapters/02_grundlagen.tex#L44) · Repository, Issue, Pull Request und Patch

1. **Gedeckt.** Jimenez S. 1–2 entnimmt Aufgaben realen Repositories.
2. **Intern.** Der Satz leitet die Begriffsdefinitionen ein.
3. **Gedeckt.** GitHub-Glossar S. 31, Stichwort „repository“, umfasst Projektdateien und ihre Revisionshistorie.
4. **Gedeckt.** Jimenez S. 2 nennt Fehlerberichte und Funktionswünsche.
5. **Gedeckt.** GitHub-Glossar S. 28 definiert den Änderungsvorschlag. Jimenez S. 2 belegt den Bezug auf ein Issue.
6. **Gedeckt.** GitHub-Glossar S. 28 beschreibt das Annehmen oder Ablehnen durch Beteiligte am Repository.
7. **Gedeckt im SWE-bench-Kontext.** Jimenez S. 3 speichert zusammengeführte Änderungen als `.patch`-Dateien.
8. **Gedeckt.** Jimenez S. 3 beschreibt die geänderten Zeilen des Patches. Ein Diff hält Dateipfade und die betroffenen Zeilen fest.

#### [Z. 47](chapters/02_grundlagen.tex#L47) · SWE-bench

1. **Gedeckt.** Jimenez S. 1–3 beschreibt die Ableitung aus Issues und den zugehörigen gemergten Pull Requests.
2. **Gedeckt.** Jimenez S. 1 und 3 beschreibt Aufgabensammlung und Bewertungsverfahren.
3. **Gedeckt.** Jimenez S. 1–3 nennt 2.294 Aufgaben aus zwölf Python-Repositories.
4. **Gedeckt.** Jimenez S. 3, Abschnitt „Task instance“, nennt den Issue-Text und den Repository-Stand vor dem Pull Request.
5. **Gedeckt.** Jimenez S. 3 – der Agent bzw. das Modell soll einen Patch erstellen.
6. **Gedeckt.** Jimenez S. 3 – der Patch muss sich anwenden lassen und die für die Aufgabe ausgewählten Tests müssen bestehen.
7. **Gedeckt als Benchmark-Maß.** Jimenez S. 5, Tabelle 3, nutzt den Anteil gelöster Instanzen. Yang S. 5 vergleicht dieselbe Agentenkonfiguration mit verschiedenen Sprachmodellen.
8. **Gedeckt.** Jimenez S. 4 und OpenAI S. 4 beschreiben die beiden Teilmengen.
9. **Gedeckt.** Jimenez S. 4 und Anhang A.7 nennen 300 ausgewählte Aufgaben.
10. **Gedeckt.** OpenAI S. 4 nennt 500 durch Menschen validierte Aufgaben.
11. **Intern belegt.** [Abschnitt 5.1](chapters/05_benchmark.tex#L153) bestätigt Verified als Herkunft der SWE-bench-Aufgaben in Kapitel 5. Die Formulierung ist auf diese Aufgaben begrenzt.

### 2.2 Token und Kontextfenster

#### [Z. 71](chapters/02_grundlagen.tex#L71) · Token

1. **Gedeckt für textverarbeitende Modelle.** Sennrich S. 1 und 3 beschreibt die Verarbeitung in Folgen von Wort- und Teilworteinheiten.
2. **Gedeckt als Grundeinführung.** „Token“ bezeichnet eine Einheit der tokenisierten Eingabesequenz. Sennrich zeigt dafür Wort- und Teilworteinheiten.
3. **Gedeckt als Beispiele.** Sennrich S. 3 beschreibt die Verbindung einzelner Zeichen zu Zeichenfolgen und die Segmentierung von Wörtern.
4. **Gedeckt als Kurzdefinition.** Sennrich S. 3 konkretisiert die Segmentierung für BPE.
5. **Gedeckt.** Jimenez S. 5, Tabelle 4, vergleicht Llama- mit GPT-4-Tokenisierung.
6. **Gedeckt.** Die Längen desselben Materials hängen im Vergleich von der verwendeten Tokenisierung ab, Jimenez S. 5.
7. **Gedeckt.** Jimenez S. 5, Tabellenlegende 4, nennt im Mittel 42 Prozent längere Llama-Sequenzen desselben Materials. „Mit der Llama-Tokenisierung … als mit der GPT-4-Tokenisierung“ bleibt nahe am Beleg.
8. **Ableitung.** Die exakte Angabe wird nachvollziehbar, wenn die verwendete Tokenisierung oder das konkrete Modell und Zählverfahren bekannt sind.
9. **Intern.** Der Satz führt ein Projektbeispiel ein.
10. **Intern belegt.** [Abschnitt 4.4, Fußnote](chapters/04_werkzeug.tex#L252) nennt 21 Aufgaben zu je 30 Knoten, JSON und den Tokenizer von Haiku 4.5. „Angaben zu je 30 Knoten“ entspricht der Messbeschreibung genauer als „30 Codestellen“.

#### [Z. 74](chapters/02_grundlagen.tex#L74) · Kontextfenster

1. **Gedeckt.** Yang S. 5 und Jimenez S. 5 nennen begrenzte Kontextlängen.
2. **Gedeckt als Begriffsdefinition.** Yang S. 5 verwendet „context window“ für die maximale Kontextlänge.
3. **Gedeckt.** Yang S. 5 nennt 128.000 für GPT-4 Turbo und 200.000 für Claude 3 Opus.
4. **Gedeckt für den beschriebenen Ablauf.** Yang S. 3–4 beschreibt die Berücksichtigung mehrerer Arten von Eingabeinhalten.
5. **Gedeckt.** Yang S. 3–4 nennt Aufgaben, Instruktionen und Dokumentation im Prompt.
6. **Gedeckt.** In Yang S. 3–4 gehören Befehle, Rückmeldungen und Dateiausschnitte zum Verlauf.
7. **Gedeckt im SWE-bench-Rahmen.** Jimenez S. 4 beschreibt die untersuchten Codebasen als typischerweise zu groß für die dort betrachteten Kontextfenster.
8. **Gedeckt.** Jimenez S. 4, Tabelle 1 und Absatz „Retrieval“, geben im Mittel 438.000 Codezeilen ohne Tests an. Es ist der Mittelwert über Aufgaben.
9. **Gedeckt für kontextbegrenzte Eingaben.** Jimenez S. 4 begründet die Auswahl und zeigt ein vorgeschaltetes Abrufverfahren als Beispiel. Die Formulierung lässt offen, wer auswählt.
10. **Intern belegt.** [Abschnitt 3.3](chapters/03_stand_der_forschung.tex#L33) diskutiert Studien zu Leistungseinbußen durch lange Eingaben innerhalb des technisch möglichen Kontexts. Das „kann“ gibt den Geltungsanspruch angemessen wieder.

#### [Z. 77](chapters/02_grundlagen.tex#L77) · Tokenverbrauch

1. **Gedeckt.** Momentane Kontextlänge und über Aufrufe aufsummierte Nutzung sind verschiedene Größen, vgl. Yang S. 3–5 und Anthropic Pricing S. 1.
2. **Intern als Zählkonvention.** Der Satz definiert die Summe aus Eingabe- und Ausgabetokens. Satz 5 legt fest, dass wiederholte Eingaben jeweils mitgezählt werden.
3. **Präzisieren.** Yang S. 3–4 beschreibt modellgesteuerte ACI-Schritte bei SWE-agent. „Jeder Schritt“ kann auch andere Aktivitäten des Agenten umfassen. Der folgende Satz führt den Modellaufruf bereits als Zähleinheit ein und kann direkt auf die Definition des Tokenverbrauchs folgen.
4. **Gedeckt.** Yang S. 3–4 belegt die schrittweise Kontextverwaltung mit Anweisungen und ausgewähltem Verlauf für SWE-agent.
5. **Gedeckt.** Yang S. 4 beschreibt das Verdichten älterer Beobachtungen zu jeweils einer Zeile.
6. **Gedeckt unter der Zählkonvention aus Satz 2.** Gezählt wird jeder Modellaufruf, der den Text als Eingabe enthält. Anthropic führt Cache-Zugriffe als eigene Tarifkategorie.
7. **Ableitung.** Zehn Eingaben mit je 4.100 Tokens ergeben 41.000 aufsummierte Eingabetokens allein für diesen Block.
8. **Gedeckt unter der Zählkonvention.** Ein weiterer Modellaufruf mit Eingabe erhöht den so definierten Verbrauch.
9. **Gedeckt unter der Zählkonvention.** Die Zunahme ergibt sich aus der Zahl der Eingabe- und Ausgabetokens pro Aufruf.
10. **Gedeckt für die API-Preise.** Anthropic Pricing S. 1 gibt Preise je Million Tokens mit unterschiedlichen Sätzen für Eingabe, Ausgabe und Cache an. „Anthropic berechnet bei der API-Nutzung je nach Art der Tokens unterschiedliche Preise pro Million“ macht die Bezugsgröße klar.
11. **Ableitung.** Jedes Eingabetoken belegt Platz im jeweiligen Aufruf und zählt dort zur definierten Nutzung. „Währung“ ist ein Vergleich der Arbeit.
12. **Intern belegt.** [FF4](chapters/01_einleitung.tex#L95) nennt den Tokenverbrauch ausdrücklich.

### 2.3 Semantische und lexikalische Suche

#### [Z. 206](chapters/02_grundlagen.tex#L206) · Abruf

1. **Gedeckt.** Manning § 1, PDF-S. 26, definiert IR als Suche nach Material in großen Sammlungen zur Erfüllung eines Informationsbedarfs.
2. **Gedeckt als Beispiele.** Manning S. 26 nennt Dokumente und Text, DPR S. 1 belegt Textabschnitte als Abrufeinheiten. Projektdateien sind ein Anwendungsfall.
3. **Gedeckt als Beschreibung des hier verwendeten Abrufs.** Manning § 6–7 beschreibt geordnete Treffer. Der Absatz kann optional beide Fundstellen nennen, da S. 26 vor allem den Begriff definiert.
4. **Intern.** Die Auswahl entspricht der in [Abschnitt 4.4](chapters/04_werkzeug.tex#L206) beschriebenen Abrufpipeline.
5. **Gedeckt.** DPR S. 1 und 7 beschreibt inhaltliche Ähnlichkeit als Ziel der semantischen Suche.
6. **Gedeckt.** DPR S. 1 und 7 erläutert Wortübereinstimmung als Basis lexikalischer Suche. Die Kurzdefinition lässt offen, wie viele Anfragewörter übereinstimmen müssen.

#### [Z. 209](chapters/02_grundlagen.tex#L209) · Einbettungen

1. **Intern belegt.** [Kapitel 4](chapters/04_werkzeug.tex#L206) beschreibt die Verwendung von Einbettungen.
2. **Gedeckt.** Reimers und Gurevych S. 1 sowie Karpukhin et al. S. 2–3 beschreiben numerische Satz- bzw. Textrepräsentationen.
3. **Gedeckt als elementare Definition.** Eine geordnete Liste von Zahlen stellt hier die Koordinaten eines Vektors dar.
4. **Gedeckt.** Reimers und Gurevych S. 1 beschreibt den Encoder und die resultierenden Satz-Einbettungen.
5. **Gedeckt als Beschreibung des Trainingsziels.** Reimers und Gurevych S. 1–3 zeigen an Sentence-BERT, wie sich semantische Ähnlichkeit in den Einbettungen abbilden lässt. „Möglichst“ kennzeichnet die Annäherung.
6. **Gedeckt.** Karpukhin et al. S. 2–3 kodieren Anfrage und Passage und vergleichen die Vektoren.
7. **Gedeckt als Möglichkeit.** Karpukhin et al. S. 1 und 7 diskutieren Synonyme, Paraphrasen und abweichenden Wortlaut.
8. **Ableitung.** Das Passwortbeispiel ist ein plausibles eigenes Beispiel, durch „kann“ als Möglichkeit formuliert.

#### [Z. 217](chapters/02_grundlagen.tex#L217) · Cosinus-Ähnlichkeit und Vektorindex

1. **Gedeckt.** Manning § 6.3.1, PDF-S. 146, definiert den Cosinus als Ähnlichkeitsmaß für Vektorrepräsentationen.
2. **Ableitung.** Richtung und Wertebereich folgen aus dem Cosinus des Winkels zwischen zwei von null verschiedenen Vektoren. Die negativen Werte beziehen sich auf allgemeine Vektoren. Mannings Beispiel verwendet nichtnegative Dokumentgewichte.
3. **Ableitung.** Cosinus von null Grad ist 1.
4. **Ableitung.** Cosinus von 90 Grad ist 0 und von 180 Grad ist er −1.
5. **Gedeckt als Interpretation.** Reimers und Gurevych S. 1–3 nutzen Cosinus für die Ähnlichkeit von Einbettungen. Der Zahlenwert dient als Indikator für inhaltliche Nähe.
6. **Gedeckt als Aufwandserklärung.** Lewis S. 3 zeigt als Alternative die unterlineare näherungsweise Suche. Der vollständige Einzelvergleich benötigt eine Auswertung pro Eintrag. „Bei vielen Einträgen ist der Einzelvergleich aufwendig“ ist ohne Annahme konkreter Laufzeiten belastbar.
7. **Gedeckt.** Lewis S. 3–4 beschreibt einen Index für den Abruf ähnlicher Vektoren. Neo4j S. 26 nennt den Indexzugriff über die Anfrage und die zurückgegebenen Nachbarn.
8. **Gedeckt.** Lewis S. 3–4 nutzt näherungsweise Maximum Inner Product Search als Beispiel für Vektorsuche. Satz 8 bleibt gültig, da er kein bestimmtes Ähnlichkeitsmaß für diesen Index behauptet.
9. **Gedeckt.** Neo4j S. 26 weist ausdrücklich darauf hin, dass die zurückgegebenen Nachbarn von den exakt nächsten abweichen können.

#### [Z. 223](chapters/02_grundlagen.tex#L223) · Volltextindex und BM25

1. **Gedeckt als Grundprinzip.** Manning § 1.1–1.2 und DPR S. 1 beschreiben Wortübereinstimmung. „Orientiert sich daran, welche Wörter aus der Anfrage in den Einträgen vorkommen“ lässt die konkrete Suchlogik offen.
2. **Gedeckt.** Manning § 1.1–1.2, PDF-S. 26–31, führt den Index als Alternative zur Vollsuche ein.
3. **Gedeckt.** Manning § 1.2, PDF-S. 31, beschreibt die Zuordnung eines Terms zu Dokumenten.
4. **Gedeckt.** Manning § 3.2, PDF-S. 77, zeigt die Suche mit einem Platzhalter am Wortende.
5. **Ableitung.** `test*` und `testfall` demonstrieren dieselbe Regel am eigenen Beispiel.
6. **Gedeckt als Motivation.** Manning § 6 leitet die Rangbildung für mehrere Treffer her.
7. **Gedeckt.** Robertson und Zaragoza § 3.4–3.5, PDF-S. 29–30, definieren das Scoring und die Sortierung für BM25.
8. **Gedeckt.** Robertson und Zaragoza S. 19 und 30 geben die mit steigender Dokumenthäufigkeit sinkende IDF-Gewichtung an. „Unter sonst gleichen Bedingungen“ ist passend.
9. **Gedeckt.** Robertson und Zaragoza S. 29–30, Gleichung 3.14 mit der vorherigen Längennormierung, berücksichtigt Termhäufigkeit und Dokumentlänge.
10. **Gedeckt in der Tendenz.** DPR S. 7 zeigt die Stärke von BM25 bei selektiven Stichwörtern und Phrasen. Der Funktionsname überträgt das Prinzip auf Code. Die Quelle untersucht Frage-Antwort-Abruf.
11. **Gedeckt in der Tendenz.** DPR S. 1 und 7 zeigt Vorteile beim Auffinden von Umschreibungen in den untersuchten Aufgaben. „Kann auch Umschreibungen mit anderen Wörtern finden“ ist als allgemeine Fähigkeit präziser.

#### [Z. 230](chapters/02_grundlagen.tex#L230) · Rangfusion

1. **Gedeckt.** Cormack et al. S. 1 zeigen die Fusion von Listen mehrerer Suchverfahren. DPR S. 5–6 beschreibt die Kombination von dichtem und lexikalischem Abruf als Anwendung.
2. **Gedeckt für die hier beschriebene Kombination.** Cormack et al. S. 1 setzen separate Ranglisten voraus.
3. **Ableitung.** Punkte aus BM25 und Cosinus folgen unterschiedlichen Skalen. Die Formeln bei Robertson und Zaragoza S. 29–30 und Manning § 6.3.1 begründen, warum die Rohwerte keine gemeinsame Einheit haben.
4. **Gedeckt.** Cormack et al. S. 1 definieren RRF über Ränge.
5. **Gedeckt.** Cormack et al. S. 1 geben den Beitrag `1/(k+r)` an.
6. **Gedeckt.** In der Formel gilt ein gemeinsames konstantes `k` für alle Ranglisten.
7. **Gedeckt.** Cormack et al. S. 1 erläutern, dass `k` den Einfluss hoher Ränge dämpft. Ein größeres `k` verringert den Vorsprung eines vorderen Platzes.
8. **Gedeckt.** Die Beiträge werden in der Formel über die Listen summiert. Für im Werkzeug verwendete unvollständige Listen lässt sich die Beschreibung auf Listen beschränken, in denen der Eintrag vorkommt bzw. einen Ersatzrang erhält.
9. **Ableitung.** Die Summe erhöht sich mit den Beiträgen aus mehreren Listen. Ein besserer Rang in einer Einzelliste erhöht den Beitrag dieser Liste.

#### [Z. 234](chapters/02_grundlagen.tex#L234) · Retrieval-Augmented Generation

1. **Gedeckt.** Lewis et al. S. 1–3 verbinden einen Abruf mit einem generierenden Sprachmodell.
2. **Gedeckt.** Lewis et al. S. 2 führen RAG als Bezeichnung ihres Ansatzes ein.
3. **Gedeckt.** Lewis et al. S. 2–3, Abb. 1, zeigen Abruf und Übergabe zusammen mit der Anfrage an den Generator. Romero Lauro et al. S. 1 beschreiben dieselbe Grundabfolge.
4. **Gedeckt.** Romero Lauro et al. S. 1 definiert „chunks“ als Textsegmente. Lewis et al. S. 4 verwendet den Ausdruck bereits für die 100-Wort-Abschnitte aus Wikipedia. Lewis allein reicht als Beleg für die Bezeichnung aus.
5. **Gedeckt.** Lewis et al. S. 7–8 tauschen den Wikipedia-Index im Experiment aus und zeigen aktualisierte Antworten bei unveränderten Modellparametern.
6. **Gedeckt.** Lewis et al. S. 3–4 beschreibt Wikipedia, Passage- und Anfrageeinbettungen sowie den Abruf über das Skalarprodukt.
