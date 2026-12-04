"""
Pandas: elementlarni tanlash va filtrlash.

Mavzu: Series va DataFrame, [] bilan tanlash, pozitsiya va label bo'yicha
kesim (slice), qiymat bo'yicha filtrlash, loc / iloc.
"""

import numpy as np
import pandas as pd

# 1. Ma'lumotlarni tayyorlash

data = {
    "Yil": [2021, 2020, 2019, 2018, 2017, 2016, 2015, 2010],
    "Aholi soni": [33.9, 33.5, 33.2, 32.8, 33.3, 29.5, 28.5, 27.5],
    "Temp": [1.54, 1.48, 1.40, 1.36, 1.33, 1.30, 1.55, 1.59],
    "Zichlik": [79.77, 78.8, 77.7, 76.6, 75.5, 74.4, 73.3, 72.2],
}
df = pd.DataFrame(data)

# 2. Bitta ustun: Series yoki DataFrame?

population = df["Aholi soni"]  # Series (bitta qavs)
population_df = df[["Aholi soni"]]  # DataFrame (ikkita qavs)
print(type(population).__name__, "|", type(population_df).__name__, "\n")

# 3. Series dan element tanlash (index: 0, 1, 2, ...)

print(population[1], type(population[1]).__name__)  # bitta qiymat (skalyar)
print(type(population[[1]]).__name__)  # ro'yxat bilan -> Series
print(population[0:4].tolist())  # kesim: pozitsiya bo'yicha, oxiri kirmaydi
print(population[[1, 2, 3, 4]].tolist(), "\n")

# Teskari kesim bo'sh natija beradi (xato emas)
print("population[21:16] ->", population[21:16].tolist(), "\n")

# 4. Harfli index bilan Series

obj = pd.Series(np.arange(8), index=list("abcdefgh"))
print(obj, "\n")

print(obj["a"])  # bitta qiymat
print(obj[["a"]])  # Series
print(obj[0:4].tolist())  # raqamli kesim: pozitsiya, oxiri kirmaydi
print(obj["a":"f"].tolist())  # label kesim: oxiri KIRADI
print(obj[["a", "g"]].tolist(), "\n")

# 5. Muhim: harfli indexda obj[1] ishlamaydi (pandas 3)

try:
    obj[[1, 5]]
except KeyError as err:
    print("obj[[1, 5]] -> KeyError:", err)

print("iloc bilan:", obj.iloc[[1, 5]].tolist(), "\n")

# 6. Kesim orqali qiymat o'zgartirish

obj["a":"c"] = 15
print(obj.tolist(), "\n")

# 7. Filtrlash (boolean maska)

print(obj[obj < 7], "\n")

print(df[df["Aholi soni"] > 33], "\n")

# Qator va ustunni birga tanlash
print(df.loc[df["Aholi soni"] > 33, ["Yil", "Aholi soni"]], "\n")

# 8. loc (label) va iloc (pozitsiya)

print(df.iloc[0:3, 1:3])