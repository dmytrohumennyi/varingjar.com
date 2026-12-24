> **Dezember 2026 · Audiotagebuch · 7 Aufnahmen, ≈ 4 h 25 min.** Das Material beruht auf der automatischen Spracherkennung von Sprachnotizen, die der Dozent unterwegs aufgenommen hat: am Steuer, an Tankstellen, in Hotels. Der Ton ist stellenweise sehr verrauscht, daher wird nur wiedergegeben, was sich sicher rekonstruieren ließ. **NDA.** Kunde, Produkt, Personen, Preise und technische Details werden bewusst nicht genannt. Anders als bei den Einheiten wird das Rohtranskript nicht veröffentlicht. Redaktionelle Anmerkungen und Links sind gesondert gekennzeichnet.

## 0. Kurz gesagt {#tldr}

<div class="table-scroll"><table class="fr-facts">
<tbody>
<tr><th>Ziel</th><td>Das erste Muster eines vom Team entwickelten Hardware-/Software-Systems zu einem Kunden nach Deutschland bringen, vor Ort in Betrieb nehmen und die nächsten Schritte vereinbaren.</td></tr>
<tr><th>Plan und Ist</th><td>Geplant war die Abfahrt um den 22. November. Losgefahren wurde am 12. Dezember: <strong>≈ 3 Wochen Verzug</strong> wegen der Lieferanten.</td></tr>
<tr><th>Route</th><td>Kyjiw → Lwiw → Grenzübergang Krakowez–Korczowa → Krakau → Mietwagen → Dresden → Westdeutschland. Rund 1.900 km pro Strecke (redaktionelle Schätzung nach Karte).</td></tr>
<tr><th>Ergebnis</th><td>Das System wurde beim Kunden vollständig aufgebaut und gestartet, allerdings erst nach Nacharbeiten von Hand vor Ort. Es gibt eine lange Mängelliste und die Vereinbarung, weiterzumachen.</td></tr>
<tr><th>Wichtigste Lehre</th><td>Findet die Inbetriebnahme beim Kunden statt, wurde die Stabilisierung zu Hause nicht abgeschlossen.</td></tr>
</tbody>
</table></div>

## 1. Warum drei Wochen später losgefahren wurde {#delay}

Geplant war die Reise für die zweite Novemberhälfte, losgefahren wurde am 12. Dezember. Der Grund ist banal und typisch für Hardware-Projekte: **Die Lieferanten wurden nicht rechtzeitig fertig.** Die Termine waren vorab vereinbart, die Arbeit aber nicht pünktlich abgeschlossen.

Die Lieferkette sah ungefähr so aus (mehr dazu in [Einheit 2](lecture-02.html)):

- **Leiterplatten.** Fertigung und Bestückung bei einem chinesischen Auftragsfertiger.
- **Bauteile.** Überwiegend von amerikanischen und europäischen Herstellern. Einen Teil kaufte das Team und gab ihn an die Lieferanten weiter, den Rest kauften die Lieferanten selbst.
- **Mechanik.** Ein eigener Lieferant fertigt die Teile nach den Zeichnungen des Teams: Einzelteil- und Zusammenbauzeichnungen, Prozessbeschreibung. Die erste Generation war qualitativ gut.
- **Integration und Test** beim Team, danach **die Fahrt zum Kunden**.

Der Zeitplan folgte der Regel **„Vertraue dem Lieferanten, aber plane eine Zeitreserve ein“**. Die Reserve wurde trotzdem aufgebraucht.

@@FIG fr-vendor-chain | Lieferkette: Bauteile von amerikanischen und europäischen Herstellern, Leiterplattenfertigung und Bestückung in China, Mechanik nach Zeichnungen des Teams, danach Integration und Test, danach die Reise zum Kunden. Darunter eine Zeitachse: geplant um den 22. November, tatsächlich 12. Dezember, rund drei Wochen Verzug | Eine sequenzielle Kette: Verzögert sich ein Glied, verschiebt sich alles danach. Eine Reserve war eingeplant, wurde aber aufgebraucht.@@

