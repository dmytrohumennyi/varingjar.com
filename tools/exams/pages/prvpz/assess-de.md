<!-- PANEL rules -->

## 1. Bewertungssystem {#system}

Die Endnote besteht aus zwei Teilen, die zusammen **nie mehr als 100 Punkte** ergeben.

| Bestandteil | Punkte | Quelle |
|---|---|---|
| **Semesterrating** | bis 100 | Anwesenheit und Mitarbeit, selbstständige Arbeit (zweite Überprüfung), Bonuspunkte aus dem Abschlusstreffen. Bereits im KPI Campus eingetragen |
| **Prüfungskarte** | bis {{VALUE}} | Schriftliche elektronische Antwort auf eine zufällige Karte: 5 Theoriefragen und 1 praktische Aufgabe |
| **Ergebnis** | bis 100 | **Ergebnis = min(100; Semesterrating + Punkte der Karte)** |

- **60 oder mehr im Semester** – der Leistungsnachweis ist bereits erreicht. Eine Karte kann man **freiwillig** beantworten, um die Note zu verbessern.
- **Unter 60** – in der Prüfungsphase werden die **fehlenden Punkte nachgeholt**, indem man eine Karte beantwortet.
- Die Punkte der Karte werden zum Semesterrating **addiert**, das Ergebnis aber auf 100 begrenzt: Wer mit 85 kommt und 30 erzielt, erhält 100, nicht 115.
- Eine Karte bringt höchstens {{VALUE}} Punkte. Bei einem Semesterrating **unter {{MIN_SEM}}** reicht selbst eine perfekte Antwort nicht für 60 – wenden Sie sich vorab an den Dozenten.

**Beispiele.**

| Semester | Karte | Rechnung | Ergebnis | Resultat |
|---|---|---|---|---|
| 53 | 12 | 53 + 12 | 65 | bestanden (befriedigend) |
| 57 | 2 | 57 + 2 | 59 | nicht bestanden – 1 Punkt fehlt |
| 72 | 20 | 72 + 20 | 92 | bestanden (sehr gut) |
| 85 | 30 | 85 + 30 = 115 → 100 | 100 | bestanden (ausgezeichnet) |

**Skala** (Ratingsystem der KPI):

| Punkte | Note | Bestanden |
|---|---|---|
| 95–100 | ausgezeichnet | ja |
| 85–94 | sehr gut | ja |
| 75–84 | gut | ja |
| 65–74 | befriedigend | ja |
| 60–64 | ausreichend | ja |
| unter 60 | ungenügend | nein |

## 2. Wert der Karte und Genauigkeit der Antwort {#price}

Eine Karte ist **{{VALUE}} Punkte** wert:

| Teil der Karte | Anzahl | Punkte je | Gesamt |
|---|---|---|---|
| Theoriefragen (je eine aus den {{BLOCKS}} Kursblöcken) | {{BLOCKS}} | 0–{{Q_PTS}} | {{THEORY_TOTAL}} |
| Praktische Aufgabe | 1 | 0–{{PRAC_PTS}} | {{PRAC_PTS}} |
| **Gesamt** | | | **{{VALUE}}** |

**Bewertung der Genauigkeit einer Theorieantwort (0–{{Q_PTS}}):**

| Punkte | Bedeutung |
|---|---|
| **5** | Genau und vollständig, Kursbegriffe korrekt verwendet, Beispiel aus einer Einheit oder dem eigenen Unternehmen |
| **4** | Richtig, mit kleinen Ungenauigkeiten oder ohne Beispiel |
| **3** | Der Kern stimmt, aber ein wesentlicher Teil fehlt oder es gibt eine erhebliche Ungenauigkeit |
| **2** | Bruchstückhaft: einzelne richtige Aussagen, Begriffe verwechselt |
| **1** | Nur allgemeine Worte zum Thema |
| **0** | Keine Antwort oder falsche Antwort |

**Bewertung der praktischen Aufgabe (0–{{PRAC_PTS}}):**

| Kriterium | Punkte | Was geprüft wird |
|---|---|---|
| Methode | 0–5 | Der richtige Ansatz oder das richtige Kursartefakt (HARA-Tabelle, Kapazitätsrechnung, Stellenkarte usw.) |
| Ergebnis | 0–5 | Zahlen stimmen, das Artefakt ist vollständig und brauchbar |
| Begründung | 0–5 | Es wird erklärt, warum die Lösung so ist, mit Bezug zur Praxis oder zum eigenen Unternehmen |

Bewertet wird der **Inhalt**, nicht die Länge: Eine kurze, genaue Antwort ist besser als eine lange, allgemeine. Wörtlich aus den Mitschriften kopierte oder KI-generierte Antworten erhalten 0 Punkte.

## 3. Prüfungsregeln {#rules}

> **Angenommen wird nur eine Antwort – die erste.** Ein erneutes Absenden ist nicht möglich. Reichen die Punkte nicht, gibt es den nächsten Versuch **erst in der nächsten Prüfungsphase**.

