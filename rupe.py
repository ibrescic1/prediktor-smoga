def popuni_rupe(zrak):
    return zrak.resample("h").mean().interpolate(limit=3).dropna()