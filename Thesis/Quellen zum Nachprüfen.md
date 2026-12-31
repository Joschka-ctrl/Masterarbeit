# Quellen zum Nachprüfen

Stand 30.12.2026. Quellen aus Kapitel 3 und den Abschnitten 1.5, 2.3 und 4.2 mit den Aussagen, die im Text stehen.

- „S.“ ist immer die Seite im PDF, nicht die gedruckte Seitenzahl.
- „Suche“ ist der Wortlaut im PDF. Findet Strg+F ihn wegen eines Zeilenumbruchs nicht, nur die ersten drei Wörter suchen.
- Bei Aussagen ohne „Suche“ stehen die Werte in der genannten Tabelle.
- **GANZ WICHTIG** steht bei Stellen, an denen sich die Quelle selbst widerspricht. Diese zuerst prüfen. Bisher eine: 3.3, Du u. a., 39 Prozent (S. 17 gegen S. 7).

## 1. Neue Quellen

Neu hinzugekommen am 28.12.

### Bacchelli und Bird: Expectations, Outcomes, and Challenges of Modern Code Review

`bacchelli2013review` · [PDF öffnen](../Expose/Expose_v4/pdfLiteratur/bacchelli2013review.pdf) · ICSE 2013, veröffentlicht

- [ ] **3.4, S. 7:** Viele der interviewten Entwickler nannten das Verstehen der Änderung als größte Schwierigkeit beim Code-Review.
  - Suche: „understanding is their main challenge when doing code reviews“
  - Aus den 17 Interviews, nicht aus der Umfrage
- [ ] **3.4, S. 8:** (dieselbe Aussage)
  - Suche: „no other code review challenge emerged as clearly as understanding the submitted change“

### Balepur u. a.: (Im)Paired Programming: Coding Agents Improve Productivity but Harm Understanding

`balepur2026impaired` · [PDF öffnen](../Expose/Expose_v4/pdfLiteratur/balepur2026impaired.pdf) · arXiv 2026, dort als „In-progress Preprint“ bezeichnet, vor der Abgabe nachsehen, ob es veröffentlicht ist

- [ ] **3.4, 3.5, S. 1:** 54 Studierende erstellten eine Website, entweder mit einem Agenten oder mit einem Chatbot.
  - Suche: „we have 54 students create a website with one of two AI systems“
  - Je 27 Personen, Abbildung auf S. 1
- [ ] **3.4, S. 4:** In der Chatbot-Gruppe mussten sie den Code selbst schreiben oder allgemeine Codebeispiele anpassen.
  - Suche: „users must write code from scratch or manually adapt snippets“
- [ ] **3.4, S. 2:** Die Agenten-Gruppe löste die Aufgabe besser, beantwortete Verständnisfragen aber deutlich schlechter.
  - Suche: „agents create higher-quality code at first, but lower comprehension makes the code harder to use“
  - Werte in den Abbildungen auf S. 1 und 5
- [ ] **3.4, 3.5, S. 7:** Bedarf an Interaktionen, die den Nutzer aktiv einbinden, statt ihn nur passiv prüfen zu lassen.
  - Suche: „designing agent interactions that encourage active engagement versus passive review“

### Shen und Tamkin: How AI Impacts Skill Formation

`shen2026skill` · [PDF öffnen](../Expose/Expose_v4/pdfLiteratur/shen2026skill.pdf) · arXiv 2026, Fassung v3 (in v1 stehen andere Zahlen), Poster auf einem Workshop der ICLR 2026

- [ ] **3.4, 3.5, S. 9:** Beim Lernen einer neuen Programmbibliothek war das Verständnis geringer, wenn ein KI-Assistent half.
  - Suche: „the level of skill formation gained by completing the task, measured by our quiz, is significantly reduced“
  - Chat-Assistent, kein Agent
- [ ] **3.4, S. 19:** Gut schnitten die ab, die sich den Code erklären ließen oder nur nach Konzepten fragten.
  - Suche: „asked for explanations to accompany generated code“
  - Nutzungsmuster mit Werten in der Abbildung auf S. 13

### Böhme u. a.: The Developer as Curator: A Canvas for Coding Agent Context

`boehme2026curator` · [PDF öffnen](../Expose/Expose_v4/pdfLiteratur/boehme2026curator.pdf) · ACM Onward! 2026, veröffentlicht. Seiten sind PDF-Seiten, gedruckt stehen dort 94 bis 110

