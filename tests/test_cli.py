import json

from gestion_notes.__main__ import main


def test_main_exports_json(tmp_path, capsys):
    source = tmp_path / "notes.csv"
    destination = tmp_path / "classement.json"
    source.write_text("Awa;10;12\nBenoit;14;16\n", encoding="utf-8")

    main([str(source), "--json", str(destination)])

    assert json.loads(destination.read_text(encoding="utf-8")) == [
        {"rang": 1, "nom": "Benoit", "moyenne": 15.0, "mention": "Bien"},
        {"rang": 2, "nom": "Awa", "moyenne": 11.0, "mention": "Passable"},
    ]
    assert "Classement JSON exporté" in capsys.readouterr().out


def _lignes(capsys, tmp_path, *options):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Noubibou;18;18\nevelyne;10;10\nRhode;14;14\n", encoding="utf-8")
    main([str(fichier), *options])
    return [
        ligne.split()
        for ligne in capsys.readouterr().out.splitlines()
        if ligne.split() and ligne.split()[0].isdigit()
    ]


def test_tri_par_defaut_moyenne(capsys, tmp_path):
    lignes = _lignes(capsys, tmp_path)
    assert [ligne[1] for ligne in lignes] == ["Noubibou", "Rhode", "evelyne"]


def test_tri_par_nom_garde_le_rang(capsys, tmp_path):
    lignes = _lignes(capsys, tmp_path, "--tri", "nom")
    assert [ligne[1] for ligne in lignes] == ["evelyne", "Noubibou", "Rhode"]
    assert [ligne[0] for ligne in lignes] == ["3", "1", "2"]


def test_cli_affiche_statut_admis_et_ajourne(tmp_path, capsys):
    fichier_csv = tmp_path / "notes.csv"
    fichier_csv.write_text("Alice;14;16\nBob;8;9\n", encoding="utf-8")

    main([str(fichier_csv)])
    sortie = [
        ligne
        for ligne in capsys.readouterr().out.splitlines()
        if ligne.split() and ligne.split()[0].isdigit()
    ]

    assert len(sortie) == 2
    assert "Alice" in sortie[0]
    assert "Bien" in sortie[0]
    assert "(Admis)" in sortie[0]
    assert "Bob" in sortie[1]
    assert "Ajourné" in sortie[1]
    assert "(Ajourné)" in sortie[1]
