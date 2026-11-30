"""Test de caractérisation : fige le comportement ACTUEL de l'export avant toute modification.

Il ne dit pas que ce comportement est juste : seulement qu'il ne doit pas changer par accident.
"""
from export.exporteur import exporter

# TODO étape 3 : faire compléter ATTENDU_1001 avec les lignes exportées AUJOURD'HUI pour la commande 1001
# (sans corriger quoi que ce soit dans l'export)
ATTENDU_1001 = []


def test_l_export_de_la_commande_1001_ne_change_pas(base_demo, tmp_path):
    sortie = tmp_path / "import.csv"
    exporter(str(base_demo), str(sortie))
    lignes = sortie.read_text(encoding="utf-8").splitlines()
    assert [ligne for ligne in lignes if ligne.startswith("1001;")] == ATTENDU_1001