- [ ] **3.4, S. 1:** In Monet sieht der Entwickler den Kontext und kann Teile entfernen, ergänzen oder aktualisieren.
  - Suche: „each piece of context is a node that developers can remove, add, or refresh“
- [ ] **3.5, S. 12:** Sie vermuten, dass der Entwickler den erzeugten Code dadurch besser versteht.
  - Suche: „developers may improve their understanding of the generated code through curation“
- [ ] **3.5, S. 13:** Mit Nutzern untersucht haben sie das noch nicht.
  - Suche: „has not yet been validated empirically with users“
- [ ] **3.5, S. 9:** Den Kontext sammelt in der Regel der Agent.
  - Suche: „hope the agent retrieves the right information“
  - Ganzen Abschnitt lesen, eigene Dateien ergänzen geht auch (S. 7)
- [ ] **3.5, S. 8:** Der Dateibaum zeigt, welche Dateien der Agent gelesen hat.
  - Suche: „The color coding reveals how the agent interacted with each file“
- [ ] **3.5, S. 6:** Auch bei Monet kuratiert der Entwickler den Kontext.
  - Suche: „Developers become active curators of the context“
- [ ] **3.5, S. 9:** Auch bei Monet kann der Agent zuerst nur Kontext sammeln, bevor er Code schreibt.
  - Suche: „then curate the generated context before continuing“
- [ ] **3.5, S. 7:** Der Entwickler kann Dateien auch selbst zusammenstellen.
  - Suche: „the developer can drag context nodes onto the canvas from a file tree“
- [ ] **3.5, S. 10:** Teile lassen sich in andere Gespräche übernehmen.
  - Suche: „can be moved or duplicated into new conversations“
- [ ] **3.5, S. 10:** Veraltete Dateien lassen sich neu einlesen.
  - Suche: „each tool result node can be re-executed“
- [ ] **3.5, S. 7:** Die Verbindungen zeigen den Gesprächsverlauf und nicht die Beziehungen im Code.
  - Suche: „A chain is a connected sequence of context nodes that represents a single conversation“
  - „nicht die Beziehungen im Code“ ist daraus geschlossen
- [ ] **3.5, S. 17:** Während der Arbeit an dieser Thesis veröffentlicht.
  - Suche: „Received 2026-05-16; accepted 2026-06-23“
  - Tagung 4. bis 9.10.2026 (S. 1 und 2)

### Huang u. a.: Can LLMs Effectively Leverage Graph Structural Information through Prompts in Text-Attributed Graphs, and Why?

`huang2024graphprompts` · [PDF öffnen](../Expose/Expose_v4/pdfLiteratur/huang2024graphprompts.pdf) · TMLR, Juni 2024, begutachtet

- [ ] **3.5, S. 4:** ChatGPT erhielt die Titel benachbarter Artikel, einmal mit Angaben zu Abstand und Verbindungen, einmal als einfache Liste.
  - Suche: „It has following neighbor papers at hop 1“
  - Beide Vorlagen in Tab. 1
- [ ] **3.5, S. 7:** Der Anteil richtiger Zuordnungen unterschied sich in vier Varianten nur um 0,2 bis 1,8 Prozentpunkte.
  - Suche: „minimal performance disparity across all five prompt styles after linearization“
  - Tab. 4, selbst ausgerechnet: 71,1/70,9, 67,3/69,1, 69,6/70,8, 67,7/68,2. Fünfte Variante ausgelassen, sie enthält keine Angaben zu Abstand und Verbindungen

### Lewis u. a.: Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks

`lewis2020rag` · [PDF öffnen](../Expose/Expose_v4/pdfLiteratur/lewis2020rag.pdf) · NeurIPS 2020, veröffentlicht. steht in 2.3 und 4.2

- [ ] **2.3, S. 2:** Die Bezeichnung RAG stammt von Lewis u. a.
  - Suche: „which we refer to as retrieval-augmented generation (RAG)“
  - Sie benennen ihren Ansatz so. Ähnliche Verfahren gab es vorher schon (S. 1)
- [ ] **2.3, S. 2:** Ein solches System ruft Textabschnitte ab und übergibt sie zusammen mit der Anfrage dem Sprachmodell.
  - Suche: „use the input sequence x to retrieve text documents z and use them as additional context“
