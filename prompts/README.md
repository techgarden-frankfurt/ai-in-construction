# Prompts für TechGarden #2

Fertige Prompts zum Kopieren in Claude Code, im Repo-Ordner gestartet.

| Datei | Wofür |
| --- | --- |
| `1_raumnamen.txt` | Live-Demo Weg 3: Räume ohne Name oder Nummer |
| `2_ids_erstellen.txt` | Optional: dieselbe Prüfung als IDS, Schritt 1 |
| `3_ids_pruefen.txt` | Optional: IDS-Prüfung, Schritt 2 |
| `4_handson.txt` | Hands-on für alle. Eigene Anforderung? Ersten Satz ersetzen. |

## So ist jeder Prompt aufgebaut

1. **Was geprüft wird:** die Anforderung in einem Satz.
2. **Womit und wie das Ergebnis aussieht:** Python mit IfcOpenShell, welche Datei, Ausgabe als Tabelle.
3. **Kontrolle:** „Erkläre mir jeden Schritt in einem Satz, bevor du es ausführst.“ Damit bleibt nachvollziehbar, was die KI tut.

Teil 1 kommt vom Menschen, Teil 2 sagt der KI, was sie bauen soll, Teil 3 hält den Menschen im Bild.

Kopieren im Terminal: `cat prompts/1_raumnamen.txt`, dann markieren und in Claude Code einfügen.
