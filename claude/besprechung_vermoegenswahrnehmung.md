# Besprechung Christian und Tristan: Vermögenswahrnehmung (Stand 23.12.2026)

Tristans Idee. **Hypothese:** Haushalte unterschätzen ihr Vermögen umso stärker, je mehr
davon in Immobilien steckt (vergessen, illiquide, schwer zu bewerten). Tristan hat erste
Hinweise aus eigenen Analysen.

**Lücke:** Bei der Suche am 23.12. kein Experiment gefunden, das bei gleichem Nettovermögen
die Zusammensetzung (Immobilie gegen Konto) variiert. Vor dem Antrag gründlicher prüfen,
auch Working Papers.

**Randbedingung:** Wir bekommen vermutlich nur eine BOP-HH-Welle, also kein eigenes
Nachmessungsmodul in t+1.

---

## 1. Maßstab für „Unterschätzung“ (zuerst klären)

Unterschätzung heißt immer: geschätzter Wert minus ein Vergleichswert. Welcher
Vergleichswert, entscheidet, was das Ergebnis bedeutet.

| Maßstab | Unterschätzung = | Stärke | Schwäche |
|---|---|---|---|
| **a) Summe der eigenen Einzelposten** | Gesamtschätzung minus Summe aus Konto, Immobilie, Wertpapieren usw. derselben Person | trifft „vergessen“ direkt, eigenes Vermögen | Summen aus Einzelposten fallen in Umfragen generell höher aus, BOP-HH fragt in Klassen (grob) |
| **b) Rang (Dezil)** | geschätztes Zehntel minus tatsächliches Zehntel in der Vermögensverteilung | anschaulich („die oberen 10 % halten sich für Mitte“), politisch relevant | mischt zwei Fehler: falsches eigenes Vermögen und falsches Bild der Verteilung; Randeffekt (siehe unten) |
| **c) Vorgegebener Wert (Vignette)** | genannter Wert oder Rang minus der Wert, den wir festlegen | Wahrheit bekannt, Zusammensetzung zufällig | fiktiv, misst Bewertung, nicht Vergessen |
| **d) Marktwert der Immobilie** | nicht in der BOP-HH verfügbar | | Eigentümer überschätzen den Wert ihrer Immobilie eher, wenn man direkt fragt (Boston Fed WP 25-13, vor Zitat prüfen) |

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
echten Immobilien und früheren Vermögensangaben). Vignette extern (Prolific oder
kommerzielles Panel), möglichst vor dem Antrag als Pilot, der eine Effektgröße liefert.

## 3. Ablauf in einer Welle

**Eigenes Vermögen**, drei gleich lange Arme, zufällig:
1. Kontrolle: zwei neutrale Fragen ohne Geldbezug.
2. Immobilien-Erinnerung: „Was würde Ihre Immobilie heute beim Verkauf erzielen?“
3. Finanz-Erinnerung: dieselbe Frage für Konten und Wertpapiere.

Danach einige andere Fragen als Abstand, dann:
- Haupt-Outcome: geschätztes Nettovermögen des Haushalts (offene Euro-Zahl, falls erlaubt).
- Rang mit gezeigten Schwellen.
- Eine Folgefrage (siehe Abschnitt 6, Punkt 3).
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

1. Tristans Vorbefund (Fragen in Abschnitt 1).
2. Kernaussage: Vergessen oder Abschlag?
3. Warum es wichtig ist: einen Folgekanal wählen (Sparen und Altersvorsorge, Konsum,
   Risikoanlage oder politische Einstellung wie eigene Position und Vermögensteuer).
4. Ein Haupt-Outcome mit erwarteter Richtung für die Prä-Registrierung.
5. Schulden: weglassen oder eigener Faktor?
6. Verhältnis zu A und E in `ideas_rct_2026-12.md`: Ersatz oder zweiter Antrag?
7. Externer Pilot: Budget vom Lehrstuhl?
8. Rollen und Autorschaft: wer führt was, Autorenteam bleibt Christian und Tristan.
9. Literatur gründlicher prüfen (Working Papers).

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