- [ ] **2.3, S. 8:** Das Modell kann Informationen nutzen, die es im Training nicht gelernt hat.
  - Suche: „world knowledge by simply replacing its non-parametric memory“
- [ ] **2.3, S. 4:** Die Abschnitte stammen aus Wikipedia.
  - Suche: „we use a single Wikipedia dump for our non-parametric knowledge source“
- [ ] **2.3, 4.2, S. 4:** Sie werden über Einbettungen gefunden.
  - Suche: „compute an embedding for each document“
  - Ähnlichkeit ist dort das Skalarprodukt, nicht Cosinus (S. 3)

## 2. Schon vorhandene Quellen mit neu geschriebenen Aussagen

Die Quellen waren schon da, die Sätze dazu in Kapitel 3 sind im Dezember neu geschrieben worden.

### ContextBench

`li2026contextbench` · [PDF öffnen](../Expose/Expose_v4/pdfLiteratur/li2026contextbench.pdf)

- [ ] **3.1, S. 7:** Agenten nennen 46 bis 61 Prozent der markierten Zeilen, 20 bis 32 Prozent der genannten Zeilen sind markiert.
  - Tab. 2, Zeilenebene: Recall 0,461 bis 0,606, Precision 0,195 bis 0,318
- [ ] **3.1, S. 7:** Der einfachste Agent nennt mit 61 Prozent die meisten markierten Zeilen.
  - Suche: „more sophisticated scaffolding does not necessarily lead to better context retrieval performance“
- [ ] **3.1, 3.5, S. 8:** Wird mehr nötiger Code gefunden, werden tendenziell mehr Aufgaben gelöst (vier Sprachmodelle im selben Agenten).
  - Suche: „LLM agents that cover a larger portion of gold contexts tend to achieve higher Pass@1 scores“
- [ ] **3.1, S. 1:** Der Agent stützt sich auf den abgerufenen Code.
  - Suche: „which underpins the agent's reasoning“
- [ ] **3.1, S. 7:** Alle fünf Agenten nutzen dasselbe Sprachmodell (GPT-5).
  - Suche: „All agents are evaluated with an advanced LLM backbone“
- [ ] **3.1, S. 2:** Fachleute haben den nötigen Code markiert, die Aufgaben stammen aus vier vorhandenen Benchmarks.
  - Suche: „expert developers identify as necessary to resolve a given issue“ und „four widely used benchmarks“
- [ ] **3.1, S. 8:** Zu viel Code kann den Agenten stören.
  - Suche: „excessive context can introduce noise“
- [ ] **3.1, S. 6:** Der Agent nennt den benutzten Code, bevor er die Lösung einreicht.
  - Suche: „we require the coding agent to explicitly declare, before submitting its final patch“
- [ ] **3.1, S. 1:** Angesehener und benutzter Code unterscheiden sich stark, deshalb „nennen“ statt „finden“.
  - Suche: „substantial gaps exist between explored and utilized context“
- [ ] **3.1, S. 16:** Wortlaut der Frage an den Agenten.
  - Suche: „please provide the CODE CONTEXT you used to generate the patch“
- [ ] **3.1, S. 8:** Zweiter Vergleich: Claude Sonnet 4.5 nennt 59 Prozent und löst 53, Gemini 2.5 Pro 31 und 36.
  - Tab. 3, Zeilenebene: Recall 0,588 und 0,313, Pass@1 0,530 und 0,364
- [ ] **3.2, S. 7:** Prometheus gegen den einfachen Agenten: 58 gegen 61 Prozent gefunden, 20 gegen 30 Prozent davon nötig, 51 gegen 47 Prozent gelöst.
  - Tab. 2: Recall 0,584 gegen 0,606, Precision 0,195 gegen 0,301, Pass@1 0,512 gegen 0,472
- [ ] **3.2, S. 22:** Als nötig zählt nur ein knapper Ausschnitt, auch weiterer Code kann hilfreich sein.
  - Suche: „strict penalty for retrieving any additional context that may also be helpful“
- [ ] **3.5, S. 7:** Prometheus hat unter den fünf Agenten den größten Anteil an nicht unbedingt nötigem Code und löst trotzdem die meisten Aufgaben.
  - Tab. 2: Precision auf Zeilenebene 0,195 (niedrigster Wert), Pass@1 0,512 (höchster Wert)
