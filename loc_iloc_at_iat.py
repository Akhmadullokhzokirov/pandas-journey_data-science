"""
Pandas: loc, iloc, at, iat va manfiy indeks.

Mavzu: label bo'yicha (loc, at) va pozitsiya bo'yicha (iloc, iat) tanlash,
bitta qiymat bilan arifmetika, list va Series da manfiy indeks farqi.
"""

import numpy as np
import pandas as pd

# 1. Ma'lumotlarni tayyorlash (Markaziy Osiyo aholisi, mln)

uz = {2020: 33.5, 2019: 32.9, 2018: 32.5, 2017: 31.9, 2016: 31.4, 2015: 30.9}
kz = {2020: 18.8, 2019: 18.5, 2018: 18.3, 2017: 18.1, 2016: 17.8, 2015: 17.5}
tj = {2020: 9.5, 2019: 9.3, 2018: 9.1, 2017: 8.9, 2016: 8.7, 2015: 8.5}
kg = {2020: 6.5, 2019: 6.4, 2018: 6.3, 2017: 6.2, 2016: 6.1, 2015: 6.0}
tm = {2020: 6.0, 2019: 5.9, 2018: 5.9, 2017: 5.8, 2016: 5.6, 2015: 5.5}

df = pd.DataFrame(
    {
        "Uzbekistan": uz,
        "Kazakhstan": kz,
        "Tajikistan": tj,
        "Kyrgyzstan": kg,
        "Turkmenistan": tm,
    }
)
print(df, "\n")

# 2. Ikkita qavs: bitta ustun, lekin DataFrame sifatida

print(type(df[["Kazakhstan"]]).__name__, "\n")

# 3. loc: label (yorliq) bo'yicha

print("df.loc[[2017]]:\n", df.loc[[2017]], "\n")
print("df.loc[[2015, 2020]]:\n", df.loc[[2015, 2020]], "\n")  # berilgan tartibda

# 4. iloc: pozitsiya (raqam) bo'yicha

print("df.iloc[[0, 3]]:\n", df.iloc[[0, 3]], "\n")  # 0-qator (2020) va 3-qator (2017)

# 5. at: label bo'yicha BITTA qiymat

print(df.at[2015, "Uzbekistan"])  # 30.9
print(df.at[2020, "Turkmenistan"])  # 6.0

# Bitta qiymatlar bilan arifmetika qilish mumkin
print(round(df.at[2020, "Turkmenistan"] - df.at[2015, "Turkmenistan"], 1), "\n")  # 0.5

# 6. iat: pozitsiya bo'yicha BITTA qiymat

print(df.iat[2, 1])  # 2-qator (2018), 1-ustun (Kazakhstan) -> 18.3
print(df.iat[-1, 0], "\n")  # oxirgi qator, birinchi ustun -> 30.9

# 7. Manfiy indeks: list, Series va iloc

nums = list(range(10, 21))
print("list nums[-1]:", nums[-1])  # list da ishlaydi

obj = pd.Series(np.arange(10, 21))  # index: 0, 1, 2, ... (raqamli)
ser = pd.Series(np.arange(5), index=["a", "b", "c", "d", "e"])  # index: harfli

# Series da [-1] pozitsiya emas, label deb qaraladi -> KeyError
for name, series in [("obj", obj), ("ser", ser)]:
    try:
        series[-1]
    except KeyError as err:
        print(f"{name}[-1] -> KeyError:", err)

# iloc esa har doim pozitsiya bo'yicha ishlaydi (raqamli va harfli indexda)
print("obj.iloc[-1]:", obj.iloc[-1])  # 20
print("ser.iloc[-1]:", ser.iloc[-1], "\n")  # 4

# 8. Xato turlari: at -> KeyError, iat -> IndexError

try:
    df.at[1, "Uzbekistan"]  # 1 labeli yo'q
except KeyError as err:
    print("df.at[1, 'Uzbekistan'] -> KeyError:", err)

try:
    df.iat[2015, 0]  # pozitsiya chegaradan tashqarida
except IndexError as err:
    print("df.iat[2015, 0] -> IndexError:", err)