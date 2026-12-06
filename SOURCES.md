# Modelle und Quellen / Models and sources

Dieses Repo enthält **keine** IFC-Dateien. `python models/download_models.py` lädt sie direkt von den
Originalquellen nach `models/` (per `.gitignore` vom Commit ausgeschlossen). Für den Code im Repo gilt
die MIT-Lizenz, die Modelle behalten ihre eigenen Lizenzen.

*This repo contains **no** IFC files. The download script fetches them from the original publishers.
The MIT licence covers the code only; each model keeps its own licence.*

| Lokaler Name | Modell | Herausgeber | IFC | Lizenz |
|---|---|---|---|---|
| `tuwien_real_world.ifc` | Real-World Test Model for Escape Route Analysis | TU Wien | IFC4 (Reference View) | CC BY 4.0 |
| `tuwien_custom.ifc` | Custom Test Model for Escape Route Analysis | TU Wien | IFC4 (Reference View) | CC BY 4.0 |
| `bingk_einfamilienhaus.ifc` | Einfamilienhaus | Bundesingenieurkammer | IFC2X3 (Coordination View 2.0) | keine angegeben, siehe unten |
| `bingk_wohn_geschaeftshaus.ifc` | Wohn- und Geschäftshaus | Bundesingenieurkammer | IFC2X3 (Coordination View 2.0) | keine angegeben, siehe unten |
| `bingk_denkmal.ifc` | Denkmal | Bundesingenieurkammer | IFC2X3 (Coordination View 2.0) | keine angegeben, siehe unten |
| `bingk_hochhaus.ifc` | Hochhaus | Bundesingenieurkammer | IFC2X3 (Coordination View 2.0) | keine angegeben, siehe unten |
| `bingk_holzhaus.ifc` | Holzhaus | Bundesingenieurkammer | IFC2X3 (Coordination View 2.0) | keine angegeben, siehe unten |

---

## TU Wien: Real-World Test Model for Escape Route Analysis

- **Herausgeber:** TU Wien, Forschungsbereich Digitale Prozesse im Bauwesen (Research Unit Digital Building Process)
- **Autor:innen:** Simon Fischer, Christian Schranz, Harald Urban, Daniel Pfeiffer, Lukas Flamm
- **Link:** https://researchdata.tuwien.ac.at/records/wzp90-dmf60 (DOI [10.48436/wzp90-dmf60](https://doi.org/10.48436/wzp90-dmf60))
- **Version:** 2.0.0 (2024-06-26)
- **Lizenz:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **IFC-Version:** IFC4, Reference View, exportiert aus Archicad 26
- **Inhalt:** reales Gebäude in Wien, erstellt als Testmodell für die automatisierte Prüfung im BIM-basierten Baugenehmigungsverfahren der Stadt Wien
- **Quellenangabe (geforderte Attribution):**
  > Fischer, S., Schranz, C., Urban, H., Pfeiffer, D., & Flamm, L. (2024). *Real-World Test Model for
  > Escape Route Analysis in IFC format* (Version 2.0.0) [Data set]. TU Wien.
  > https://doi.org/10.48436/wzp90-dmf60. Lizenz: CC BY 4.0.

## TU Wien: Custom Test Model for Escape Route Analysis

- **Herausgeber:** TU Wien, Forschungsbereich Digitale Prozesse im Bauwesen
- **Autor:innen:** Simon Fischer, Christian Schranz, Harald Urban, Daniel Pfeiffer, Sebastian Zdanowicz
- **Link:** https://researchdata.tuwien.ac.at/records/a185k-86v39 (DOI [10.48436/a185k-86v39](https://doi.org/10.48436/a185k-86v39))
- **Version:** 2.0.0 (2024-06-26)
- **Lizenz:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **IFC-Version:** IFC4, Reference View, exportiert aus Archicad 26
- **Inhalt:** fiktives fünfgeschossiges Testgebäude mit gezielt eingebauten Prüfszenarien für die Fluchtweganalyse
- **Quellenangabe (geforderte Attribution):**
  > Fischer, S., Schranz, C., Urban, H., Pfeiffer, D., & Zdanowicz, S. (2024). *Custom Test Model for
  > Escape Route Analysis in IFC format* (Version 2.0.0) [Data set]. TU Wien.
  > https://doi.org/10.48436/a185k-86v39. Lizenz: CC BY 4.0.

## Bundesingenieurkammer (BIngK): BIM-Projektbeispiele

- **Herausgeber:** Bundesingenieurkammer e. V., Berlin
- **Modelle erstellt von:** Ingenieurbüro v. Spiess & Partner mbB (laut BIngK-Seite)
- **Offizielle Download-Seite:** https://bingk.de/projektbeispiele-bim/ (Abschnitt „Projektbeispiele vom
  Ingenieurbüro v. Spiess & Partner mbB“, Knopf „ifc-Modell“ je Projekt)
- **Direkte Downloads (ZIP mit je einer IFC-Datei):**
  - Einfamilienhaus: https://bingk.de/wp-content/uploads/2022/09/Einfamilienhaus.zip
  - Wohn- und Geschäftshaus: https://bingk.de/wp-content/uploads/2022/09/Wohn-Geschaeftshaus.zip
  - Denkmal: https://bingk.de/wp-content/uploads/2022/09/Denkmal.zip
  - Hochhaus: https://bingk.de/wp-content/uploads/2022/09/Hochhaus.zip
  - Holzhaus: https://bingk.de/wp-content/uploads/2022/09/Holzhaus.zip
- **IFC-Version:** alle IFC2X3, Coordination View 2.0, exportiert aus Autodesk Revit (2020–2023).
  Achtung: `bingk_denkmal.ifc` ist in **Zentimetern** modelliert, alle anderen in Metern.
- **Lizenz:** Auf der Seite ist **keine Lizenz** angegeben. Die Modelle werden öffentlich und ohne
  Anmeldung zum Download angeboten. Wir verteilen sie deshalb nicht weiter, sondern laden sie nur von der
  Originalquelle. Wer die Modelle über diesen Workshop hinaus nutzen oder veröffentlichen will, sollte bei
  der BIngK nachfragen (info@bingk.de).
- **Quellenangabe (empfohlen):**
  > Bundesingenieurkammer e. V.: BIM-Projektbeispiele, Modelle „Einfamilienhaus“, „Wohn- und
  > Geschäftshaus“, „Denkmal“, „Hochhaus“, „Holzhaus“ vom Ingenieurbüro v. Spiess & Partner mbB.
  > https://bingk.de/projektbeispiele-bim/ (abgerufen am 06.12.2026).

### Manueller Download, falls das Skript scheitert

1. https://bingk.de/projektbeispiele-bim/ im Browser öffnen.
2. Beim gewünschten Projekt auf „ifc-Modell“ klicken und die ZIP-Datei speichern.
3. ZIP entpacken und die `.ifc`-Datei unter dem lokalen Namen aus der Tabelle oben nach `models/` legen,
   z. B. `Wohn-Geschäftshaus.ifc` → `models/bingk_wohn_geschaeftshaus.ifc`.

Für TU Wien geht es genauso: Record-Seite öffnen, unter „Files“ die `.ifc`-Datei laden und umbenennen.