- [ ] **3.5, S. 7:** Prometheus ruft den Code über einen Graphen ab.
  - Suche: „graph-based repository retrieval“

### CodeScout

`suri2026codescout` · [PDF öffnen](../Expose/Expose_v4/pdfLiteratur/suri2026codescout.pdf)

- [ ] **3.1, S. 1:** CodeScout durchsucht vorab das Repository und ergänzt die Aufgabenbeschreibung.
  - Suche: „lightweight pre-exploration of the target codebase“
- [ ] **3.1, S. 6:** Alle getesteten Agenten lösen damit mehr Aufgaben, OpenHands beispielsweise 44,0 statt 38,6 Prozent.
  - Suche: „Augmentation yields consistent improvements in resolution rate“
  - Fig. 3, OpenHands mit GPT-5-mini
- [ ] **3.1, S. 5:** Ein Sprachmodell bewertet jede gefundene Codestelle, nur die relevanten kommen in die Aufgabenbeschreibung.
  - Suche: „filter insights“
  - Die Bewertung selbst steht auf S. 12, Suche: „RELEVANCE: X/10“
- [ ] **3.1, S. 7:** Ohne das Aussortieren geht ein großer Teil des Gewinns verloren.
  - Suche: „reduces or eliminates much of the benefit“
  - Nur mit SWE-agent getestet, Tab. 1

### RepoGraph

`ouyang2024repograph` · [PDF öffnen](../Expose/Expose_v4/pdfLiteratur/ouyang2024repograph.pdf)

- [ ] **3.2, S. 5:** Der Graph bildet vor allem Funktionen und Klassen und ihre Verbindungen ab.
  - Suche: „Our focus is primarily on the functions and classes“
- [ ] **3.2, S. 7:** Alle vier getesteten Systeme lösen mit RepoGraph mehr Aufgaben, SWE-agent 20,3 statt 18,3 Prozent.
  - Suche: „brings consistent performance gain for all combinations of frameworks“
  - Tab. 2, SWE-agent mit GPT-4o
- [ ] **3.2, S. 9:** Agentless löst ohne RepoGraph 27,3 Prozent, mit den direkten Nachbarn 29,7, mit deren ungekürzten Nachbarn nur 26,0.
  - Suche: „directly flattening this information results in the poorest performance“
  - Tab. 4: 29,67 und 26,00. Der Wert ohne RepoGraph steht auf S. 7, Tab. 2, Agentless mit GPT-4o: 27,33
- [ ] **3.5, S. 9:** 26,0 Prozent ungekürzt, 28,7 Prozent zusammengefasst.
  - Suche: „even lower than the original baseline“
  - Tab. 4: 26,00 und 28,67
- [ ] **3.5, S. 6:** Der Agent bestimmt den Suchbegriff und erhält die Codestellen darum herum.
  - Suche: „The search term is also determined by the agent accordingly“
  - Die Codestellen darum herum auf S. 5, Suche: „ego-graphs (Hu et al., 2024) with the search term in the centric“

### KGCompass

`yang2025kgcompass` · [PDF öffnen](../Expose/Expose_v4/pdfLiteratur/yang2025kgcompass.pdf)

- [ ] **3.2, S. 1:** Der Graph enthält Dateien, Klassen, Funktionen, Issues und Pull Requests.
  - Suche: „links repository artifacts (issues and pull requests) and codebase entities (files, classes, and functions)“
- [ ] **3.2, S. 3:** Die Suche beginnt bei der Fehlerbeschreibung und folgt den Kanten zu den Funktionen.
  - Suche: „we start from the issue text“
- [ ] **3.2, S. 12:** 58,3 Prozent der Aufgaben gelöst, ohne Graph 38,7 Prozent.
  - Suche: „pure-LLM Claude-4 Sonnet 38.7%“
  - Tab. 2
- [ ] **3.2, S. 9:** Ohne den Graphen schlägt das Sprachmodell die Funktionen allein anhand der Fehlerbeschreibung vor.
  - Suche: „proposes up to 20 function-level candidates from the issue description“
- [ ] **3.2, S. 14:** 89,7 Prozent der gefundenen fehlerhaften Funktionen waren nicht direkt mit der Fehlerbeschreibung verbunden.
  - Suche: „89.7% that depend on at least one intermediate entity“
  - Dateien als häufigster Zwischenknoten auf derselben Seite, Suche: „113 files (72.4%)“
