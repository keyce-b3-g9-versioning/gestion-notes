from outils.triage_ia import construire_commentaire, construire_prompt, extraire_label


def test_label_valide():
    label, raison = extraire_label('{"label": "bug", "raison": "Le calcul est faux."}')
    assert label == "bug"
    assert raison == "Le calcul est faux."


def test_label_en_majuscules_accepte():
    assert extraire_label('{"label": " Bug ", "raison": "x"}')[0] == "bug"


def test_label_inconnu_refuse():
    assert extraire_label('{"label": "urgent", "raison": "x"}') == (None, None)


def test_reponse_qui_n_est_pas_du_json():
    assert extraire_label("Je pense que c'est un bug.") == (None, None)


def test_json_qui_n_est_pas_un_objet():
    assert extraire_label('["bug"]') == (None, None)


def test_prompt_tronque_et_contient_le_titre():
    prompt = construire_prompt("Moyenne fausse", "x" * 10000)
    assert "Moyenne fausse" in prompt
    assert len(prompt) < 6000


def test_commentaire_sans_label():
    assert "pas de proposition fiable" in construire_commentaire(None, None)


def test_commentaire_avec_label_rappelle_la_verification():
    texte = construire_commentaire("bug", "Le calcul est faux.")
    assert "`bug`" in texte
    assert "à vérifier" in texte
