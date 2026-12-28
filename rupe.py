def popuni_rupe(zrak):
    zrak = zrak.resample("h").mean()
    fali = zrak.isna()
    rupa = (~fali).cumsum()
    duzina = fali.groupby(rupa).transform("sum")
    return zrak.interpolate()[~fali | (duzina <= 3)]