# Besprechung Christian und Tristan: Vermögenswahrnehmung (Stand 23.12.2026)

Tristans Idee. **Hypothese:** Haushalte unterschätzen ihr Vermögen umso stärker, je mehr
davon in Immobilien steckt (vergessen, illiquide, schwer zu bewerten). Tristan hat erste
Hinweise aus eigenen Analysen.

**Lücke:** Bei der Suche am 23.12. kein Experiment gefunden, das bei gleichem Nettovermögen
die Zusammensetzung (Immobilie gegen Konto) variiert. Vor dem Antrag gründlicher prüfen,
auch Working Papers.

**Literatur (23.12.):** `literature/vermoegenswahrnehmung_immobilien.md`. Lücke bestätigt.
Die nächsten Arbeiten variieren Vermögen gegen Schulden, nicht die Vermögensart. Wichtigster
Fund: Die PHF hat 2017 die Selbsteinordnung in Dezile abgefragt, die Bundesbank fordert
weitere Analysen. Den Immobilienanteil dort beobachtend auszuwerten, wäre die motivierende
Tatsache für den Antrag und steckt das Feld ab.

**Randbedingung:** Wir bekommen vermutlich nur eine BOP-HH-Welle, also kein eigenes
Nachmessungsmodul in t+1.

**Antworten von Christian (23.12.):**
- **Autoren:** Christian, Tristan, F. Gärtner (Experimente), eventuell Moritz (Postdoc, hat
  schon einen BOP-HH-Antrag durchgebracht und daraus veröffentlicht, arbeitet auch bei der
  Bundesbank). Betrifft Punkt 3.
- **Ablauf:** Vorschlag bis Februar 2027. Bei Annahme Ausarbeitung mit der Bundesbank, dann
  ein Vertrag. Betrifft Punkt 6.
- **Pilot:** in Tristans Übung, schnell zu entwerfen. Studierende haben kaum Immobilien und
  wenig Vermögen, der Pilot testet also die Vignette (Verständnis, Länge, Richtung und Größe
  des Effekts), nicht den Teil mit eigenem Vermögen. Betrifft Punkt 28.
- **Vorbefund:** explorativ, nur ein Eigentümer-Dummy, Zusatzanalyse in einem anderen Paper.
  Das RCT wird ein eigenes Paper. Punkte 1 und 2 sind damit weitgehend beantwortet. Eine
  Effektgröße für die Fallzahl liefert erst der Pilot (Punkt 27).

---

## 1. Maßstab für „Unterschätzung“ (zuerst klären)

Unterschätzung heißt immer: geschätzter Wert minus ein Vergleichswert. Welcher
Vergleichswert, entscheidet, was das Ergebnis bedeutet.

| Maßstab | Unterschätzung = | Stärke | Schwäche |
|---|---|---|---|
| **a) Summe der eigenen Einzelposten** | Gesamtschätzung minus Summe aus Konto, Immobilie, Wertpapieren usw. derselben Person | trifft „vergessen“ direkt, eigenes Vermögen | Summen aus Einzelposten fallen in Umfragen generell höher aus, BOP-HH fragt in Klassen (grob) |
| **b) Rang (Dezil)** | geschätztes Zehntel minus tatsächliches Zehntel in der Vermögensverteilung | anschaulich („die oberen 10 % halten sich für Mitte“), politisch relevant | mischt zwei Fehler: falsches eigenes Vermögen und falsches Bild der Verteilung; Randeffekt (siehe unten) |
| **c) Vorgegebener Wert (Vignette)** | genannter Wert oder Rang minus der Wert, den wir festlegen | Wahrheit bekannt, Zusammensetzung zufällig | fiktiv, misst Bewertung, nicht Vergessen |
| **d) Marktwert der Immobilie** | nicht in der BOP-HH verfügbar | | Eigentümer im Euroraum überschätzen den Wert im Mittel um etwa 9 %, in Deutschland um 3,2 % (Le Roux & Roma 2019, EZB WP 2328). Boston Fed WP 25-13: Fehleinschätzung in beide Richtungen |

**Zu d):** Die Hypothese lautet also nicht „Eigentümer bewerten ihr Haus zu niedrig“. Sie
lautet: Sie lassen es beim Gesamtvermögen weg oder schlagen es ab. Der Maßstab muss deshalb
aus ihrer **eigenen** Wertangabe zur Immobilie gebaut werden, nicht aus einem Marktwert.

