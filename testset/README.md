# Testset: Weg 1 gegen Weg 3

Ein kleines Testset, um zwei Wege fair zu vergleichen:

- **Weg 1:** KI allein, ein Satz, ohne Vorgaben.
- **Weg 3:** Die Anforderung steht in einem Satz, die KI schreibt ein Skript, der Mensch prüft nach.

Die **Erwartung** legt ein Mensch fest (am besten ein Fachmann), nicht die KI und nicht das Skript.
Beide Wege werden danach gegen dieselbe Erwartung gezählt.

Modell: `tuwien_custom` (TU Wien Custom Test Model, IFC4, CC BY 4.0, siehe `SOURCES.md`).

## Die drei Anforderungen

Siehe [`requirements.md`](requirements.md).

| ID | Frage | Erwartung in |
|---|---|---|
| R1 | Datenqualität: Hat jede Wand die Angaben „tragend“ und „außen“? | `expected/r1_data_quality.csv` |
| R2 | Geometrie: Gibt es doppelte Bauteile? | `expected/r2_duplicates.csv` |
| R3 | Mengen: Welche Fläche hat jeder Raum? | `expected/r3_areas.csv` |

## Ablauf

1. **Erwartung festlegen** (von Hand im Viewer, Stichprobe genügt): siehe [`ANLEITUNG_Viewer.md`](ANLEITUNG_Viewer.md).
2. **Weg 1 ausführen**, danach das Ergebnis mit dem Format-Satz unten als CSV speichern lassen,
   nach `results/weg1/`.
3. **Weg 3 ausführen**, das Skript schreibt seine CSV nach `results/weg3/`.
4. **Vergleichen:**

   ```
   python testset/compare.py
   ```

   Ausgabe je Anforderung und Weg: richtig, falsch gemeldet, übersehen.

## Format-Satz für beide Wege

Nach dem eigentlichen Prompt, damit die Ergebnisse vergleichbar sind. Er ändert nur das Format,
nicht die Methode:

```
Speichere dein Ergebnis als CSV in testset/results/<weg1 oder weg3>/<Datei> mit genau diesen Spalten: <Spalten aus der Tabelle unten>.
```

| Datei | Spalten |
|---|---|
| `r1_data_quality.csv` | `guid,status` (status: `ok` oder `missing`) |
| `r2_duplicates.csv` | `guid_1,guid_2` (ein Paar je Zeile) |
| `r3_areas.csv` | `guid,area_m2` |

## Wie gezählt wird

- **R1 und R3** werden nur für die Bauteile gezählt, die in der Erwartung stehen (Stichprobe).
- **R2:** Jedes gemeldete Paar zählt als richtig, wenn der Fachmann es bestätigt hat
  (`expected=duplicate`), als falsch, wenn er es verneint hat (`not_duplicate`), und als
  „ungeprüft“, wenn es nicht in der Erwartung steht. Bestätigte Paare, die ein Weg nicht meldet,
  zählen als übersehen.
- **R3:** richtig, wenn die Fläche innerhalb der Toleranz liegt (Standard 0,1 m²).

Ergebnisse in `results/` sind lokal und werden nicht eingecheckt.
