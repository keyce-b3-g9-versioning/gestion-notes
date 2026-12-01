from gestion_notes.__main__ import main


def test_main_affiche_statistiques_de_la_promotion(tmp_path, capsys):
    source = tmp_path / "notes.csv"
    source.write_text("Awa;8;8\nBenoit;12;12\nChloe;16;16\n", encoding="utf-8")

    main([str(source)])

    sortie = capsys.readouterr().out
    assert "Moyenne de la promotion : 12.00/20" in sortie
    assert "Médiane de la promotion : 12.00/20" in sortie
    assert "Écart des moyennes : 8.00" in sortie
    assert "Taux de réussite : 66.67%" in sortie


def test_main_signale_les_statistiques_indisponibles_si_classement_vide(tmp_path, capsys):
    source = tmp_path / "notes.csv"
    source.write_text("# aucune donnée\n", encoding="utf-8")

    main([str(source)])

    assert "Statistiques indisponibles : aucun étudiant classé." in capsys.readouterr().out