- [ ] **3.5, S. 9:** 15 Funktionen per Formel, bis zu fünf weitere vom Sprachmodell.
  - Suche: „top 15 functions plus up to 5 LLM suggestions“
  - Formel auf S. 5 und 6

### Lost in the Middle

`liu2023lostmiddle` · [PDF öffnen](../Expose/Expose_v4/pdfLiteratur/liu2023lostmiddle.pdf)

- [ ] **3.3, S. 5:** Je nach Test 10, 20 oder 30 Textabschnitte.
  - Suche: „10, 20, and 30 total documents“
- [ ] **3.3, S. 3:** Nur einer der Textabschnitte enthält die Antwort.
  - Suche: „exactly one of the documents contains the answer“
- [ ] **3.3, S. 18:** GPT-3.5-Turbo mit 20 Textabschnitten: Abschnitt mit der Antwort ganz vorn 76 Prozent, an zehnter Stelle 54 Prozent.
  - Tab. 6, Zeile GPT-3.5-Turbo: 75,8 (Index 0) und 53,8 (Index 9, die Zählung beginnt bei 0)
- [ ] **3.3, S. 5:** Ohne Textabschnitte 56 Prozent.
  - Suche: „performance without any input documents“
  - Tab. 1, Closed-Book: 56,1
- [ ] **3.3, S. 18:** GPT-3.5-Turbo mit 10 Textabschnitten, Abschnitt mit der Antwort in der Mitte: 61 Prozent.
  - Tab. 5, Zeile GPT-3.5-Turbo: 61,2 (Index 4)
- [ ] **3.3, S. 5 und 18:** Schlechter als ohne Textabschnitte werden nicht alle getesteten Sprachmodelle.
  - Tab. 1 (Closed-Book) gegen Tab. 5 bis 7, jeweils niedrigster Wert: Claude-1.3 48,3 gegen 54,8, MPT-30B-Instruct 31,5 gegen 49,0, LongChat-13B 35,0 gegen 51,3. Nur GPT-3.5-Turbo fällt darunter, 56,1 gegen 53,8
- [ ] **3.5, S. 18:** Eine längere Eingabe kann Sprachmodellen schaden.
  - Folgerung aus den Werten zu 3.3: GPT-3.5-Turbo in der Mitte 61,2 Prozent bei 10 Textabschnitten (Tab. 5), 53,8 bei 20 (Tab. 6)

### Context Length Alone Hurts LLM Performance (Du u. a.)

`du2025contextlength` · [PDF öffnen](../Expose/Expose_v4/pdfLiteratur/du2025contextlength.pdf)

- [ ] **3.3, 3.5, 1.5, S. 1:** Die Länge allein kann schaden, auch wenn alle nötigen Informationen erhalten bleiben.
  - Suche: „the sheer length of the input alone can hurt LLM performance“
- [ ] **3.3, S. 6:** Aufgaben werden mit Leerzeichen verlängert.
  - Suche: „replacing the natural language tokens with whitespace“
- [ ] **3.3, S. 16:** Llama 3 fällt bei Programmieraufgaben von 57 auf 26 Prozent.
  - Tab. 7, Zeile Llama HumanEval: 57,3 minus 31,7, Leerzeichen zwischen Aufgabe und Frage
- [ ] **GANZ WICHTIG: 3.3, S. 17:** Stehen die Leerzeichen vor der ganzen Aufgabe, sind es noch **39 Prozent** (am 29.12. von 38 korrigiert).
  - Tab. 8, Zeile Llama3 HumanEval, Spalte 30000: 57,3 minus **18,3**
  - **Die Quelle widerspricht sich:** Der Fließtext auf S. 7 nennt 19,4, das ergäbe 38 Prozent. In Tab. 8 stehen die 19,4 eine Zeile tiefer bei MMLU. Suche: „of only 19.4% with space“
  - Für 39 spricht auch Fig. 4 (b) auf S. 7, die grüne Kurve (Llama-HumanEval) endet bei etwa 39
  - Tabelle direkt im PDF ansehen, beim Kopieren als Text verrutschen die Zeilen
  - In der veröffentlichten Fassung (Findings of EMNLP 2025) nachsehen, ob der Widerspruch dort behoben ist
