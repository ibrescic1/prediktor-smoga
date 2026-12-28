from kes import iz_kesa


def test_pamti_rezultat():
    pozivi = []

    def racunaj():
        pozivi.append(1)
        return 42

    assert iz_kesa("proba", racunaj) == 42
    assert iz_kesa("proba", racunaj) == 42
    assert len(pozivi) == 1