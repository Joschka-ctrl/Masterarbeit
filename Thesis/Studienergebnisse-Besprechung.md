# Nutzerstudie – Ergebnisse für die Besprechung

## Hauptfrage an den Prof

**Ist es sinnvoll, den Studierenden das Tool jetzt für ihre reguläre Projektarbeit anzubieten und sie nach einer längeren Nutzungsphase kurz zu befragen?**

**Warum ich das frage**

- Die Studie zeigt nur die **erste Nutzung** bei **zwei kleinen, einfachen Aufgaben**.
- Die Teilnehmenden sagen selbst: Sinnvoll wäre das Tool eher bei **großen Änderungen in fremdem Code**, und genau das kann die Studie nicht abbilden.
- Ein Einsatz in echten Projekten würde zeigen, **ob und wofür** sie es freiwillig nutzen und wann nicht.

**Mein Vorschlag**

- Das Tool freiwillig für eine feste Phase in der Projektarbeit anbieten.
- Am Ende **alle** kurz befragen, auch die, die es kaum oder gar nicht genutzt haben.
- Kurzer Fragebogen: Wie oft genutzt? Für welche Aufgabe? Hat es beim Verstehen oder Steuern geholfen? Wie viel Aufwand war es? Warum nicht genutzt?
- Grenze: Damit erfahren wir **Nutzung und empfundenen Nutzen**, nicht ob sich das Codeverständnis wirklich verbessert.

**Zu klären**

- Freiwillig und anonym
- **Einwilligung:** neue Einwilligung oder gilt die alte?, Daten wieder nur unter Pseudonym.
- **Betreuung:** Ich helfe bei der Einrichtung und bei Problemen - schon zusatzaufwand also nur wenn wir das für sinnvoll halten
- **Zeit:** zusatzaufwand verschiebt um ein paar tage nach hinten miene einshcätzung reicht von der zeit
## Kurzfazit in einfachen Worten