> **Redaktionelle Anmerkung.** In einer sequenziellen Kette addieren sich Verzögerungen, während ein früherer Abschluss meist „verloren“ geht: Früh fertige Arbeit wartet einfach auf das nächste Glied. Deshalb wirkt eine Reserve besser als **ein gemeinsamer Puffer am Ende der Kette** statt verteilt auf jede Aufgabe. Diese Idee liegt der Methode der [kritischen Kette](https://en.wikipedia.org/wiki/Critical_chain_project_management) von E. Goldratt zugrunde. Abhängigkeiten zwischen Aufgaben haben wir in Jira in [Einheit 17](lecture-17.html) modelliert.

## 2. Die Route: Auto, Grenze, Mietwagen {#route}

Diesmal reiste der Dozent allein, obwohl er die Fahrt zunächst in Begleitung geplant hatte. Die Strecke bestand aus drei Abschnitten:

<div class="table-scroll"><table>
<thead><tr><th>Abschnitt</th><th>Verkehrsmittel</th><th>Gut zu wissen</th></tr></thead>
<tbody>
<tr><td>Kyjiw → Lwiw</td><td>Eigenes Auto, über die Schytomyr-Fernstraße</td><td>Morgenkaffee an der Strecke, Übernachtung in Lwiw.</td></tr>
<tr><td>Lwiw → Krakowez–Korczowa → Krakau</td><td>Eigenes Auto</td><td>Warteschlange an der Grenze, Dienstreisepapiere, Übernachtung in Krakau.</td></tr>
<tr><td>Flughafen Krakau → Dresden → Westdeutschland</td><td>Mietwagen</td><td>Das eigene Auto blieb auf dem Flughafenparkplatz. Die letzten ≈ 400 km sind noch einmal 3,5–4 Stunden am Steuer.</td></tr>
<tr><td>Zurück</td><td>Derselbe Weg über Krakau</td><td>Eine lange Fahrt: Mehrere Tagebucheinträge entstanden auf dem Heimweg.</td></tr>
</tbody>
</table></div>

@@FIG fr-route | Routenschema: Kyjiw, Schytomyr-Fernstraße, Lwiw (Übernachtung), Grenzübergang Krakowez–Korczowa, Krakau (Übernachtung), Flughafen Krakau (Wechsel in den Mietwagen), Dresden, Westdeutschland (Kunde). Eigenes Auto bis Krakau, danach Mietwagen | Eigenes Auto bis Krakau, danach Mietwagen. Nicht maßstabsgetreu.@@

### Die Grenze {#border}

Die Grenze wurde am Übergang **Krakowez–Korczowa** überquert, [einem der leistungsfähigsten Übergänge an der ukrainischen Grenze](https://loda.gov.ua/news/55450), der 2022 ausgebaut wurde. Eine Warteschlange gab es trotzdem. Besonderer Dank des Dozenten geht an die Kollegen, die die Dienstreisepapiere vorab vorbereitet und unterschrieben haben. **An der Grenze lässt sich nichts mehr nachreichen**, daher muss das Dokumentenpaket vor der Abfahrt fertig sein.

> **Redaktionelle Anmerkung.** Prüfen Sie die Warteschlange vor der Abfahrt. Eine offizielle Einschätzung für Pkw, Busse und Lkw veröffentlicht der [polnische Grenzschutz](https://granica.gov.pl/).

## 3. Mietwagen: sieben Regeln {#car}

Eigenes Auto bis Krakau, danach ein Mietwagen, ein „stabileres Auto“ für die Autobahnen. Das lohnt sich mitzunehmen:

1. **Mieten Sie am Flughafen, an dem Sie Ihr eigenes Auto parken.** Auto auf dem Parkplatz abstellen, nur die Papiere mitnehmen, Mietwagen abholen und zum eigenen Auto fahren. Gepäck von Kofferraum zu Kofferraum umladen, keine Koffer durchs Terminal.
2. **Die Kaution wird meist auf einer Kreditkarte geblockt.** Beim Dozenten ging die Debitkarte durch, verlassen sollten Sie sich darauf nicht. Klären Sie die Bedingungen vorab.
3. **Dokumente:** Reisepass und Führerschein.
4. **Melden Sie die Fahrt ins Ausland unbedingt an.** Sonst droht eine Strafe. Grenzüberschreitende Fahrten kosten meist extra.
5. **Geben Sie den Wagen dort zurück, wo Sie ihn abgeholt haben**, sonst wird ein Aufpreis fällig.
6. **Fotografieren Sie das Auto vor der Abfahrt.** Nicht alles, sondern Dellen und Kratzer. Das ist Ihr Beweis, dass die Schäden schon vorher da waren.
7. **Lassen Sie Ihr Telefon nicht im Auto zurück.** In der Bluetooth-Liste des Mietwagens fand der Dozent **etwa 15 Telefone** früherer Mieter. Besser gar nicht koppeln; wenn doch, löschen Sie sich vor der Rückgabe.

Außerdem: **Handyhalterung und Ladekabel selbst mitbringen**, im Mietwagen gibt es sie meist nicht.

> **Redaktionelle Anmerkungen.** Die US-Handelsbehörde FTC [rät, die eigenen Daten vor der Rückgabe aus dem Infotainment-System des Mietwagens zu löschen](https://www.cisa.gov/news-events/alerts/2016/08/30/ftc-releases-alert-securing-personal-information-when-using-rental). Zweitens: In viele deutsche Innenstädte darf man nur mit [Umweltplakette](https://www.umweltbundesamt.de/umweltzonen-in-deutschland) fahren. Das gilt auch für im Ausland zugelassene Autos, und der ADAC [nennt 100 € Bußgeld](https://www.adac.de/verkehr/tanken-kraftstoff-antrieb/fahrverbote-umweltzonen/umweltplaketten/) für die Einfahrt ohne Plakette. Hat Ihr Mietwagen polnische Kennzeichen, prüfen Sie die Plakette, bevor das Navi Sie durch eine Innenstadt führt.

### Nicht hetzen {#pace}

1.000 km an einem Tag sind machbar. Nach zwei, drei solchen Tagen hintereinander ist man aber so müde, dass es sich nicht lohnt. Planen Sie Abschnitte mit Übernachtungen.

## 4. Was mitnehmen {#pack}

- **Eigener Kaffee, Tee und eine eigene Tasse.** Ohne sie fährt der Dozent nicht los.
- **Essen.** Früher hat er Essen mitgenommen und direkt im Hotel gekocht; diesmal fuhr er zum ersten Mal ohne Vorräte. Die wichtigste Regel: **ordentlich und ausgewogen essen**, und für unterwegs einen Snack dabeihaben, wenigstens einen Apfel.
- **Mehrweg-Wasserflaschen.** Vor der Abfahrt gefüllte Outdoor-Flaschen retten lange Abschnitte.
- **Ladekabel und Handyhalterung** (siehe oben).
- **Ein Notizbuch.** Schreiben Sie jedes Werkzeug und jede Kleinigkeit auf, die Sie mitnehmen. So bleibt beim Kunden nichts liegen.
- **Werkzeug und Befestigungsteile.** Eine eigene Geschichte, siehe [Abschnitt 6](#site).

> **Redaktionelle Anmerkung.** Müssen Berufsausrüstung oder Werkzeug vorübergehend in ein anderes Land eingeführt und wieder ausgeführt werden, gibt es das [Carnet ATA](https://trade.ec.europa.eu/access-to-markets/de/glossary/carnet-ata): ein internationales Zolldokument für die vorübergehende Verwendung von Messemustern und Berufsausrüstung. In der Ukraine stellt es die [Industrie- und Handelskammer](https://wiki.ucci.org.ua/uk/proon/export/karnet-ata) aus. Ob Sie es brauchen und ob es für Ihre Route derzeit verfügbar ist, klären Sie vorab, nicht erst an der Grenze.

## 5. Deutschland durchs Hotelfenster {#hotels}

Ein Hotel auf Dienstreise ist mehr als ein Bett. Im Lauf der Jahre haben sich für den Dozenten drei Typen herausgebildet, und jeder zeigt ein anderes Deutschland.

<div class="table-scroll"><table>
<thead><tr><th></th><th>Dorfhotel nahe einer Großstadt</th><th>Kettenhotel</th><th>Lokales unabhängiges Hotel</th></tr></thead>
<tbody>
<tr><td>Welches Deutschland</td><td>Das echte: Ruhe, verwinkelte Gassen, Privathäuser</td><td>Keines: Deutschland spürt man erst, wenn man vor die Tür tritt</td><td>Das interessanteste, „mit Charakter“</td></tr>
<tr><td>Service</td><td>Wenig Personal, vieles liegt in Ihrer eigenen Verantwortung</td><td>Vorhersehbar, überall gleich</td><td>Hängt von den Inhabern ab</td></tr>
<tr><td>Check-in</td><td>Oft ohne Rezeption: Sie bekommen Zimmernummer und Code</td><td>Klassische Rezeption</td><td>Unterschiedlich</td></tr>
</tbody>
</table></div>

Einige Beobachtungen aus dem ländlichen Deutschland und seinen Hotels:

- **Die Zäune sind niedrig und schlicht.** Holzlattenzäune aus gut ausgewähltem Holz, das offenbar jahrelang ungestrichen bleibt und nicht leidet. Oder glatte, dichte Zäune aus Plattenmaterial. Massive Tore sind selten.
- **Höfe werden nicht betoniert.** Pflastersteine oder einfach Rasen.
- **Autos stehen in den Höfen,** die Garage dient oft als Abstellraum oder Werkstatt.
- **Alles ist ordentlich, kompakt und logisch.** Die Häuser sind klein, passen aber zueinander.
- **Die Kurtaxe** ist oft nicht in der Vorauszahlung enthalten, man zahlt sie vor Ort.
- **Bäder und Einrichtung** sind in vielen Hotels alt, die Materialien aber hochwertig.
- **Das Hotel-WLAN kann langsam sein.** Deutschland hält an dem fest, was funktioniert, und ändert es ungern, auch bei der Infrastruktur.

## 6. Beim Kunden: das erste Einschalten auf fremdem Terrain {#site}

Das ist der Kern der Reise und die wichtigste technische Lehre.

**Was vor Ort war.** In diesem Büro des Kunden gibt es praktisch keine eigenen Hardware-Ingenieure (der globale Konzern hat sie, aber nicht hier). Es gibt Manager und einige Techniker. Eine richtige Werkstatt zum Schneiden, Bohren und Sägen gibt es auch nicht. Dazu kommen die üblichen Regeln auf fremdem Terrain: eigene interne Prozesse, und zu einem Teil der Labore gab es keinen Zugang.

**Das Muster war noch nie eingeschaltet worden.** Die Reaktion des Kunden war vorhersehbar: „Los, schalt es ein.“ Der Dozent lehnte es ab, alles auf einmal einzuschalten. Ein erstes Einschalten erfolgt **in kleinen Schritten, mit minimalem Risiko bei jedem**:

@@FIG fr-bringup | Die Einschaltleiter: 1 Schaltplan, Leiterplatte und Mechanik analysieren; 2 Sichtprüfung; 3 Prüfung anhand der Schaltpläne und Bestimmung der elektrischen Kennwerte; 4 jede Baugruppe einzeln von Hand mit niedriger Strombegrenzung versorgen; 5 Wärmebildkamera, schrittweise mehr Strom und mehr Starts; 6 Funktionslast. Jeder Schritt erst nach Erfolg des vorherigen | Das erste Einschalten eines neuen Musters. Der nächste Schritt beginnt erst, wenn der vorherige ohne Überraschungen bestanden ist. Alles von Hand.@@

Alles von Hand: Die Platinen haben viele Stecker- und Buchsentypen, jede Verbindung muss einzeln geprüft werden.

**Was kaputtging und wie es repariert wurde.**

- **Elektronik.** Bauteile mussten aus- und eingelötet, Drahtbrücken gesetzt, der Schaltplan analysiert werden, um herauszufinden, wie eine Baugruppe wirklich arbeitet. Eine Steuerfunktion funktionierte auf **keiner** Platine. Die Platine musste regelrecht debuggt werden: die richtigen Messpunkte suchen, Leiterbahnen auftrennen, Bauteile tauschen, Überflüssiges entfernen. Danach funktionierte alles.
- **Mechanik.** Hier war der Grund banaler: Es fehlten passende Unterlegscheiben und Befestigungsteile, weil bei Beschaffung und Verpackung nicht alles eingepackt worden war. Es folgten Improvisation und ein Besuch im örtlichen Baumarkt.

**Panik – und eine Retrospektive.** Während der Fehlersuche wurde der Kunde nervös, und es begannen „tausend unproduktive Gespräche“. Stattdessen schlug der Dozent eine kurze, strukturierte **Retrospektive** vor: Was ist passiert, warum, was ändern wir. Sie war schnell durchgeführt und ergab einen konkreten Plan. Die Retrospektive als Sprint-Routine haben wir in [Einheit 17](lecture-17.html) behandelt: was lief schief, was ändern, stoppen, beginnen.

**Ergebnis.** Am Ende war das System vollständig aufgebaut: Gehäuse miteinander verbunden, der gesamte Komplex montiert und in Betrieb. In etwa einem Monat bringt der Kunde es zu seinen eigenen Kunden zur Inbetriebnahme. Im Anschluss stellte der Dozent eine **lange Mängelliste** zusammen. Auch über die Fortsetzung wurde gesprochen: drei mögliche Richtungen der Zusammenarbeit (Details unter NDA).

### Lehre: Inbetriebnahme beim Kunden ist ein Symptom {#lesson}

Das Fazit des Dozenten ist deutlich. Eine Inbetriebnahme auf fremdem Terrain bedeutet, dass **zu Hause etwas nicht fertig wurde**. Man muss Ersatzbauteile, Drähte, Befestigungsteile, Abstandshalter und Werkzeug mitbringen, und fremdes Werkzeug garantiert nichts. All das ließe sich vermeiden, wenn die Arbeiten auf eigenem Terrain erledigt und das System vor der Reise in Betrieb genommen worden wäre.

Deshalb sollten Vorführung und Übergabe **eine Phase später** stattfinden, wenn auf jeder Stufe alles in Ordnung ist. In diesem Projekt wurde die Konzeptphase durchlaufen, die Stabilisierungsphase aber nicht sauber abgeschlossen. Genau dafür gibt es die Phasen und Gates aus [Einheit 13](lecture-13.html) und die Ebenen des physischen Aufbaus aus [Einheit 14](lecture-14.html): Überspringen Sie kein Gate, auch wenn Sie unbedingt Ergebnisse zeigen wollen.

## 7. Nach der Reise: Team und Prozess {#after}

Die Reise endete mit einem Gespräch nicht mit dem Kunden, sondern mit dem eigenen Management. Das Fazit: ein **Refactoring – nicht des Codes, sondern des Teams und des Prozesses**:

- Beschaffung und Verpackung nach Checkliste, damit keine einzige Unterlegscheibe zu Hause bleibt;
- Hardwarefehler vor Fertigung und Reise finden, nicht vor Ort beim Kunden;
- kritische Rollen, bei denen Schätzungen immer wieder reißen, brauchen festangestellte Vollzeit-Ingenieure.

## 8. Management unterwegs: direktiver Stil und Servant Leadership {#management}

Lange Stunden am Steuer sind eine gute Zeit, über Führung nachzudenken. Der Dozent unterscheidet zwei Stile:

- **Direktiv.** Aufgabe stellen, Erledigung erwarten, Ergebnis bewerten. Klingt altmodisch, aber in manchen Teams geht es nicht anders.
- **[Servant Leadership](https://en.wikipedia.org/wiki/Servant_leadership)**, ein Begriff von R. Greenleaf (1970). Die Führungskraft dient dem Team: räumt Hindernisse aus dem Weg, schließt Wissenslücken, setzt Entscheidungen durch.

Der Dozent ist auf Teams spezialisiert, die dem **Freelance-Modell** nahekommen: erfahrene, selbstständige Leute, die ihre Zeit verkaufen und dafür bezahlt werden wollen. Reines Servant Leadership funktioniert hier nicht. Was funktioniert, ist eine **Mischung**: direktiv bei Prioritäten und Terminen, dem Team dienen, wo es allein nicht weiterkommt. Reißt ein Ingenieur eine Schätzung, bauen beide gemeinsam eine neue Zeitlinie. Fehlt Wissen, schließt der Manager die Frage selbst. Wird eine Entscheidung gebraucht, holt der Manager sie ein. Die Mischung hat Nebenwirkungen, aber sie funktioniert.

**Ein Tipp zu HR.** In den meisten Firmen ist der HR Business Partner ein Moderator, nicht derjenige, der entscheidet. Hängt etwas fest (etwa eine Gehaltsüberprüfung, für die der Manager „keine Zeit findet“), gehen Sie zu der Person, die **entscheidet**, und nutzen Sie HR als Unterstützung im Rahmen der Firmenrichtlinien. Zur Innenseite der Personalauswahl siehe [Einheit 18](lecture-18.html) und [Einheit 19](lecture-19.html).

## 9. Das geschäftliche Fazit: warum eine Zollgrenze Geld kostet {#business}

Für europäische Firmen ist ein ukrainisches Ingenieurteam zugleich Partner und Konkurrent: Es verkauft die Arbeitsstunde günstiger. Ein Hardware-Projekt besteht aber nicht nur aus Stunden. **Die EU-Zollgrenze** kostet bei jedem Schritt Geld und Zeit: Bauteilbeschaffung, Logistik, Qualitätskontrolle, Versand fertiger Produkte. Je einfacher diese Verfahren werden, desto wettbewerbsfähiger wird ukrainischer Hardware-Service. Deshalb ist die EU-Integration aus Sicht des Dozenten für das Ingenieurgeschäft wichtig.

Noch eine Beobachtung: Am leichtesten ist die Verständigung mit Polen (das meiste versteht man ohne Übersetzung), danach mit Deutschen. Und die polnischen Straßen sind so viel besser geworden, dass die deutschen Autobahnen auf ihren Vorsprung achten sollten.

## 10. Checkliste für Ihre erste Dienstreise {#checklist}

<div class="table-scroll"><table>
<thead><tr><th>Wann</th><th>Was tun</th></tr></thead>
<tbody>
<tr><td>Wochen vorher</td><td>Einen gemeinsamen Puffer für die Lieferantenkette einplanen. Sicherstellen, dass das Muster zu Hause stabilisiert wurde, statt „machen wir vor Ort fertig“.</td></tr>
<tr><td>Einige Tage vorher</td><td>Dienstreisepapiere vorbereiten. Ersatzbauteile, Befestigungsteile und Werkzeug nach Liste packen. Klären, ob ein Carnet ATA nötig ist.</td></tr>
<tr><td>Vor der Grenze</td><td>Warteschlange prüfen. Pass, Führerschein und Dienstreisepapiere griffbereit haben.</td></tr>
<tr><td>Mietwagen</td><td>Kreditkarte für die Kaution, Auslandsfahrt angemeldet, Schadensfotos, eigene Halterung und eigenes Ladekabel. Umweltplakette prüfen.</td></tr>
<tr><td>Unterwegs</td><td>Vernünftige Abschnitte, ordentliches Essen, Wasser, Snack.</td></tr>
<tr><td>Beim Kunden</td><td>Einschalten nach der Leiter, Schritt für Schritt. Jeden Mangel notieren. Bei Panik eine Retrospektive statt Streit.</td></tr>
<tr><td>Abreise</td><td>Werkzeug mit dem Notizbuch abgleichen. Eigenes Telefon aus dem Auto löschen. Wagen dort zurückgeben, wo er abgeholt wurde.</td></tr>
<tr><td>Danach</td><td>Mängelliste, Retro mit dem Team, Änderungen im Prozess.</td></tr>
</tbody>
</table></div>

## 11. Was aus dem Kurs hier funktioniert hat {#course}

<div class="table-scroll"><table>
<thead><tr><th>Kursthema</th><th>Wo es auf der Reise auftauchte</th></tr></thead>
<tbody>
<tr><td><a href="lecture-02.html">Einheit 2</a> · physische Delivery Chain</td><td>Die ganze Kette aus der Vorlesung live: Sourcing, Fertigung, Montage, Shipping/Zoll, Bring-up und Rework. Dazu ein Verzug, der sie bis zur Reise hinunterrollte.</td></tr>
<tr><td><a href="lecture-13.html">Einheit 13</a> · Phasen, Gates, Unsicherheitskegel</td><td>Die Konzeptphase wurde durchlaufen, die Stabilisierung nicht. Eine Phase später vorführen.</td></tr>
<tr><td><a href="lecture-14.html">Einheit 14</a> · HARA, Aufbauebenen, Epic-Plan</td><td>Die Einschaltleiter: Jeder Schritt senkt das Risiko, bevor mehr Strom kommt.</td></tr>
<tr><td><a href="lecture-17.html">Einheit 17</a> · Preconditions, Abhängigkeiten, Retrospektive</td><td>Papiere, Beschaffung und Verpackung sind Voraussetzungen der Reise, keine Kleinigkeiten. Und eine Retrospektive ersetzte beim Kunden „tausend unproduktive Gespräche“.</td></tr>
<tr><td><a href="lecture-18.html">Einheit 18</a>, <a href="lecture-19.html">19</a> · Einstellung und Management</td><td>Festangestellte Ingenieure in kritischen Rollen, direktiver Stil kombiniert mit Servant Leadership, die Rolle von HR.</td></tr>
</tbody>
</table></div>

Erinnern Sie sich an [die zweite Prüfungsaufgabe](lecture-17.html#assessment-2) mit der Reise zu einer echten Konferenz und einem Kundentermin? Dieser Bericht ist dieselbe Aufgabe, vom Dozenten tatsächlich erledigt.
