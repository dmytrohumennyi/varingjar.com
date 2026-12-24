> **December 2026 · audio diary · 7 recordings, ≈ 4 h 25 min.** This material was compiled from automatic speech recognition of voice notes the lecturer recorded on the road: at the wheel, at petrol stations, in hotels. The sound is very noisy in places, so only what could be reconstructed with confidence is retold here. **NDA.** The customer, the product, the people, prices and technical details are deliberately not named. Unlike the sessions, the raw transcript is not published. Editorial notes and links are marked separately.

## 0. In short {#tldr}

<div class="table-scroll"><table class="fr-facts">
<tbody>
<tr><th>Goal</th><td>Deliver the first sample of a hardware/software system built by the team to a customer in Germany, bring it up on site and agree on the next steps.</td></tr>
<tr><th>Plan vs reality</th><td>Departure was planned for around 22 November. The trip started on 12 December: <strong>a slip of ≈ 3 weeks</strong> caused by vendors.</td></tr>
<tr><th>Route</th><td>Kyiv → Lviv → Krakovets–Korczowa border crossing → Kraków → rental car → Dresden → western Germany. About 1,900 km one way (editorial estimate from the map).</td></tr>
<tr><th>Result</th><td>The system was fully assembled and started at the customer’s site, but only after manual fixes on the spot. There is a long issue list and an agreement to continue.</td></tr>
<tr><th>Main lesson</th><td>If commissioning happens on the customer’s premises, stabilisation was not finished at home.</td></tr>
</tbody>
</table></div>

## 1. Why the trip started three weeks late {#delay}

The trip was planned for the second half of November; it started on 12 December. The reason is mundane and very typical of hardware projects: **the vendors did not deliver on time**. The deadlines had been agreed in advance, but the work was not finished when it should have been.

The supply chain looked roughly like this (more on it in [Session 2](lecture-02.html)):

- **Printed circuit boards.** Fabrication and assembly by a Chinese contract manufacturer.
- **Components.** Mostly from American and European manufacturers. The team bought some and handed them to the vendors; the vendors bought the rest themselves.
- **Mechanics.** A separate vendor makes the parts from the team’s drawings: part drawings, assembly drawings, a process description. The first generation came out with good quality.
- **Integration and test** by the team, then **the road to the customer**.

The schedule followed the rule **“trust the vendor, but build in a time reserve”**. The reserve was eaten anyway.

@@FIG fr-vendor-chain | Supply chain: components from American and European manufacturers, board fabrication and assembly in China, mechanics from the team’s drawings, then integration and test, then the trip to the customer. Below, a timeline: planned around 22 November, actual 12 December, a slip of about three weeks | A sequential chain: a delay at any link shifts everything after it. A reserve was planned, but it was eaten.@@