- **Die Richtung stimmt:** Mit Kuratieren haben die Leute im Schnitt mehr dazugelernt (+6,9 Prozentpunkte). Das bleibt positiv, egal welche Person man herausnimmt.
- **Bei E deutlich:** Mit Kuratieren 5 neue richtige Antworten, ohne nur 2. Bei #74 praktisch gleich (eine Antwort Unterschied).
- **Noch kein Beweis:** nur 8 Leute, 2 kleine und einfache Aufgaben, die meisten können wenig programmieren. Gerade deshalb lohnt sich der Blick auf größere, echte Projekte.
- **Was am deutlichsten auffällt:** Im Nachher-Bogen der Aufgabe **mit** Kuratieren steht seltener „weiß ich nicht“ als im Nachher-Bogen der Aufgabe **ohne** Kuratieren (12 gegen 19 von 36). Die zusätzlichen Antworten sind aber fast alle falsch (richtig 12 gegen 11, falsch 12 gegen 6). Vor dem Lauf waren beide gleich (je 25 „weiß ich nicht“). **Aber:** Der Effekt kommt fast nur von den vier Personen, die **zuerst** mit Kuratieren gearbeitet haben (4 „weiß ich nicht“, 8 falsch von 18). War das Kuratieren die zweite Aufgabe, ist es kaum anders als ohne (8 gegen 9 bis 10 „weiß ich nicht“).
- **Technisch kein Unterschied beim Ergebnis:** Der Agent hat alle 16 Aufgaben gelöst, ob mit oder ohne Kuratieren. Die Aufgaben waren dafür zu leicht.
- **Beim Kontext selbst schon ein Unterschied:** Von 8 Kuratierungen hat **eine** den Kontext klar verbessert. P04 holte eine wichtige Datei hinein, die im automatischen Kontext fehlte (`data-table-view-options.tsx`, das View-Menü bei #74). **Zwei** haben ihn etwas verschlechtert (P06 und P07, je eine wichtige Stelle weniger), **fünf** blieben gleich. Auf das Ergebnis des Agenten hatte das keinen sichtbaren Einfluss.

## 1. Verständnis: Was haben die Leute dazugelernt?

- 8 Personen (P03 bis P10), jede macht eine Aufgabe **ohne** Kuratieren (C) und eine **mit** (D).
- Gemessen: richtige Antworten im Fragebogen **vorher** und **nachher**, der Zuwachs zählt.

| Aufgabe | Zuwachs ohne (C) | Zuwachs mit (D) | Unterschied |
| --- | ---: | ---: | ---: |
| #74 – Studierendentabelle | +25,0 % | +20,0 % | **−5,0** |
| E – Benachrichtigungen | +12,5 % | +31,2 % | **+18,8** |
| Beide zusammen | | | **+6,9** |

(Prozentpunkte)

- **#74:** Der Unterschied ist genau **eine** richtige Antwort weniger, also praktisch kein Unterschied.
- **E:** Mit Kuratieren **5** neue richtige Antworten, ohne nur **2**.
- **Hält die Richtung?** Ja, egal welche Person man weglässt, bleibt sie positiv (+1,5 bis +11,3), aber immer klein.
- **Die Fragen nur nach dem Lauf** zeigen dasselbe Muster: #74 ohne 3 von 8, mit 1 von 8; E ohne 3 von 8, mit 5 von 8.

[Kennzahlen](../../../studie/auswertung/ergebnisse/kennzahlen.md)

## 2. Antwortverhalten: weniger „weiß ich nicht“, aber nicht mehr richtig

| Nach dem Lauf (je 36 Antworten) | ohne (C) | mit (D) |
| --- | ---: | ---: |
| „Weiß ich nicht“ | 19 | 12 |
| Richtig | 11 | 12 |
| Falsch | 6 | 12 |
| **Zusammen** | **36** | **36** |

36 Antworten je Spalte = #74 mit 5 Fragen × 4 Personen (20) plus E mit 4 Fragen × 4 Personen (16).

- Verglichen werden die Nachher-Bögen: Aufgabe mit Kuratieren gegen Aufgabe ohne, über alle 8 Personen. Jede Person steckt in beiden Spalten.
- Mit Kuratieren trauen sich die Leute **öfter eine Antwort zu**.
- Die zusätzlichen Antworten sind aber **fast alle falsch** (6 falsche, 1 richtige mehr).
- **Kein falsches Selbstvertrauen:** Bei den falschen Antworten waren sie meistens unsicher, „sicher und falsch“ kam nachher nur einmal vor.
- **Reihenfolge:** Der Unterschied steckt fast nur in den Sitzungen, in denen die Aufgabe mit Kuratieren zuerst kam:

| Nach dem Lauf (je 18 Antworten) | weiß nicht | richtig | falsch |
| --- | ---: | ---: | ---: |
| ohne, als 1. Aufgabe | 9 | 6 | 3 |
| ohne, als 2. Aufgabe | 10 | 5 | 3 |
| mit, als 1. Aufgabe | **4** | 6 | **8** |
| mit, als 2. Aufgabe | 8 | 6 | 4 |

Jede Zeile hat 18 Antworten = 2 Personen bei #74 (2 × 5 Fragen = 10) plus 2 Personen bei E (2 × 4 Fragen = 8).

- Je Zeile nur 4 Personen, deshalb nur ein Hinweis. Mögliche Deutung: Wer gleich am Anfang kuratiert, ist danach mutiger beim Raten. Es kann aber auch an den Personen liegen.
- **Offene Deutung:** Macht Kuratieren mutiger beim Raten, oder glauben die Leute, mehr zu verstehen?

## 3. Was sonst noch auffällt

- **Hinweis auf Lernen beim Kuratieren selbst:** Bei E haben die Leute mit Kuratieren vor allem Fragen gelernt, deren Antwort **nicht** in der Zusammenfassung des Agenten stand (+33 gegen +13 Prozentpunkte). Das ist nur ein schwacher Hinweis, weil die Gruppen klein sind.
- **Freie Erklärung:** Die Leute erzählen fast nur, was schon in der Zusammenfassung stand, in beiden Bedingungen.
- **Aufwand:** Kuratieren dauerte **12 bis 15 Minuten** vor dem Lauf.
- **Kontexte sehr unterschiedlich:** von 6 bis 45 Codestellen, die wichtigen Stellen waren aber fast immer drin. Einmal besser (P04 holt die fehlende Datei zum View-Menü), zweimal schlechter (P06 kürzt auf 6 Stellen, P07), fünfmal gleich.
- **Hinweise der Oberfläche:** Die Leute entschieden eher nach Quelltext, Namen und Graph. Ob die Begründungen der Oberfläche (Herkunft, Rang) eine Entscheidung beeinflusst haben, ist **nicht belegt**.
- **Bewertung der Oberfläche (SUS):** im Mittel **74,7**, Spanne 40 bis 90, also insgesamt ordentlich.
- **Wann würden sie es nutzen?** Bei großen oder kritischen Änderungen in fremdem Code, zwei erst, wenn ein direkter Lauf gescheitert ist. Zwei wünschen sich mehr Einstiegshilfe.

[Interviewthemen](../../../studie/auswertung/ergebnisse/uebersicht/interview-themen.md) · [E3](../../../studie/auswertung/ergebnisse/uebersicht/e3.md) · [Agentenergebnis](../../../studie/auswertung/ergebnisse/uebersicht/agentenergebnis.md) · [Übrige](../../../studie/auswertung/ergebnisse/uebrige.md)

## 4. Grenzen, kurz

- **Wenige Leute, wenige und einfache Aufgaben**, deshalb alles nur beschreibend, kein statistischer Test.
- **Aufgabe und Bedingung vermischt:** Jede Person hatte unter C und D eine andere Aufgabe, die Zuteilung war fest und nicht ausgelost.
- **Nicht 100% verblindet:** So gut es geht aber Claude meckert bisschen wIgen solchen dingen: ch kannte beim Werten die Bedingung.
- **Zu leicht für Technik-Aussagen:** Alle Läufe bestanden, deshalb keine Aussage zum technischen Nutzen.
- **Eine Kontrollfrage taugt wenig:** Die Antwort auf E F5 stand in allen Zusammenfassungen.
- **Noch nicht drin:** P02 (Entwickler) und der Pilot PG.
- **Gegengerechnet:** Eine unabhängige Nachrechnung kommt auf dieselben Zahlen, und an den Originaldaten wurde nichts verändert.