**Randeffekt bei Dezilen:** Wer tatsächlich im obersten Zehntel ist, kann sich nur zu
niedrig einordnen, wer im untersten ist, nur zu hoch. „Die Reichen unterschätzen sich“ ist
deshalb zum Teil mechanisch. Wer nach Immobilienanteil vergleicht, muss das tatsächliche
Zehntel kontrollieren, sonst verwechselt man den Immobilieneffekt mit der Lage in der
Verteilung.

**Mischfehler beheben:** Bekommen die Befragten die Schwellen der Zehntel gezeigt (zum
Beispiel „die oberen 10 % besitzen mehr als … €“, Werte aus PHF 2023), dann kommt ein
falscher Rang nur noch aus dem falschen eigenen Vermögen.

**Vorschlag für das RCT:** Das RCT braucht keine absolute Wahrheit. Der Unterschied zwischen
Immobilien- und Finanz-Erinnerung (Abschnitt 3) misst direkt, wie viel ohne Erinnerung
gefehlt hat. Haupt-Outcome deshalb: geschätztes Nettovermögen in Euro. Zweites Outcome:
Rang mit gezeigten Schwellen. Maßstab a) und b) beschreiben dann die Ausgangslage, c) kommt
aus der Vignette.

**Fragen an Tristan zu seinem Vorbefund:**
- Welcher Datensatz, welche Variable ist „wahrgenommen“, welche „tatsächlich“?
- Dezile wovon: Vermögen, Immobilienanteil oder eine Selbsteinordnung? (Die öffentlichen
  BOP-HH-Fragebögen 1 bis 76 enthalten keine Frage zur Selbsteinordnung in Zehntel,
  geprüft am 23.12.)
- Wie wurden Klassenantworten in Euro umgerechnet (Klassenmitte)?
- Kontrolliert er für das tatsächliche Zehntel (Randeffekt)?
- Stammen geschätztes und tatsächliches Vermögen aus derselben Welle?
- Wie groß ist der Effekt? Das brauchen wir für die Fallzahl.

---

## 2. Eigenes oder fiktives Vermögen?

| | Fiktiv (Vignette) | Eigenes Vermögen |
|---|---|---|
| wahres Vermögen bekannt | ja | nein, nur Selbstangaben |
| Zusammensetzung zufällig | ja | nein, nur eine Erinnerung ist zufällig |
| misst | ob Immobilien als Vermögen gezählt und bewertet werden | ob die eigene Immobilie nicht präsent ist |

„Vergessen“ (Aufmerksamkeit) lässt sich nur am eigenen Vermögen testen, in der Vignette
steht die Immobilie im Text. „Illiquide“ (Bewertung) testet die Vignette sauberer.

**Vorschlag:** BOP-HH-Platz für das eigene Vermögen nutzen (nur dort echte Haushalte mit
echten Immobilien und früheren Vermögensangaben). Vignette zuerst als Pilot in Tristans
Übung (vor dem Antrag, liefert eine Effektgröße), später bei Bedarf extern (Prolific oder
kommerzielles Panel) mit mehr Eigentümern.

## 3. Ablauf in einer Welle

**Eigenes Vermögen**, drei gleich lange Arme, zufällig:
1. Kontrolle: zwei neutrale Fragen ohne Geldbezug.
2. Immobilien-Erinnerung: „Was würde Ihre Immobilie heute beim Verkauf erzielen?“
3. Finanz-Erinnerung: dieselbe Frage für Konten und Wertpapiere.

Danach einige andere Fragen als Abstand, dann:
- Haupt-Outcome: geschätztes Nettovermögen des Haushalts (offene Euro-Zahl, falls erlaubt).
- Rang mit gezeigten Schwellen.
- Eine Folgefrage (siehe Abschnitt 6, Punkt 10).
- Zum Schluss Eigentümerstatus, falls nicht aus Kernfragen oder früheren Wellen.

Kernvergleich: Immobilien- gegen Finanz-Erinnerung unter Eigentümern. Bei Nicht-Eigentümern
ist die Immobilien-Erinnerung ein Placebo. Keine Berechnung im Fragebogen nötig.

**Vignette:** Gesamtvermögen und Anteil des zweiten Postens zufällig, krumme Beträge, keine
Schulden. Frei verfügbares Einkommen in allen Versionen gleich („Nach Abzug der Wohnkosten
bleiben monatlich … € übrig“). Nicht nach der Summe fragen (das wäre Rechnen), sondern nach
Zehntel und „Wie wohlhabend ist der Haushalt?“.

