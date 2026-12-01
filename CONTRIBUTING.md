# Guide de contribution

## Mise en route
```bash
git clone https://github.com/keyce-b3-g9-versioning/gestion-notes.git
cd gestion-notes
python -m venv .venv && source .venv/Scripts/activate   # Linux/macOS : .venv/bin/activate
pip install -e ".[dev]"
git config core.hooksPath .githooks                      # active les hooks partagés
pytest -q && ruff check .
```
Configurez votre identité avec **votre** compte GitHub : `git config user.name` et `git config user.email`.

## Branches (GitFlow)
- `main` : versions publiées. `develop` : intégration. Aucun push direct sur ces deux branches.
- `feature/<n°>-<sujet>` (ou `fix/...`) : créée depuis `develop`, une par issue.
- `release/<version>` : préparation d'une version, depuis `develop`.
- `hotfix/<version>` : correctif en production, depuis `main`, puis reporté dans `develop`.
- Versions : tags annotés SemVer (`v1.0.0`).

## Messages de commit (Conventional Commits)
Format : `type(portée): description`, par exemple `feat(notes): moyenne pondérée`.
La portée s'écrit en minuscules, sans accent ni espace (nom du module : `notes`, `cli`, `classement`, `hooks`) ; le hook `commit-msg` refuse sinon.
Types : `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`, `ci`.
Un commit = une modification logique.

## Pull requests
1. Partir de `develop` à jour, une branche par issue.
2. Nettoyer avant la revue : `git rebase -i develop` (pas de commit « wip »).
3. Ouvrir la PR vers `develop` avec `Closes #<numéro>` et le modèle fourni.
4. Indiquer dans la PR si une IA a été utilisée.
5. La CI doit être verte et un autre membre doit approuver.

## Revues
- Un relecteur différent de l'auteur, au moins une approbation.
- Laisser de vrais commentaires (clarté, tests, cas limites), pas un simple « OK ».
- Répondre aux remarques en poussant de nouveaux commits, puis redemander la revue.

## Règles
- Pas de `git push --force` sur une branche partagée (`--force-with-lease` sur sa propre branche).
- Aucun secret ni fichier généré dans le dépôt.
- En cas de conflit : le résoudre en local (`git rebase origin/develop`), tester, puis pousser.
