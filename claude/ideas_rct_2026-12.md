# RCT-Ideen für den BOP-HH-Call (Stand 07.12.2026)

Grundlage: die Ideendokumente v1 bis v3 und die Designnotizen in `Tristan Paper/04_Ideas/`,
der Katalog aller bisherigen BOP-HH-Experimente (`Tristan Paper/00_Archiv/catalog/`) und
eine Webrecherche (Quellen unten). Ziel: mindestens B-Journal, kausaler Befund, aktuelles Thema.

## Warum ein eigenes RCT

Die bisherigen Ideen werten vorhandene BOP-HH-Daten aus (Ereignisstudien, Re-Analysen fremder
RCTs). Sie scheitern immer wieder an zwei Punkten:

- **Identifikation:** ob das Interviewdatum im SUF tagesgenau vorliegt, ist ungeklärt. Dazu
  kommen Antizipation und gleichzeitige Ereignisse.
- **Wettlauf mit Bundesbank-Insidern:** bei ihren eigenen Experimenten sind die Teams im
  Vorteil, die sie entworfen haben.

Ein eigenes RCT löst beides. Das Risiko verschiebt sich auf zwei andere Fragen: Ist das Thema
neu, und zählen angegebene Absichten statt echtem Verhalten?

## Rahmen des Calls

- Einmal im Jahr, für Bundesbank- und externe Forscher. Laut einer Bundesbank-Präsentation
  vom Juni 2024 im **Herbst** für die Wellen März bis September, Slots von **3 oder 6 Fragen
  oder ein RCT**.
- Aktueller Termin nicht gefunden. **Bei bop-hh@bundesbank.de nachfragen.** Verpasst man den
  Call 2026, wird es der Call im Herbst 2027 mit Feldphase 2028.
- Kostenlos dabei sind die Kernfragen jeder Welle (Inflationserwartung als Punkt und
  Verteilung, Einkommens- und Konsumerwartungen, Hauspreise). Laut dem Report vom 26.05.2026
  bleiben Befragte drei Wellen in Folge im Panel: dann lässt sich in t+1 und t+2 nachmessen,
  ob ein Effekt anhält oder sich in Handlungen zeigt. Bestätigen lassen.
- **Power:** bei 1.000 bzw. 1.500 Personen pro Arm liegt der kleinste sicher nachweisbare
  Effekt (MDE) bei etwa 0,125 bzw. 0,10 Standardabweichungen (paarweiser Vergleich,
  alpha = 0,05, Power 80 %, ohne Kontrollvariablen). Also höchstens drei Arme.

## Vier Ideen

### A. Start des Altersvorsorgedepots 2027 (Empfehlung)

- **Anlass:** Riester-Reform beschlossen (Bundestag 27.03.2026, Bundesrat 08.05.2026). Das
  Depot ohne Garantiezwang startet am 01.01.2027, gefördert mit 50 Cent pro eingezahltem Euro.
  Dazu die Frühstart-Rente (Bundestag 16.10.2026).
- **Frage:** Bremst Unkenntnis über Förderung, Rendite oder Kosten den Einstieg?
- **Design:** Vorwissen abfragen (erwartete Rendite, Kenntnis der Förderung), dann drei Arme:
  (1) Förderung als implizite Rendite, (2) historische Rendite und Schwankung von Aktien,
  (3) Kontrolle mit neutraler Information.
- **Outcomes:** Absicht, ein Depot zu eröffnen, geplanter Sparbetrag und Aktienanteil,
  Verdrängung anderer Ersparnisse. In t+1 und t+2: "Haben Sie ein Depot eröffnet?"
- **Kausal:** Wirkung der Information auf Erwartungen und Absichten, per IV die Wirkung der
  Erwartung auf die Absicht.
- **Umsetzbarkeit:** hoch, Timing passt genau, wenn die Feldphase 2027 klappt. Kernthema der
  Bundesbank (Haushaltsfinanzen, Spar- und Investitionsunion).
- **Risiken:** Infoexperimente zur Aktienmarktteilnahme gibt es (DIW, Huck/Schmidt/Weizsäcker),
  neu wären Produkteinführung und Förderung. Nur angegebene Absichten. Bundesbank könnte selbst
  ein Modul machen. 2028 weniger aktuell.
- **Journals:** JBF, JEBO, Journal of Pension Economics & Finance, JBEF.

### B. KI-Risiko für das eigene Einkommen und das Sparen (höchste Neuheit, mehr Risiko)

- **Frage:** Wer erfährt, wie stark der eigene Beruf durch KI gefährdet ist: spart er mehr aus
  Vorsicht oder weniger? Die Boston Fed findet nur Korrelationen, mit überraschendem Vorzeichen
  (KI-Sorge geht mit weniger erwartetem Sparen einher).
- **Design:** (1) Information zum eigenen Beruf (z. B. Substituierbarkeitspotenzial des IAB),
  (2) allgemeine KI-Information, (3) Kontrolle.
- **Outcomes:** Jobverlust-Wahrscheinlichkeit als erste Stufe, Verteilung der
  Einkommenserwartung (Kernfrage), Sparabsicht, Konsum, Weiterbildungsabsicht.
- **Risiken:** braucht einen Berufscode (bei der Bundesbank klären, sonst kostet eine eigene
  Abfrage Fragen). Abgrenzung zum KI-Experiment in W59 und zu Golin & Rauh.
- **Journals:** Labour Economics, JEBO, EER.

