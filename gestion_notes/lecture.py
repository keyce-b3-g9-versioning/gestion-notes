"""Lecture d'un fichier de notes au format CSV.

Format attendu : une ligne par étudiant, séparateur point-virgule,
le nom puis les notes sur 20. Exemple : « Abena;12;14;15 ».
"""
import csv

NOTE_MIN = 0
NOTE_MAX = 20


def lire_csv(chemin):
    """Renvoie un dictionnaire {nom: [notes]}.

    Lève ValueError si une note est en dehors de l'intervalle 0-20.
    """
    etudiants = {}
    with open(chemin, encoding="utf-8", newline="") as f:
        for ligne in csv.reader(f, delimiter=";"):
            if not ligne or ligne[0].startswith("#"):
                continue
            nom, *notes = ligne
            nom = nom.strip()
            valeurs = [float(n.replace(",", ".")) for n in notes if n.strip()]
            for note in valeurs:
                if not NOTE_MIN <= note <= NOTE_MAX:
                    raise ValueError(f"{nom} : la note {note:g} est hors de l'intervalle 0-20")
            etudiants[nom] = valeurs
    return etudiants