1. **Das Format ist elektronisch und schriftlich.** Die Prüfung findet im Formular unten auf dieser Seite statt; die Antworten gehen automatisch per E-Mail an den Dozenten.
2. **Ihre Daten und der Code.** Geben Sie vollständigen Namen, Gruppe und die E-Mail-Adresse an, die Sie an der Universität nutzen. An diese Adresse geht ein **Einmalcode** (15 Minuten gültig) – ohne ihn öffnet sich die Karte nicht. Danach wird die Antwort im KPI Campus angerechnet – prüfen Sie die Angaben. Hat der Dozent die Gruppenliste hochgeladen, erhalten nur gelistete Studierende eine Karte.
3. **Eine zufällige Karte.** Nach Eingabe des Codes wählt der Server zufällig eine der {{TICKETS}} Karten (Zufallsgenerator von Google; gleichmäßige Verteilung, damit sich in einer Gruppe möglichst wenig wiederholt). Auswählen oder tauschen ist nicht möglich.
4. **Die Karte ist an Sie gebunden.** Neu laden, ein anderer Browser oder ein anderes Gerät zeigen **dieselbe** Karte (über E-Mail sowie Name und Gruppe), und jeder erneute Zugriff wird protokolliert. Absenden geht nur aus dem zuletzt geöffneten Fenster.
5. **Zeit – {{TIME_LIMIT}} Minuten** ab Erhalt der Karte, gemessen vom Server, nicht von Ihrem Rechner. Eine spätere Antwort wird angenommen, aber als verspätet markiert; der Dozent kann die Note senken.
6. **Ein Entwurf wird** während des Schreibens im Browser gespeichert, gesendet wird aber nur über „Antwort absenden“.
7. **Selbstständig.** Ohne Hilfe anderer Personen und ohne KI-Assistenten. Die Kursmitschriften sind zur Vorbereitung offen, die Antwort schreiben Sie in eigenen Worten.
8. **Bestätigung.** Nach dem Absenden sehen Sie eine Meldung und einen **Quittungscode** und erhalten eine Quittung mit einer Kopie Ihrer Antwort per E-Mail. Bewahren Sie den Code auf: Er belegt, dass die Antwort genau so angenommen wurde.
9. **Das Ergebnis** erscheint nach der Korrektur im KPI Campus. Bei Widerspruch senden Sie dem Dozenten eine begründete Stellungnahme.
10. **Datum und Uhrzeit** stehen in der Ankündigung des Dozenten. Außerhalb dieses Zeitfensters öffnet sich das Formular nicht.

### Redlichkeit und Schutz vor Täuschung {#integrity}

| Risiko | Was das System tut |
|---|---|
| Jemand legt die Prüfung für Sie ab | Einmalcode an Ihre E-Mail; falls vorhanden, Abgleich mit der Gruppenliste |
| Zweiter Versuch oder „Neuziehen“ der Karte | Karte, Sitzungstoken und Antwort sind serverseitig an Sie gebunden; nur die erste Antwort zählt; erneute Zugriffe werden gezählt |
| Austausch von Antworten | Zufällige Karten ohne Wiederholung, solange freie da sind; automatische Ähnlichkeitsprüfung mit Antworten anderer |
| Kopieren fertiger Texte oder KI | Einfügen in Antwortfelder ist deaktiviert; Einfüge- und Kopierversuche, Verlassen der Seite, Zeit außerhalb und der Anteil selbst getippten Textes werden erfasst |
| Fälschung einer Antwort oder Quittung | Antworten liegen auf dem Server des Dozenten; jede angenommene Antwort hat einen kryptografisch signierten Quittungscode |

Diese Daten sind ein Hinweis, kein Urteil. Im Zweifel **kann der Dozent zu einer kurzen mündlichen Überprüfung** (5–10 Minuten) zu den Fragen Ihrer Karte einladen. Wird die Selbstständigkeit nicht bestätigt, gibt es 0 Punkte für die Karte.

<!-- PANEL tickets -->

## Wie man sich vorbereitet {#prepare}

- **Bereiten Sie sich auf die ganze Liste vor.** Andere Fragen gibt es nicht, aber welche der {{TICKETS}} Karten Sie erhalten, entscheidet der Generator – Sie müssen also alle kennen. Die Prüfung findet auf Ukrainisch statt, daher sind die Karten in der Unterrichtssprache.
- Jede Frage verlinkt auf die Einheit, in der das Thema behandelt wurde. Die Mitschriften aller 19 Einheiten stehen auf der [Kursseite](index.html).
- Jede Karte enthält je eine Frage aus jedem Block:

| Block | Thema | Einheiten |
|---|---|---|
| A | Eingebettete Systeme, Team und Geschäftsmodelle | 1–2, 5 |
| B | Vom unbekannten Unternehmen zum Kunden: Lead, Messe, Discovery, RFI/RFQ, Proposal | 3–4, 7–12 |
| C | Normen, Anforderungen, Architektur, Phasen, Preismodelle und Risiken | 5–6, 13–14 |
| D | Delivery: Kanban, Scrum, Trello, Jira, Sprintplanung | 15–17 |
| E | Menschen: Billable- und Non-billable-Einstellung, Stellenkarte, Gespräch, Angebot | 18–19 |

- **Praktische Aufgaben** löst man am besten am Beispiel des **eigenen Unternehmens** aus der zweiten Überprüfung ([Einheit 17](lecture-17.html#assessment-2)) – so zeigen Sie Methode und Praxisbezug zugleich.
- Selbsttest: Wenn Sie in 5–7 Minuten eine Antwort mit Beispiel schreiben können, sind Sie bereit für 4–5 Punkte. Für die ganze Karte gibt es {{TIME_LIMIT}} Minuten – üben Sie, knapp zu schreiben.

## Prüfungskarten {#tickets-list}

<!-- TICKETS -->

<!-- PANEL exam -->

## Ablauf der Prüfung

1. **Daten und Code.** Name, Gruppe, Universitäts-E-Mail → ein Einmalcode per E-Mail.
2. **Eine zufällige Karte.** Der Server wählt eine Karte und startet einen {{TIME_LIMIT}}-Minuten-Timer.
3. **Antwort und Quittung.** {{BLOCKS}} Theoriefragen und eine praktische Aufgabe → „Absenden“ → Quittung per E-Mail.

**Nur eine Antwort – die erste.** Eine Wiederholung ist erst in der nächsten Prüfungsphase möglich. Die vollständigen Regeln stehen im Reiter „Regeln“.

<!-- TOOL -->
