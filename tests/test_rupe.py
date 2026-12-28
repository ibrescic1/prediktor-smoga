import pandas as pd
from rupe import popuni_rupe


def test_popuni_kratku_rupu():
    sati = pd.to_datetime(["2026-12-28 01:00", "2026-12-28 02:00", "2026-12-28 05:00"], utc=True)
    zrak = pd.Series([10.0, 20.0, 50.0], index=sati)

    assert popuni_rupe(zrak).tolist() == [10.0, 20.0, 30.0, 40.0, 50.0]

    

def test_ne_popunjava_dugu_rupu():
    sati = pd.to_datetime(["2026-12-28 01:00", "2026-12-28 08:00"], utc=True)
    zrak = pd.Series([10.0, 80.0], index=sati)

    assert popuni_rupe(zrak).tolist() == [10.0, 80.0]