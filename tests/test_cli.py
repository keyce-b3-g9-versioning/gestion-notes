from gestion_notes.__main__ import main


def _lignes(capsys, tmp_path, *options):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Noubibou;18;18\nevelyne;10;10\nRhode;14;14\n", encoding="utf-8")
    main([str(fichier), *options])
    return [ligne.split() for ligne in capsys.readouterr().out.splitlines() if ligne.strip()]


def test_tri_par_defaut_moyenne(capsys, tmp_path):
    lignes = _lignes(capsys, tmp_path)
    assert [ligne[1] for ligne in lignes] == ["Noubibou", "Rhode", "evelyne"]


def test_tri_par_nom_garde_le_rang(capsys, tmp_path):
    lignes = _lignes(capsys, tmp_path, "--tri", "nom")
    assert [ligne[1] for ligne in lignes] == ["evelyne", "Noubibou", "Rhode"]
    assert [ligne[0] for ligne in lignes] == ["3", "1", "2"]
