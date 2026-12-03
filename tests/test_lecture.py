import pytest

from gestion_notes.__main__ import main
from gestion_notes.lecture import lire_csv


def test_lecture(tmp_path):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("# nom;notes\nAbena;12;14,5\nBella;10\n", encoding="utf-8")
    assert lire_csv(fichier) == {"Abena": [12.0, 14.5], "Bella": [10.0]}


def test_note_superieure_a_20_refusee(tmp_path):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;25\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Abena : la note 25"):
        lire_csv(fichier)


def test_note_negative_refusee(tmp_path):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Bella;-1\n", encoding="utf-8")
    with pytest.raises(ValueError, match="hors de l'intervalle 0-20"):
        lire_csv(fichier)


def test_bornes_0_et_20_acceptees(tmp_path):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Carine;0;20\n", encoding="utf-8")
    assert lire_csv(fichier) == {"Carine": [0.0, 20.0]}


def test_cli_affiche_une_erreur_claire(tmp_path):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;25\n", encoding="utf-8")
    with pytest.raises(SystemExit) as sortie:
        main([str(fichier)])
    assert "hors de l'intervalle 0-20" in str(sortie.value)
