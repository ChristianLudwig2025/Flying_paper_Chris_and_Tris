# Pilot in Tristans Übung: Fragebogen (Entwurf 23.12.2026)

**Ziel:** Vor dem BOP-HH-Antrag (Februar 2027) prüfen, ob die Vignetten verstanden werden, wie
lange sie dauern und ob ein Euro in einer selbstgenutzten Wohnung das wahrgenommene Vermögen
weniger erhöht als ein Euro auf dem Konto. Studierende haben kaum eigenes Vermögen, getestet
wird deshalb nur der Vignetten-Teil. Analyseplan: `claude/analysis_plan.md`, Teil 1.

**Dauer:** etwa 10 Minuten. **Format:** online per QR-Code (Handy reicht), Ausweichlösung auf
Papier mit vorab erzeugten Versionen (unten).

---

## Zufallszuteilung

**Pro Person (50:50):** Definition von Vermögen gezeigt (Gruppe D) oder nicht (Gruppe K).

**Pro Vignette:** Jede Person sieht 10 Haushalte (A bis J) in zufälliger Reihenfolge:

| Anzahl | Typ | Bankguthaben | zweiter Posten |
|---|---|---|---|
| 2 | nur Konto | 130.000 bis 600.000 € | keiner |
| 4 | selbstgenutzte Wohnung | 10.000 bis 200.000 € | 120.000 bis 400.000 € |
| 2 | vermietete Wohnung | 10.000 bis 200.000 € | 120.000 bis 400.000 € |
| 2 | gesperrte Altersvorsorge | 10.000 bis 200.000 € | 120.000 bis 400.000 € |

- Beträge gleichverteilt in der Spanne, auf volle 1.000 € gerundet. Bankguthaben und zweiter
  Posten werden unabhängig gezogen, so variieren Gesamtvermögen und Anteil zufällig.
- Die Spannen der Konto-Vignetten entsprechen den Gesamtvermögen der gemischten Vignetten
  (130.000 bis 600.000 €), damit beide Gruppen in derselben Gegend der Verteilung liegen.
- **TODO vor der Registrierung:** Spannen an den Dezilsgrenzen der PHF-Welle 2023 ausrichten
  (Monatsbericht April 2025), damit die Haushalte etwa vom 5. bis 9. Zehntel reichen und die
  Antworten nicht oben anstoßen.
- Gespeichert wird pro Vignette: Typ, Bankguthaben, zweiter Posten, Position in der
  Reihenfolge, dazu pro Person die Gruppe (D oder K).

---

## Seite 1: Einwilligung

Text in `einwilligung.md`. Ohne Häkchen endet die Befragung.

## Seite 2: Einleitung

> In dieser kurzen Befragung sehen Sie zehn Beschreibungen von Haushalten in Deutschland.
> Bitte schätzen Sie jeweils ein, wo der Haushalt mit seinem Vermögen steht. Uns interessiert
> Ihre spontane Einschätzung. Sie müssen nichts nachschlagen.

**Nur Gruppe D**, als Kasten auf dieser Seite und als kurze Zeile über jeder Vignette:

> Zum Vermögen eines Haushalts zählt alles, was er besitzt, zum heutigen Wert, abzüglich
> seiner Schulden. Dazu gehören zum Beispiel Bankguthaben, Wertpapiere, Immobilien und
> Guthaben in der privaten Altersvorsorge.

(TODO: Wortlaut an die Infobox der BOP-HH-Frage 712 aus Welle 7 angleichen, damit Pilot und
Modul dieselbe Definition verwenden.)

## Seiten 3 bis 12: die zehn Haushalte

**Vorlage** (fester Hintergrund in allen Vignetten, damit nur das Vermögen variiert):

> **Haushalt {Buchstabe}**
> Ein Ehepaar, beide 52 Jahre alt. Die Kinder sind ausgezogen. Nach Abzug aller Wohnkosten
> bleiben dem Paar jeden Monat 2.400 € zum Leben. Der Haushalt hat keine Schulden.
>
> Das Vermögen des Haushalts:
> - Guthaben auf Bankkonten: {Bankguthaben} €
> - {zweiter Posten}: {Betrag} €
>
> {Wohnsatz}

(Die 2.400 € sind ein Vorschlag. Wichtig ist nur, dass der Betrag in allen Versionen gleich
ist: So sind gesparte Miete und Mieteinnahmen schon eingerechnet und erklären keinen
Unterschied.)

| Typ | {zweiter Posten} | {Wohnsatz} |
|---|---|---|
| nur Konto | (Zeile entfällt) | Das Paar wohnt zur Miete. |
| selbstgenutzte Wohnung | Eigentumswohnung, in der das Paar selbst wohnt (heutiger Marktwert) | (entfällt) |
| vermietete Wohnung | Eigentumswohnung, die das Paar vermietet (heutiger Marktwert) | Das Paar selbst wohnt zur Miete. |
| gesperrte Altersvorsorge | Guthaben in einer privaten Altersvorsorge, über das das Paar erst ab 67 Jahren verfügen kann | Das Paar wohnt zur Miete. |

