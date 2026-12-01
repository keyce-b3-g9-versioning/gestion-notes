# gestion-notes

Petit outil en Python qui calcule les moyennes, les mentions et le classement d'une promotion à partir d'un fichier CSV.

C'est le dépôt de départ du TP final du cours « Versionning avec Git et GitHub » (Bachelor 3, KEYCE). Le code est volontairement simple : ce qui compte dans ce TP, c'est la façon dont votre équipe le fait évoluer avec Git et GitHub.

## Installation

```bash
python -m venv .venv
# Windows (Git Bash) : source .venv/Scripts/activate
# Linux / macOS      : source .venv/bin/activate
pip install -e ".[dev]"
```

## Utilisation

```bash
python -m gestion_notes donnees/exemple.csv
python -m gestion_notes donnees/exemple.csv --export classement.csv
```

## Tests

```bash
pytest
ruff check .
```

## Organisation du dépôt

| Dossier | Contenu |
|---|---|
| `gestion_notes/` | le code (notes, classement, statistiques, lecture et export CSV) |
| `tests/` | les tests pytest |
| `donnees/` | un fichier de notes d'exemple |
| `site/` | le modèle de la page GitHub Pages du projet |
| `outils/` | création des labels, milestones et issues ; génération du site |

## Pour l'équipe

1. Complétez `EQUIPE.md`.
2. Créez les labels, milestones et issues : `python outils/initialiser_github.py --repo <organisation>/<depot>`.
3. Lisez l'énoncé du TP : les règles de branches, de commits et de revue y sont décrites.

## Option de tri

```bash
python -m gestion_notes donnees/exemple.csv --tri nom
```

Par défaut, le classement est affiché par moyenne (`--tri moyenne`). Avec `--tri nom`, les lignes sont affichées par ordre alphabétique et gardent leur rang.

## Installation sous PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

## Contribuer

Les règles de branches, de commits et de revue sont dans `CONTRIBUTING.md`.

## Site GitHub Pages

Le site du projet est publié sur GitHub Pages : [https://keyce-b3-g9-versioning.github.io/gestion-notes/](https://keyce-b3-g9-versioning.github.io/gestion-notes/)

## Exemple de sortie

Commande :

```bash
python -m gestion_notes donnees/exemple.csv
```

Résultat :

```text
  1  Carine         17.00  Très bien   (Admis)
  2  Emmanuel       15.00  Bien        (Admis)
  3  Abena          13.00  Assez bien  (Admis)
  4  Bella          13.00  Assez bien  (Admis)
  5  Fanta          11.00  Passable    (Admis)
  6  Daouda          9.33  Ajourné     (Ajourné)
```

## Options

Résultat de `python -m gestion_notes --help` :

```text
usage: gestion_notes [-h] [--export FICHIER] [--tri {moyenne,nom}]
                     [--json FICHIER]
                     fichier

Classement d'une promotion

positional arguments:
  fichier              fichier CSV de notes (nom;note1;note2;...)

options:
  -h, --help           show this help message and exit
  --export FICHIER     exporter le classement en CSV
  --tri {moyenne,nom}  ordre d'affichage (defaut : moyenne)
  --json FICHIER       exporter le classement en JSON
```
