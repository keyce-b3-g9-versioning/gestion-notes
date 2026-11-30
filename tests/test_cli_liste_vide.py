from gestion_notes.__main__ import main


def test_etudiant_sans_note_affiche_un_avertissement(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nGaston;\n", encoding="utf-8")

    main([str(fichier)])

    sortie = capsys.readouterr()
    assert "Gaston" in sortie.err
    assert "Abena" in sortie.out