## 4. Vermögenstypen in der Vignette

| Typ | liquide | selbst genutzt | Wert sicher |
|---|---|---|---|
| Konto (Referenz) | ja | nein | ja |
| Aktien/ETF | ja | nein | nein |
| Gesperrte Altersvorsorge (erst ab 67) | nein | nein | ja |
| Vermietete Immobilie | nein | nein | nein |
| Selbstgenutzte Immobilie | nein | ja | nein |

- Konto gegen gesperrte Altersvorsorge: reine Illiquidität.
- Konto gegen Aktien: schwankender Wert bei voller Liquidität.
- Gesperrte Altersvorsorge gegen vermietete Immobilie: unsicherer Wert bei gleicher
  Illiquidität.
- Vermietet gegen selbstgenutzt: Eigennutzung („irgendwo muss man wohnen“), der neue Teil.

In der BOP-HH höchstens drei Typen (selbstgenutzt, vermietet, gesperrte Altersvorsorge),
extern alle fünf, gern zwei bis drei Vignetten pro Person.

## 5. Nur eine Welle

- **Verknüpfung:** Frühere Vermögensangaben derselben Personen als Ausgangswert. Wer in der
  nächsten Welle noch dabei ist, beantwortet dort die Kernfragen: passive Nachmessung ohne
  eigenen Slot. Welche Kernfragen jede Welle kommen, prüfen.
- **Platzierung:** Kommt die Kern-Vermögensfrage CQ007A in derselben Welle vor unserem Modul,
  wirkt sie als Erinnerung (in W76 nur für Neuzugänge).
- **Grenze:** Im Modul nur sofortige Einschätzungen und Absichten. Für ein A-Journal wäre eine
  echte Entscheidung im Fragebogen gut (zum Beispiel Abruf eines Infoangebots per Link).

## 6. Offene Punkte zwischen uns

### Idee, Rollen, Zeitplan

1. **Tristans Vorbefund** (Fragen in Abschnitt 1).
2. **Verhältnis zu Tristans bisheriger Arbeit:** Ist der Vorbefund schon Teil eines eigenen
   Papers, allein oder mit anderen? Wird das RCT ein eigenes Paper oder ein Teil davon? Davon
   hängt ab, wer Autor wird und was in welches Paper gehört (keine doppelte Verwertung).
3. **Rollen und Autorschaft:** Autorenteam Christian, Tristan, F. Gärtner, eventuell Moritz.
   Wer führt was (Antrag, Fragebogen, Power, Auswertung, Text)? Wer ist Ansprechpartner der
   Bundesbank?
4. **Betreuer:** Sind beide Lehrstühle mit einem lehrstuhlübergreifenden Projekt
   einverstanden?
5. **Verhältnis zu A und E** in `ideas_rct_2026-12.md`: Ersatz oder zweiter Antrag?
6. **Zeitplan rückwärts** von Call-Frist, Feldwelle und Datenlieferung bis zur Arbeitsfassung,
   abgestimmt auf unsere beiden Promotionsfristen.
7. **Plan B, falls der Antrag abgelehnt wird:** nächster Call oder eigenes Online-Panel
   (Kosten, Finanzierung)?

### Fragestellung und Theorie

8. **Kernaussage:** Vergessen oder Abschlag?
9. **Fehler oder vernünftiger Abschlag?** Man muss irgendwo wohnen, ein Teil des Abschlags auf
   die selbstgenutzte Immobilie ist also vernünftig. Ab wann nennen wir es einen Fehler? Wir
   brauchen vorab eine kurze Theorie, die für jeden Mechanismus sagt, welches Muster er in den
   Daten erzeugt.
10. **Warum es wichtig ist:** einen Folgekanal wählen (Sparen und Altersvorsorge, Konsum,
    Risikoanlage oder politische Einstellung wie eigene Position und Vermögensteuer).
11. **Rahmung und Zieljournale:** Household Finance (Folgen für Entscheidungen) oder Messfehler
    in Vermögensumfragen? Letzteres betrifft die Bundesbank direkt, weil PHF und BOP-HH selbst
    Vermögen abfragen, und ist ein Argument im Antrag. Zieljournals früh festlegen, sie
    bestimmen die Outcomes.
12. **Literatur** gründlicher prüfen (Working Papers, Scoop-Risiko).

### Begriffe

