from gestion_notes.__main__ import main


def test_cli_affiche_statut_admis_et_ajourne(tmp_path, capsys):
    fichier_csv = tmp_path / "notes.csv"
    fichier_csv.write_text("Alice;14;16\nBob;8;9\n", encoding="utf-8")

    main([str(fichier_csv)])
    sortie = capsys.readouterr().out.splitlines()

    assert len(sortie) == 2
    assert "Alice" in sortie[0]
    assert "Bien" in sortie[0]
    assert "(Admis)" in sortie[0]
    assert "Bob" in sortie[1]
    assert "Ajourné" in sortie[1]
    assert "(Ajourné)" in sortie[1]