Die Altersvorsorge steht immer als Kapitalwert da, nie als Monatsrente: Kapital gegen
Monatsrente verändert das Urteil (Goldstein, Hershfield & Benartzi 2016). Die Wohnungen stehen
immer mit Marktwert da, damit Unsicherheit über den Wert keinen Abschlag erklärt.

**Fragen zu jedem Haushalt:**

**F1 (Haupt-Outcome).** Was schätzen Sie: Zu welchem Zehntel der Haushalte in Deutschland
gehört dieser Haushalt, wenn man nach dem Vermögen geht?
1 = zu den ärmsten 10 % … 10 = zu den reichsten 10 % (Skala 1 bis 10)

**F2.** Wie wohlhabend ist dieser Haushalt Ihrer Meinung nach?
0 = überhaupt nicht wohlhabend … 10 = sehr wohlhabend

**Beispiele** (Beträge nur zur Illustration):

> **Haushalt C** ... Das Vermögen des Haushalts:
> - Guthaben auf Bankkonten: 347.000 €
>
> Das Paar wohnt zur Miete.

> **Haushalt F** ... Das Vermögen des Haushalts:
> - Guthaben auf Bankkonten: 64.000 €
> - Eigentumswohnung, in der das Paar selbst wohnt (heutiger Marktwert): 283.000 €

> **Haushalt H** ... Das Vermögen des Haushalts:
> - Guthaben auf Bankkonten: 121.000 €
> - Guthaben in einer privaten Altersvorsorge, über das das Paar erst ab 67 Jahren verfügen
>   kann: 226.000 €
>
> Das Paar wohnt zur Miete.

## Seite 13: Verständnis

**F3.** Welche Vermögensart hatte der zuletzt beschriebene Haushalt außer dem Bankguthaben?
keine / eine selbstgenutzte Wohnung / eine vermietete Wohnung / ein Guthaben in der
Altersvorsorge / weiß nicht

## Seite 14: Ihre Sicht

**F4.** Zählen die folgenden Dinge für Sie zum Vermögen eines Haushalts?
Antworten je Zeile: ja, mit dem vollen Wert / ja, aber mit weniger als ihrem Wert / nein /
weiß nicht
- a) eine Wohnung, in der man selbst wohnt
- b) eine Wohnung, die man vermietet
- c) ein Guthaben in der Altersvorsorge, über das man erst ab 67 verfügen kann

**F5.** Was schätzen Sie: Ab welchem Vermögen gehört ein Haushalt in Deutschland zu den
reichsten 10 %? ______ € (freiwillig)

**F6.** Worauf haben Sie bei Ihren Einschätzungen vor allem geachtet? (Freitext, freiwillig)

## Seite 15: Angaben zu Ihnen

Bewusst grob, damit in einer kleinen Gruppe niemand erkennbar ist (kein Geschlecht, kein
genaues Alter).

**F7.** Studiengang: (Liste von Tristan, z. B. BWL / VWL / Wirtschaftspädagogik / anderer)

**F8.** Fachsemester: 1 bis 2 / 3 bis 4 / 5 bis 6 / 7 oder höher

**F9.** Wohnt Ihre Familie (Ihre Eltern) in einer eigenen Wohnung oder einem eigenen Haus?
ja / nein / weiß nicht / keine Angabe

**F10 (optional, kostet etwa 1 Minute).** Drei Standardfragen zum Finanzwissen (Lusardi und
Mitchell). Die deutsche Fassung wörtlich aus einer veröffentlichten Quelle übernehmen, nicht
selbst formulieren.

## Seite 16: Dank und Aufklärung

> Vielen Dank! Uns interessiert, ob die Art des Vermögens (Konto, Wohnung, Altersvorsorge) die
> Einschätzung verändert, auch wenn der Gesamtwert gleich ist. Bitte erzählen Sie anderen
> Übungsgruppen erst nach dem {Datum der letzten Gruppe} davon.

---

## Technik

- **Online:** ein Umfragewerkzeug, das Zufallszahlen ziehen und in den Text einsetzen kann
  (welches an der JLU verfügbar ist, klärt Tristan). Keine IP-Adressen speichern.
  Zeitstempel pro Seite speichern (für die Dauer und die Ausschlussregel im Analyseplan).
- **Papier (Ausweichlösung):** sechs vorab erzeugte Versionen mit festen Beträgen und
  Reihenfolgen, per Skript mit festem Startwert erzeugt und zufällig verteilt. Die Definition
  (Gruppe D oder K) steckt dann in der Version.
- Die Daten gehen aus dem Werkzeug an einen gesicherten Ablageort (offener Punkt in
  `claude/OPEN_ISSUES.md`) und von dort als Kopie nach `analysis/study_1/pilot/1_raw_data/`.

## Von Tristan gebraucht

1. Termin der Übung (vor Februar), mehrere Gruppen oder eine?
2. Erwartete Zahl der Teilnehmenden
3. Verfügbare Minuten
4. Online oder Papier, welches Umfragewerkzeug
5. Studiengänge und Semester der Teilnehmenden (F7, F8)
6. Braucht es an der JLU ein Ethikvotum für eine anonyme Befragung in der Lehre?
