# AI in Construction · TechGarden Frankfurt

**Build. Code. Ship.**

TechGarden #2: rule-based checks vs. AI on public IFC models. We take real building models, ask
the same questions with a script and with an AI model, and compare what each one finds.

## What is in here

| Folder | Content |
|---|---|
| [`models/`](models/) | `download_models.py` fetches the public IFC models. The models themselves are not in the repository. |
| [`tools/`](tools/) | `inspect_model.py`: quick overview of a model (schema, storeys, element counts, property and quantity sets) |
| [`aic/`](aic/) | Small shared helpers: load a model by short name, write results as CSV |
| [`tasks/`](tasks/) | Tasks, in preparation: `a_data_quality`, `b_geometry_issues`, `c_quantities` |
| [`solutions/`](solutions/) | Reference solutions for the tasks, in preparation |
| [`results/`](results/) | Generated output (CSV); not committed |
| [`testset/`](testset/) | Testset to compare Weg 1 (AI alone) and Weg 3 (AI writes a script) against expected values set by a person; `compare.py` counts the results |

## The models

Seven public models from two publishers:

| Local name | Publisher | IFC | Licence |
|---|---|---|---|
| `tuwien_real_world` | TU Wien | IFC4 | CC BY 4.0 |
| `tuwien_custom` | TU Wien | IFC4 | CC BY 4.0 |
| `bingk_einfamilienhaus` | Bundesingenieurkammer | IFC2X3 | none stated |
| `bingk_wohn_geschaeftshaus` | Bundesingenieurkammer | IFC2X3 | none stated |
| `bingk_denkmal` | Bundesingenieurkammer | IFC2X3 | none stated |
| `bingk_hochhaus` | Bundesingenieurkammer | IFC2X3 | none stated |
| `bingk_holzhaus` | Bundesingenieurkammer | IFC2X3 | none stated |

Links, versions and the required attributions are in [`SOURCES.md`](SOURCES.md). Because the
Bundesingenieurkammer states no licence, we do not redistribute any model: the script downloads
each one from its original publisher.

## Getting started

You need Python 3.12 or later.

```
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -e ".[dev]"              # ifcopenshell, plus pytest and ruff

python models/download_models.py --list
python models/download_models.py     # all models into models/, existing files are skipped
python tools/inspect_model.py models/*.ifc --short
```

Example output (one line per model):

```
bingk_wohn_geschaeftshaus.ifc  IFC2X3 METRE      storeys= 9 walls= 402 doors= 161 windows=  67 ...
tuwien_custom.ifc              IFC4   METRE      storeys= 5 walls= 157 doors=  73 windows=  82 ...
```

In your own scripts:

```python
from aic import load_model, save_csv

model = load_model("tuwien_custom")          # short name or path
rows = [{"guid": w.GlobalId, "name": w.Name} for w in model.by_type("IfcDoor")]
save_csv(rows, "doors_tuwien_custom.csv")    # written to results/
```

## Rules

- Models are only read, never changed.
- Never commit IFC files, results or API keys. `.gitignore` excludes models and results.
- When you publish anything based on a TU Wien model, give the attribution from `SOURCES.md` (CC BY 4.0).

## Licence

The code is under the [MIT licence](LICENSE). The models keep their own licences, see
[`SOURCES.md`](SOURCES.md).
