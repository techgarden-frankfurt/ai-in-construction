# Anleitung: Erwartungen von Hand im Open IFC Viewer festlegen

Für die Demo genügt eine **Stichprobe**: je Anforderung 3 bis 5 Bauteile. Vorkenntnisse sind nicht nötig.
Es geht nicht darum, das ganze Modell zu prüfen, sondern um ein paar Fälle, bei denen ein Mensch
sicher sagt: „So ist es richtig.“

## Vorbereitung (5 Minuten)

1. Open IFC Viewer starten und `models/tuwien_custom.ifc` öffnen.
2. Links den **Modellbaum** suchen (Gebäude → Geschosse → Bauteile). Rechts oder unten das Feld mit den
   **Eigenschaften** des angeklickten Bauteils.
3. Einmal ein beliebiges Bauteil anklicken und schauen, wo diese Angaben stehen:
   - **GlobalId** (manchmal „GUID“): eine Zeichenkette wie `2O2Fr$t4X7Zf8NOew3FLOH`. Das ist die
     eindeutige Kennung. Sie kommt in die CSV-Dateien.
   - **Name**
   - Die **Eigenschaftsgruppen** (Property Sets, beginnen mit `Pset_`) und **Mengen** (beginnen mit `Qto_`).

Tipp: Die GlobalId lässt sich meist markieren und kopieren. Wenn nicht, abschreiben, Groß- und
Kleinschreibung beachten.

## R1 Datenqualität (Wände)

1. Im Modellbaum 4 bis 5 **Wände** (IfcWall) auswählen, möglichst aus verschiedenen Geschossen.
2. Je Wand in den Eigenschaften `Pset_WallCommon` suchen und schauen:
   - Steht bei **LoadBearing** (tragend) ein Wert (TRUE/FALSE)?
   - Steht bei **IsExternal** (außen) ein Wert (TRUE/FALSE)?
3. In `expected/r1_data_quality.csv` eine Zeile je Wand eintragen:
   - `expected` = `ok`, wenn **beide** Werte da sind, sonst `missing`.

```
guid,expected,name,storey,note
2O2Fr$t4X7Zf8NOew3FLOH,ok,Basiswand 24 cm,EG,
1kTvXnbbzCWw8lcMd1dR4o,missing,Innenwand 12,OG1,IsExternal fehlt
```

## R2 Doppelte Bauteile

Doppelte Bauteile von Hand zu finden ist schwer. Deshalb prüft der Fachmann hier die **Meldungen**:

1. Erst Weg 1 und Weg 3 laufen lassen.
2. Jedes gemeldete Paar im Viewer anschauen: Beide GlobalIds nacheinander auswählen. Liegen sie
   wirklich an derselben Stelle, und ist es dasselbe Bauteil?
3. In `expected/r2_duplicates.csv` eintragen: `duplicate`, wenn ja, `not_duplicate`, wenn nein.

```
guid_1,guid_2,expected,note
0a1b...,0a1c...,duplicate,zwei identische Türen übereinander
```

Meldet keiner der beiden Wege etwas, ist das auch ein Ergebnis: Dann bleibt die Datei leer.

## R3 Raumflächen

1. Im Modellbaum 3 bis 5 **Räume** (IfcSpace) auswählen.
2. Je Raum in den Mengen `Qto_SpaceBaseQuantities` den Wert **NetFloorArea** ablesen
   (falls er fehlt: **GrossFloorArea**, und das in `note` vermerken).
3. In `expected/r3_areas.csv` eintragen. Die Toleranz leer lassen, dann gilt 0,1 m².

```
guid,expected_area_m2,tolerance_m2,name,storey,note
3cUkl32yn9qRSPvBJVyWYp,18.42,,Büro 1.04,OG1,
```

Fehlt bei einem Raum jede Fläche, ist das selbst ein Befund für R1-artige Datenqualität. Dann in
`note` schreiben: „keine Menge im Modell“.

## Am Abend mit dem Fachmann

Die Stichprobe kann auch live entstehen: Der Fachmann sagt, welche Bauteile er prüfen will, Narges
klickt sie im Viewer an, und beide tragen gemeinsam die Erwartung ein. Danach:

```
python testset/compare.py
```
