"""Ligne de commande : python -m gestion_notes donnees/exemple.csv"""
import argparse

from .classement import classer
from .export import exporter_csv
from .lecture import lire_csv
from .notes import mention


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
    args = parser.parse_args(argv)

    lignes = classer(lire_csv(args.fichier))
    if args.tri == "nom":
        lignes = sorted(lignes, key=lambda ligne: ligne[1].lower())
    for rang, nom, moy in lignes:
        print(f"{rang:>3}  {nom:<12} {moy:6.2f}  {mention(moy)}")
    if args.export:
        exporter_csv(lignes, args.export)
        print(f"Classement exporté dans {args.export}")


if __name__ == "__main__":
    main()
