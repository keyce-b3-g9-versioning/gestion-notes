"""Ligne de commande : python -m gestion_notes donnees/exemple.csv"""
import argparse
import sys

from .classement import classer
from .export import exporter_csv, exporter_json
from .lecture import lire_csv
from .notes import admis, mention
from .stats import ecart, mediane


def main(argv=None):
    parser = argparse.ArgumentParser(prog="gestion_notes", description="Classement d'une promotion")
    parser.add_argument("fichier", help="fichier CSV de notes (nom;note1;note2;...)")
    parser.add_argument("--export", metavar="FICHIER", help="exporter le classement en CSV")
    parser.add_argument(
        "--tri",
        choices=["moyenne", "nom"],
        default="moyenne",
        help="ordre d'affichage (defaut : moyenne)",
    )
    parser.add_argument("--json", metavar="FICHIER", help="exporter le classement en JSON")
    args = parser.parse_args(argv)

    try:
        etudiants = lire_csv(args.fichier)
    except ValueError as erreur:
        sys.exit(f"Erreur : {erreur}")
    sans_notes = [nom for nom, notes in etudiants.items() if not notes]
    for nom in sans_notes:
        print(f"Attention : {nom} n'a aucune note, il est exclu du classement.", file=sys.stderr)
        del etudiants[nom]

    lignes = classer(etudiants)
    if args.tri == "nom":
        lignes = sorted(lignes, key=lambda ligne: ligne[1].lower())
    for rang, nom, moy in lignes:
        statut = "Admis" if admis(moy) else "Ajourné"
        print(f"{rang:>3}  {nom:<12}  {moy:6.2f}  {mention(moy):<10}  ({statut})")

    moyennes = [moy for _, _, moy in lignes]
    if moyennes:
        taux_reussite = sum(admis(moy) for moy in moyennes) / len(moyennes) * 100
        print()
        print("Statistiques de la promotion :")
        print(f"  Moyenne de la promotion : {sum(moyennes) / len(moyennes):.2f}/20")
        print(f"  Médiane de la promotion : {mediane(moyennes):.2f}/20")
        print(f"  Écart des moyennes : {ecart(moyennes):.2f}")
        print(f"  Taux de réussite : {taux_reussite:.2f}%")
    else:
        print()
        print("Statistiques indisponibles : aucun étudiant classé.")

    if args.export:
        exporter_csv(lignes, args.export)
        print(f"Classement exporté dans {args.export}")
    if args.json:
        exporter_json(lignes, args.json)
        print(f"Classement JSON exporté dans {args.json}")


if __name__ == "__main__":
    main()