13. **Haushalt oder Person:** Gefragt wird das Haushaltsvermögen, der Befragte kennt aber
    nicht unbedingt das Vermögen des Partners. Nach Finanzentscheider im Haushalt auswerten
    (CS011 `mainshopper_d`)?
14. **Brutto oder netto:** Fragt die Immobilien-Erinnerung nach dem Wert oder nach Wert minus
    Restschuld? In der Vignette Schulden weglassen oder als eigener Faktor?
15. **Was zählt als Immobilie:** auch Ferienwohnung, Grundstück, geerbter Anteil an einer
    Erbengemeinschaft? Geerbte Anteile werden vermutlich am ehesten vergessen.
16. **Definition von Vermögen:** Zählen Rentenansprüche mit? Die Infobox der W7-Frage prüfen
    und die Definition in allen Armen gleich halten.

### Design und Auswertung

17. **Ein Haupt-Outcome** mit erwarteter Richtung für die Prä-Registrierung.
18. **Einzelposten am Ende für alle abfragen:** Sonst kennen wir den Immobilienwert nur in der
    Immobilien-Erinnerung. Für alle Arme gleich nach den Outcomes gefragt, liefert er
    Maßstab a) und den Immobilienanteil für alle.
19. **Gleiche Länge trotz Filter:** Nicht-Eigentümer überspringen in der Immobilien-Erinnerung
    eine Frage. Wie gleichen wir das aus?
20. **Antwortformat:** offene Euro-Zahl (Ausreißer, mehr fehlende Antworten) oder Klassen
    (grob, Klassengrenzen wirken als Anker)? Regel für Ausreißer vorab festlegen.
21. **Fehlende Antworten:** Vermögen ist sensibel. Verändert das Treatment die
    Antwortbereitschaft, sind die Gruppen nicht mehr vergleichbar. Vorab festlegen, wie wir das
    prüfen (zum Beispiel Lee-Schranken).
22. **Experimentator-Effekt:** Wie schätzen wir ab, ob Befragte antworten, was sie für erwünscht
    halten? (de Quidt, Haushofer & Roth 2018, AER, vor Zitat prüfen.)
23. **Reihenfolge der Outcomes:** Euro-Betrag vor Rang, umgekehrt oder zufällig?
24. **Heterogenität vorab festlegen,** nicht nachträglich suchen: Alter, Hypothek ja oder nein,
    Wohndauer, Finanzwissen, Erbe.
25. **Mehrfachtests:** Outcome-Familien und Korrektur vorab festlegen.
26. **Gewichte und Kontrollvariablen:** BOP-HH-Gewichte nutzen oder nicht? Welche Kernfragen
    als Kontrollen (Einkommen, Alter, Bildung, Region)?
27. **Fallzahl:** Welcher Vergleich muss die Power tragen (Immobilien- gegen Finanz-Erinnerung
    unter Eigentümern)? Welche Effektgröße ist plausibel (aus Tristans Vorbefund oder dem
    Pilot)?

### Pilot, Daten, Registrierung

28. **Pilot in der Übung:** Termin (vor Februar), Zahl der Teilnehmenden, verfügbare Minuten,
    online oder auf Papier, Einwilligung und Anonymität, vorab registrieren und im Antrag
    berichten?
29. **Moduldaten:** Brauchen wir beide einen eigenen Datenvertrag? Wer rechnet? (An Claude
    gehen weiter nur Aggregate.)
30. **Replikation:** Journals verlangen Replikationspakete, die Mikrodaten dürfen wir nicht
    weitergeben. Was schreiben wir in die Data Availability Statement?
31. **Prä-Registrierung:** wo (AEA RCT Registry), bis wann, wer pflegt sie?

## 7. Fragen an die Bundesbank

In `next_steps.md`, Punkt 1.

---

**Quellen (bereits gelesen):**
- Dafoe, Zhang & Caughey (2018), Information Equivalence in Survey Experiments, Political
  Analysis 26(4), 399–416.
- Shafir-Gruppe (2012), Assets and Debt, Psychological Science:
  https://shafir.scholar.princeton.edu/sites/g/files/toruqf4226/files/assets_debt.pdf
- Chopra, Roth & Wohlfart (2025), AER 115(7): Konsum von Eigentümern reagiert kaum auf
  Hauspreiserwartungen.
- Bundesbank, Vermögensbefragung 2023 (Monatsbericht April 2025):
  https://publikationen.bundesbank.de/content/954660
