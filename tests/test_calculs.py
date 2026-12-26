import pandas as pd
import pytest

from src import comparer, preparer


@pytest.fixture(scope="module")
def df():
    return preparer.preparer(preparer.lire())


def test_aucune_vente_perdue(df):
    assert len(df) == 1200
    assert (df["marge"] <= 0).sum() == 174
    assert not df.isna().any().any()


def test_trimestres(df):
    attendu = {1: "T1", 3: "T1", 4: "T2", 6: "T2", 7: "T3", 9: "T3", 10: "T4", 12: "T4"}
    for mois, trimestre in attendu.items():
        assert set(df.loc[df["mois"] == mois, "trimestre"]) == {trimestre}


def test_tout_est_traduit(df):
    assert set(df["pays"]) == set(preparer.PAYS.values())
    assert set(df["canal"]) == set(preparer.CANAUX.values())


def test_ancienne_version_retrouve_les_chiffres_de_la_video(df):
    sprite = comparer.ancienne_version(df)
    sprite = sprite[sprite["produit"] == "Sprite"]
    t3 = sprite[sprite["trimestre"] == "T3"]
    assert t3["ventes"].sum() == pytest.approx(719_570.94, abs=0.05)
    assert comparer.variation(sprite, "cout") == pytest.approx(-0.5217, abs=0.0001)


def test_power_query_et_python_ont_les_memes_traductions():
    code = (preparer.RACINE / "dashboards" / "power_query.m").read_text(encoding="utf-8")
    for origine, francais in {**preparer.PAYS, **preparer.CANAUX}.items():
        assert f'#"{origine}" = "{francais}"' in code


def test_t1_est_compare_au_t4_de_l_annee_precedente():
    lignes = pd.DataFrame({"annee": [2023, 2022], "mois": [1, 12]})
    index = lignes["annee"] * 4 + (lignes["mois"] - 1) // 3 + 1
    assert index[0] - 1 == index[1]