### C. Schuldenfinanzierte Verteidigung oder Infrastruktur

- **Frage:** Ändert der Zweck derselben Schuldenaufnahme die Erwartungen an Inflation, Steuern
  und Wachstum, und damit das Sparen (Ricardianischer Kanal)?
- **Design:** Schulden für Verteidigung vs. dieselben Schulden für Infrastruktur vs. Kontrolle.
- **Einordnung:** sehr aktuell und günstig. Konkurrenz: Coibion/Gorodnichenko/Weber
  (Fiskal-RCT, USA) und Schuldenexperimente der Bundesbank (W23/W24/W55). Neu nur der Vergleich
  "Verteidigung oder Infrastruktur".

### D. Ölschock durch Hormuz und EZB-Kommunikation (weniger neu)

- **Frage:** Bleiben langfristige Erwartungen eher verankert, wenn die EZB sagt, dass sie über
  den Ölpreisschock "hinwegsieht"?
- **Einordnung:** starke Konkurrenz: Gorodnichenko/Georgarakos/Kenny/Coibion (2025) variieren
  die Konfliktdauer im Consumer Expectations Survey der EZB, Hoffmann et al. (JME 2023) testen
  Kommunikation gegen das Überspringen auf die Erwartungen, W76 hatte schon ein Iran-Modul.

**Nicht empfohlen:** Digitaler Euro, Einlagensicherung (viele Bundesbank-eigene Module:
W40, W50, W52, W67, W68).

| | Neuheit | Umsetzbarkeit | Aktualität | Hauptrisiko |
|---|---|---|---|---|
| A Altersvorsorgedepot | mittel | hoch | sehr hoch (2027) | Timing des Calls, nur Absichten |
| B KI-Risiko | hoch | mittel | sehr hoch | Berufscode, Abgrenzung zu W59 |
| C Verteidigung/Infrastruktur | mittel | hoch | hoch | Nähe zu bestehenden Fiskal-RCTs |
| D Ölschock/EZB | niedrig | hoch | hoch | Gorodnichenko et al., Hoffmann et al. |

## Was für alle Ideen gilt

1. Realistisch ist ein B-Journal. Für mehr braucht es eine Nachmessung nahe an echtem
   Verhalten (z. B. eröffnete Depots in t+1/t+2).
2. Vorab registrieren (AEA-Registry): Vorwissen, Information und Nachher-Messung im selben
   Design, aktive Kontrollgruppe, Effekte auf Erwartungen und Absichten getrennt berichten.
3. Eine Ko-Autorin oder ein Ko-Autor aus der Bundesbank erhöht die Annahmechance und
   verkürzt den Datenzugang.
4. Auch die Daten des eigenen Moduls kommen als SUF: Regeln in `CLAUDE.md`.

## Quellen

- Bundesbank, BOP-HH: https://www.bundesbank.de/en/bundesbank/research/rdsc/research-data/bop-hh-757542
- Bundesbank-Präsentation Juni 2024: https://www.bundesbank.de/resource/blob/937308/c015b3981d5bc98df618df7d3fe48388/mL/2024-07-21-eltville-bundesbank-data.pdf
- Altersvorsorgedepot beschlossen: https://extraetf.com/de/news/etf-news/altersvorsorgedepot-beschlossen-startschuss-fuer-die-etf-rente
- Bundesrat billigt Reform: https://www.berliner-zeitung.de/article/bundesrat-billigt-riester-reform-was-sich-mit-den-neuen-vorsorgedepots-aendert-10035194
- Finanztip zum AV-Depot: https://www.finanztip.de/daily/av-depot-kommt-starke-verbesserungen-aber-groesstes-problem-bleibt
- DRV, Frühstart-Rente: https://www.deutsche-rentenversicherung.de/SharedDocs/FAQ/fruehstartrente/fruehstartrente_liste.html
- DATEV, Bundestag beschließt Frühstart-Rente: https://www.datev.de/web/de/berufsgruppenuebergreifend/nachrichten/ndsr/recht/Bundestag-beschliesst-die-Fruehstartrente
- Gorodnichenko et al. 2025: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5426711
- EZB-Blog 2026 (Ukraine und Iran): https://www.ecb.europa.eu/press/blog/date/2026/html/ecb.blog20260529~fdd1d1e8a3.en.html
- Boston Fed, KI-Sorgen und Sparen: https://www.bostonfed.org/publications/current-policy-perspectives/2026/how-concerns-about-ai-and-affordability-affect-saving-expectations.aspx
- Bazley et al., Skeptical but Swayed: https://www.aobf.org/wp-content/uploads/2026/08/William-Bazley-Yosef-Bonaparte-Ryan-Clark-Carina-Cuculiza-Skeptical-but-Swayed-AI-Experts-and-Household-Economic-Expectations.pdf
- DIW, Belief formation and stock market participation: https://www.diw.de/en/diw_01.c.872008.en/events/subjective_belief_formation_and_stock_market_participation_in_germany..html
- Huck/Schmidt/Weizsäcker: https://doi.org/10.2139/ssrn.2432045
- ETS2 auf 2028 verschoben: https://www.cleanenergywire.org/news/germany-has-yet-decide-national-co2-price-2027-following-eu-scheme-delay
- Bundesbank DP 14/2026: https://www.bundesbank.de/resource/blob/961172/936c8d74d970d4f997f990f1fbc6763e/472B63F073F071307366337C94F8C870/2026-05-06-dkp-14-data.pdf