- [ ] **3.3, S. 7:** Dabei bleibt der Abstand zwischen Aufgabe und Frage gleich, nur die Länge wächst.
  - Suche: „the distance does not change with input size“
- [ ] **3.3, S. 6:** GPT-4o fällt von 68 auf 65 Prozent.
  - Tab. 2, Zeile GPT-4o HumanEval: 68,3 minus 3,1, Leerzeichen zwischen Aufgabe und Frage
- [ ] **3.3, S. 6:** Bei nicht öffentlichen Sprachmodellen sinkt der Anteil gelöster Aufgaben durch die Leerzeichen meist weniger stark.
  - Suche: „closed-source models generally exhibit more robustness than the open-source ones“

### raggy

`romerolauro2025raggy` · [PDF öffnen](../Expose/Expose_v4/pdfLiteratur/romerolauro2025raggy.pdf)

- [ ] **3.4, 3.5, S. 5:** Der Entwickler kann einzelne Chunks von Hand an- oder abwählen.
  - Suche: „select or deselect any chunks manually, overriding the automatic retrieval process“
- [ ] **3.4, S. 5:** Liste aller Chunks, nach Relevanz sortiert.
  - Suche: „displays all chunks sorted by relevance“
- [ ] **3.4, S. 7:** Studie mit einer Pipeline über 220 PDF-Dokumente eines Krankenhausverbunds.
  - Suche: „220 PDFs from the website of a real hospital system“
- [ ] **3.4, S. 8:** Wunsch, zu einem Chunk auch das Dokument zu sehen.
  - Suche: „view which specific documents chunks came from“
- [ ] **3.4, 3.5, S. 7:** Der Eingriff dient dazu, die Pipeline zu verbessern.
  - Suche: „repeat steps 1-6 as needed to refine the pipeline“
- [ ] **3.4, 3.5, S. 10:** Zehn der zwölf Teilnehmenden konnten einen Textabschnitt für sich allein nicht schnell beurteilen.
  - Suche: „unable to quickly ascertain“
  - Gezählt aus der Klammer dahinter: P1-P3, P5-P10, P12. Dass es bei Code ähnlich ist, ist eine Annahme der Arbeit

### LinkQ

`li2024linkq` · [PDF öffnen](../Expose/Expose_v4/pdfLiteratur/li2024linkq.pdf)

- [ ] **3.4, 3.5, S. 3:** Der Nutzer sieht eine Vorschau der Abfrage und entscheidet, ob er sie ausführt oder ändert.
  - Suche: „decides to execute or modify“
  - Fig. 3, Oberfläche in Fig. 1 (S. 1)

### Pusch u. a.

`pusch2026hitlkgqa` · [PDF öffnen](../Expose/Expose_v4/pdfLiteratur/pusch2026hitlkgqa.pdf)

- [ ] **3.4, S. 2:** Das Sprachmodell erzeugt und erklärt die Abfrage, der Nutzer korrigiert in natürlicher Sprache.
  - Suche: „provide feedback through natural-language amendments“
- [ ] **3.4, S. 4:** Im gezeigten Beispiel erfolgt die Korrektur nach einem leeren Ergebnis.
  - Suche: „Empty Result because no Publication node“
- [ ] **3.4, S. 2:** Graphen zu Filmen, Tüpfelhyänen und MaRDI.
  - Suche: „population of spotted hyenas“
  - Filmgraph S. 6 und 14
- [ ] **3.5, 1.5, S. 2:** Schwäche 1: Der Graph wird als Liste von Fakten übergeben.
  - Suche: „Linearised triples erase graph structure“
- [ ] **3.5, S. 2:** Schwäche 2: Der Abruf über Einbettungen bleibt undurchsichtig.
  - Suche: „Black-box retrieval hides the reasoning path“
- [ ] **3.5, S. 2:** Schwäche 3: Der Nutzer kann nicht mehr eingreifen.
  - Suche: „No user-in-the-loop control“
- [ ] **3.5, S. 6:** Selbst geprüft werden diese drei Punkte dort nicht.
  - Fehlen lässt sich nicht zitieren. Experimente auf S. 6, 14 und 15 ansehen
- [ ] **3.4, 3.5, S. 6:** Der Nutzer korrigiert die Abfrage, nicht die abgerufenen Knoten.
  - Suche: „The output is a revised Cypher query string“
