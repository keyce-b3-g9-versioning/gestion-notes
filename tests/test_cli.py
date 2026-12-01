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
                                            