> **Editorial note.** In a sequential chain, delays add up while early finishes are usually “lost”: work finished early just waits for the next link. That is why a reserve works better as **one shared buffer at the end of the chain** than spread over every task. This idea underlies E. Goldratt’s [critical chain](https://en.wikipedia.org/wiki/Critical_chain_project_management) method. We modelled task dependencies in Jira in [Session 17](lecture-17.html).

## 2. The route: car, border, rental {#route}

This time the lecturer travelled alone, although he had first planned the trip with company. The road had three legs:

<div class="table-scroll"><table>
<thead><tr><th>Leg</th><th>Transport</th><th>Worth knowing</th></tr></thead>
<tbody>
<tr><td>Kyiv → Lviv</td><td>Own car, via the Zhytomyr highway</td><td>Morning coffee on the highway, overnight stay in Lviv.</td></tr>
<tr><td>Lviv → Krakovets–Korczowa → Kraków</td><td>Own car</td><td>Queue at the border, business-trip papers, overnight stay in Kraków.</td></tr>
<tr><td>Kraków Airport → Dresden → western Germany</td><td>Rental car</td><td>The own car stayed in the airport car park. The last ≈ 400 km are another 3.5–4 hours at the wheel.</td></tr>
<tr><td>Back</td><td>Same way, via Kraków</td><td>A long drive: several diary entries were recorded on the way home.</td></tr>
</tbody>
</table></div>

@@FIG fr-route | Route diagram: Kyiv, the Zhytomyr highway, Lviv (overnight), Krakovets–Korczowa border crossing, Kraków (overnight), Kraków Airport (switch to a rental car), Dresden, western Germany (customer). Own car as far as Kraków, rental car after that | Own car as far as Kraków, rental car after that. Not to scale.@@

### The border {#border}

The border was crossed at **Krakovets–Korczowa**, [one of the largest crossings on Ukraine’s border](https://loda.gov.ua/news/55450), expanded in 2022. There was a queue anyway. The lecturer sends special thanks to the colleagues who prepared and signed the business-trip papers in advance. **You cannot fix paperwork at the border**, so the document pack has to be ready before you leave.

> **Editorial note.** Check the queue before you leave. The [Polish Border Guard](https://granica.gov.pl/) publishes an official estimate for cars, buses and trucks.

## 3. Renting a car: seven rules {#car}

Own car as far as Kraków, then a rental — a “more stable car” for the autobahns. Here is what is worth taking away:

1. **Rent at the airport where you park your own car.** Leave the car in the car park, take only your documents, pick up the rental and drive it up to your own. Move the luggage from boot to boot, no suitcases through the terminal.
2. **The deposit is usually blocked on a credit card.** The lecturer’s debit card was accepted, but do not count on that. Check the terms in advance.
3. **Documents:** passport and driving licence.
4. **Always declare that you will leave the country.** Otherwise you risk a fine. Cross-border use usually costs extra.
5. **Return the car where you picked it up**, or pay a surcharge.
6. **Photograph the car before you drive off.** Not everything, just the dents and scratches. That is your proof the damage was there before you.
7. **Do not leave your phone in the car.** The lecturer found **about 15 phones** of previous renters in the rental car’s Bluetooth list. Better not to pair at all; if you did, delete yourself before returning it.

Also: **bring your own phone holder and charger**; rental cars usually do not have them.

> **Editorial notes.** The US FTC [advises deleting your data from a rental car’s infotainment system](https://www.cisa.gov/news-events/alerts/2016/08/30/ftc-releases-alert-securing-personal-information-when-using-rental) before returning it. Second, many German city centres can only be entered with an [Umweltplakette](https://www.umweltbundesamt.de/umweltzonen-in-deutschland) sticker. This also applies to foreign-registered cars, and ADAC [cites a €100 fine](https://www.adac.de/verkehr/tanken-kraftstoff-antrieb/fahrverbote-umweltzonen/umweltplaketten/) for entering without one. If your rental car has Polish plates, check for the sticker before the satnav routes you through a city centre.

### Don’t rush {#pace}

You can drive 1,000 km in a day. But after two or three such days in a row you are so tired that they are not worth it. Plan legs with overnight stays.

## 4. What to take with you {#pack}

- **Your own coffee, tea and cup.** The lecturer does not travel without them.
- **Food.** He used to bring food and cook right in the hotels; this time, for the first time, he went without supplies. The main rule: **eat properly and balanced**, and keep a snack for the road, at least an apple.
- **Reusable water bottles.** Hiking bottles filled before you set off save you on long legs.
- **Charger and phone holder** (see above).
- **A notebook.** Write down every tool and every small item you take. That way nothing gets left at the customer’s.
- **Tools and fasteners.** A story of its own, see [section 6](#site).

> **Editorial note.** If professional equipment or tools need to be brought into another country temporarily and then taken back, there is the [ATA Carnet](https://en.wikipedia.org/wiki/ATA_Carnet): an international customs document for the temporary admission of exhibition samples and professional equipment. In Ukraine it is issued by the [Chamber of Commerce and Industry](https://wiki.ucci.org.ua/uk/proon/export/karnet-ata). Find out in advance whether you need one and whether it is currently available for your route, not at the border.

## 5. Germany through a hotel window {#hotels}

A hotel on a business trip is more than a bed. Over the years the lecturer has settled on three types, and each shows a different Germany.

<div class="table-scroll"><table>
<thead><tr><th></th><th>Village hotel near a big city</th><th>Chain hotel</th><th>Local independent hotel</th></tr></thead>
<tbody>
<tr><td>Which Germany</td><td>The real one: quiet, winding lanes, private houses</td><td>None: you only feel Germany when you step outside</td><td>The most interesting, “with character”</td></tr>
<tr><td>Service</td><td>Minimal staff, a lot left to your own conscience</td><td>Predictable, the same anywhere</td><td>Depends on the owners</td></tr>
<tr><td>Check-in</td><td>Often no reception: you are sent a room number and a code</td><td>Classic reception</td><td>Varies</td></tr>
</tbody>
</table></div>

A few observations from rural Germany and its hotels:

- **Fences are low and simple.** Wooden picket fences made of well-chosen timber that, it seems, goes unpainted for years without deteriorating. Or flat, dense fences made of sheet material. Massive gates are rare.
- **Yards are not paved with concrete.** Paving stones, or just grass.
- **Cars stand in the yards,** and the garage often serves as a store room or workshop.
- **Everything is tidy, compact and logical.** The houses are small but harmonise with each other.
- **Tourist tax** is often not included in the prepayment; you pay it on site.
- **Bathrooms and interiors** in many hotels are old, although the materials are of good quality.
- **Hotel internet can be slow.** Germany holds on to what works and is reluctant to change it, infrastructure included.

## 6. At the customer’s: the first power-on on someone else’s premises {#site}

This is the main part of the trip and the main engineering lesson.

**What was on site.** This customer office has practically no hardware engineers of its own (the global company has them, but not here). There are managers and a few technicians. There is no proper workshop for cutting, drilling and sawing either. Add the usual rules of someone else’s premises: their own internal processes, and no access to some of the labs.

**The sample had never been powered on before.** The customer’s reaction was predictable: “Come on, switch it on.” The lecturer refused to switch everything on at once. A first power-on is done **in small steps, minimising risk at each one**:

@@FIG fr-bringup | The power-on ladder: 1 analyse schematic, PCB and mechanics; 2 visual inspection; 3 checks against the electrical schematics and measuring electrical characteristics; 4 manual power to each node separately with a low current limit; 5 thermal camera and gradually more current and more start-ups; 6 functional load. Each step only after the previous one succeeded | The first power-on of a new sample. The next step starts only when the previous one passed without surprises. All by hand.@@

All by hand: the boards use many connector and socket types, and every connection has to be checked separately.

**What broke and how it was fixed.**

- **Electronics.** Components had to be desoldered and resoldered, jumper wires added, the schematic analysed to find out how a given block really works. One control function did not work on **any** board. The board literally had to be debugged: finding the right test points, cutting traces, replacing components, removing what was not needed. After that, everything worked.
- **Mechanics.** Here the cause was more mundane: the right washers and fasteners were missing because not everything had been packed at the procurement stage. Improvisation and a trip to a local hardware store followed.

**Panic — and a retrospective.** While the fault was being tracked down, the customer got nervous, and “a thousand unproductive conversations” began. Instead, the lecturer proposed a short, structured **retrospective**: what happened, why, what we change. It was done quickly and produced a concrete plan. We covered the retrospective as a sprint routine in [Session 17](lecture-17.html): what went wrong, what to change, stop and start.

**Result.** In the end the system was fully assembled: the enclosures interconnected, the whole complex built and running. In about a month the customer will take it to their own clients for commissioning. Afterwards the lecturer compiled a **long issue list**. Continuation was discussed too: three possible directions of cooperation (details under NDA).

### Lesson: commissioning at the customer’s is a symptom {#lesson}

The lecturer’s conclusion is blunt. Commissioning on someone else’s premises means **something was not finished at home**. You have to bring spare components, wires, fasteners, standoffs and tools, and someone else’s tools guarantee nothing. All of this could have been avoided if the work had been done on your own premises and the system debugged before the trip.

That is why the demonstration and handover should come **one stage later**, when everything is fine at every stage. In this project the concept stage was passed, but the stabilisation stage was not properly completed. This is exactly what the phases and gates from [Session 13](lecture-13.html) and the levels of physical assembly from [Session 14](lecture-14.html) are for: do not skip a gate, even when you really want to show results.

## 7. After the trip: team and process {#after}

The trip ended with a conversation not with the customer but with the lecturer’s own management. The conclusion: a **refactoring — not of code, but of the team and the process**:

- procurement and packing by checklist, so that not a single washer stays at home;
- catch hardware errors before manufacturing and before the trip, not on site at the customer’s;
- critical roles where estimates keep slipping need full-time engineers.

## 8. Management on the road: directive style and servant leadership {#management}

Long hours at the wheel are a good time to think about leading people. The lecturer distinguishes two styles:

- **Directive.** You set a task, expect it to be done and assess the result. Sounds old-fashioned, but in some teams nothing else works.
- **[Servant leadership](https://en.wikipedia.org/wiki/Servant_leadership)**, a term coined by R. Greenleaf (1970). The leader serves the team: removes obstacles, closes knowledge gaps, pushes decisions through.

The lecturer specialises in teams close to **freelance**: experienced, independent people who sell their time and expect to be paid for it. Pure servant leadership does not work here. What works is a **mix**: directive about priorities and deadlines, serving the team where it cannot cope alone. When an engineer breaks an estimate, the two of them build a new timeline together. When knowledge is missing, the manager closes the question himself. When a decision is needed, the manager goes and gets it. The mix has side effects, but it works.

**A tip about HR.** In most companies an HR business partner is a facilitator, not the one who decides. If something is stuck (say, a salary review the manager “cannot find time for”), go to the person who **makes the decision**, and use HR as support within company policy. On the internal side of hiring, see [Session 18](lecture-18.html) and [Session 19](lecture-19.html).

## 9. The business takeaway: why a customs border costs money {#business}

For European companies a Ukrainian engineering team is both a partner and a competitor: it sells an hour of work for less. But a hardware project is not only hours. **The EU customs border** adds cost and time at every step: buying components, logistics, quality control, shipping finished products. The simpler these procedures become, the more competitive Ukrainian hardware services will be. That, in the lecturer’s view, is why EU integration matters for the engineering business.

One more observation: communication is easiest with Poles (most of a conversation is understandable without translation), then with Germans. And Polish roads have improved so much that the German autobahns should watch their lead.

## 10. Checklist for your first business trip {#checklist}

<div class="table-scroll"><table>
<thead><tr><th>When</th><th>What to do</th></tr></thead>
<tbody>
<tr><td>Weeks before</td><td>Plan one shared buffer for the vendor chain. Make sure the sample was stabilised at home, not “we’ll finish it on site”.</td></tr>
<tr><td>A few days before</td><td>Prepare the business-trip papers. Pack spare components, fasteners and tools from a list. Find out whether you need an ATA Carnet.</td></tr>
<tr><td>Before the border</td><td>Check the queue. Keep passport, driving licence and business-trip papers at hand.</td></tr>
<tr><td>Car rental</td><td>Credit card for the deposit, cross-border use declared, photos of damage, your own holder and charger. Check the Umweltplakette.</td></tr>
<tr><td>On the road</td><td>Sensible legs, proper food, water, a snack.</td></tr>
<tr><td>At the customer’s</td><td>Power on by the ladder, step by step. Write down every issue. If panic starts, run a retrospective instead of arguing.</td></tr>
<tr><td>Leaving</td><td>Check the tools against your notebook. Delete your phone from the car. Return the car where you picked it up.</td></tr>
<tr><td>Afterwards</td><td>Issue list, retro with the team, changes in the process.</td></tr>
</tbody>
</table></div>

## 11. What from the course worked here {#course}

<div class="table-scroll"><table>
<thead><tr><th>Course topic</th><th>Where it showed up on the trip</th></tr></thead>
<tbody>
<tr><td><a href="lecture-02.html">Session 2</a> · physical delivery chain</td><td>The whole chain from the lecture, live: sourcing, fabrication, assembly, shipping/customs, bring-up and rework. Plus a delay that rolled down it all the way to the trip.</td></tr>
<tr><td><a href="lecture-13.html">Session 13</a> · phases, gates, cone of uncertainty</td><td>The concept stage was passed, stabilisation was not. Demonstrate one stage later.</td></tr>
<tr><td><a href="lecture-14.html">Session 14</a> · HARA, assembly levels, epic plan</td><td>The power-on ladder: every step reduces risk before you add current.</td></tr>
<tr><td><a href="lecture-17.html">Session 17</a> · preconditions, dependencies, retrospective</td><td>Papers, procurement and packing are preconditions of the trip, not trifles. And a retrospective replaced “a thousand unproductive conversations” at the customer’s.</td></tr>
<tr><td><a href="lecture-18.html">Session 18</a>, <a href="lecture-19.html">19</a> · hiring and management</td><td>Full-time engineers in critical roles, directive style combined with servant leadership, the role of HR.</td></tr>
</tbody>
</table></div>

Remember [the second assessment task](lecture-17.html#assessment-2), with a trip to a real conference and a customer meeting? This report is the same task, done for real by the lecturer.
