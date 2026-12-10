# Prompts für TechGarden #2

Fertige Prompts zum Kopieren in Claude Code, im Repo-Ordner gestartet.

| Datei | Wofür |
| --- | --- |
| `1_raumnamen.txt` | Live-Demo Weg 3: Räume ohne Name oder Nummer |
| `2_ids_erstellen.txt` | Optional: dieselbe Prüfung als IDS, Schritt 1 |
| `3_ids_pruefen.txt` | Optional: IDS-Prüfung, Schritt 2 |
| `4_handson.txt` | Hands-on für alle. Eigene Anforderung? Ersten Satz ersetzen. |
| `5_datenqualitaet_weg1.txt` / `_weg3.txt` | Frage 1: Datenqualität (Wände tragend / außen) |
| `6_doppelte_bauteile_weg1.txt` / `_weg3.txt` | Frage 2: Geometrische Auffälligkeiten, doppelte Bauteile |
| `7_mengen_weg1.txt` / `_weg3.txt` | Frage 3: Raumflächen je Geschoss aus den IFC-Mengen |

**Weg 1 und Weg 3 getrennt ausführen:** Die `_weg1`-Prompts in einem eigenen Ordner, in dem nur `modell.ifc` liegt (sonst liest die KI das Testset mit und kennt die Lösung):

```
mkdir -p ~/demo-weg1 && cp models/tuwien_custom.ifc ~/demo-weg1/modell.ifc
```

Die `_weg3`-Prompts hier im Repo-Ordner.

## So ist jeder Prompt aufgebaut

1. **Was geprüft wird:** die Anforderung in einem Satz.
2. **Womit und wie das Ergebnis aussieht:** Python mit IfcOpenShell, welche Datei, Ausgabe als Tabelle.
3. **Kontrolle:** „Erkläre mir jeden Schritt in einem Satz, bevor du es ausführst.“ Damit bleibt nachvollziehbar, was die KI tut.

Teil 1 kommt vom Menschen, Teil 2 sagt der KI, was sie bauen soll, Teil 3 hält den Menschen im Bild.

Kopieren im Terminal: `cat prompts/1_raumnamen.txt`, dann markieren und in Claude Code einfügen.
