import joblib
from lightgbm import LGBMRegressor
from priprema import napravi_tabelu, ULAZI

modeli = {}
for h in range(1, 25):
    t = napravi_tabelu(h)
    model = LGBMRegressor(objective="mae", random_state=0, verbose=-1)
    model.fit(t[ULAZI], t["pm25"])
    modeli[h] = model
    print("gotovo", h)

joblib.dump({"modeli": modeli, "ulazi": ULAZI}, "data/modeli.joblib")
print("Sacuvano", len(modeli), "modela")