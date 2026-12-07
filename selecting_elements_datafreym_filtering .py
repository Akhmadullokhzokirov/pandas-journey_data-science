"""
Pandas: DataFrame da ustun va qatorlarni tanlash, filtrlash.

Mavzu: Markaziy Osiyo davlatlari aholisi (mln). Ustun tanlash (Series /
DataFrame / array), qator kesimi, boolean maska bilan filtrlash,
transpose.
"""

import pandas as pd

# 1. Ma'lumotlarni tayyorlash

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

# 2. Transpose: qator va ustunlarni almashtirish

print("df.T shakli:", df.T.shape)  # (5, 6)
# transpose(copy=True) pandas 3 da eskirgan; nusxa kerak bo'lsa: df.T.copy()
print()

# 3. Ustun tanlash

s = df["Uzbekistan"]  # bitta qavs -> Series
print(type(s).__name__, s.to_numpy())  # 1D array

s_df = df[["Uzbekistan"]]  # ikkita qavs -> DataFrame
print(type(s_df).__name__)

arr = df[["Uzbekistan", "Turkmenistan"]].to_numpy()  # 2D array
print("2D array shakli:", arr.shape, "\n")

# 4. Qator tanlash

# Diqqat: df[3:] filtrlash emas, pozitsiya bo'yicha kesim (4-qatordan boshlab)
print("df[3:]:\n", df[3:], "\n")

print("df.loc[2019] (label bo'yicha qator):\n", df.loc[2019], "\n")

# 5. Filtrlash (boolean maska)

print("df > 10:\n", df > 10, "\n")

# df[df > 10] qatorlarni o'chirmaydi: False joylarga NaN qo'yadi
print("df[df > 10]:\n", df[df > 10], "\n")

# Shart bo'yicha qatorlarni tanlash
print("df[df['Uzbekistan'] > 32]:\n", df[df["Uzbekistan"] > 32], "\n")

# Bitta ustun bilan ishlash: avval ajratib oling, keyin filtrlang
dfuz = df[["Uzbekistan"]]
print("dfuz[dfuz['Uzbekistan'] > 32]:\n", dfuz[dfuz["Uzbekistan"] > 32], "\n")

# Qator va ustunni birga tanlash
print(df.loc[df["Uzbekistan"] > 32, ["Uzbekistan", "Kazakhstan"]])