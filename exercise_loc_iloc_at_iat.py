"""
Pandas: loc, iloc, at, iat.

Mavzu: label bo'yicha (loc, at) va pozitsiya bo'yicha (iloc, iat) tanlash,
kesimlar, shart bo'yicha tanlash va nusxada qiymat o'zgartirish.
"""

import pandas as pd

# 0. Ma'lumotlarni tayyorlash (Markaziy Osiyo aholisi, mln)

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
print(df)

# 1-masala: loc bilan qator va ustunlarni label bo'yicha tanlash

print("\n1-masala")
print(df.loc[[2018, 2016], ["Uzbekistan", "Tajikistan"]])

print(type(df.loc[2018]).__name__)  # Series (bitta label)
print(type(df.loc[[2018]]).__name__)  # DataFrame (ro'yxat bilan)

# 2-masala: iloc bilan pozitsiya bo'yicha tanlash

print("\n2-masala")
print(df.iloc[[4, 5], [0, 1, 2]])
print(df.iloc[4:, 0:3])  # xuddi shu natija, kesim bilan

# 3-masala: loc kesimi oxirini kiritadi, iloc kesimi kiritmaydi

print("\n3-masala")
print(df.loc[2019:2017].index.tolist())  # [2019, 2018, 2017] (3 ta)
print(df.iloc[1:3].index.tolist())  # [2019, 2018] (2 ta)

# Index kamayuvchi (2020 -> 2015), shuning uchun teskari kesim bo'sh chiqadi
print(df.loc[2017:2019].shape)  # (0, 5)

# 4-masala: at (label) va iat (pozitsiya) bitta qiymat uchun

print("\n4-masala")
print(round(df.at[2020, "Kazakhstan"] - df.at[2015, "Kazakhstan"], 1))

a = df.iat[0, 1]  # 0-qator (2020), 1-ustun (Kazakhstan)
b = df.iat[5, 1]  # 5-qator (2015), 1-ustun (Kazakhstan)
print(round(a - b, 1))

# 5-masala: shart bo'yicha qatorlar va tanlangan ustunlar

print("\n5-masala")
print(df.loc[df["Tajikistan"] > 9, ["Tajikistan", "Kyrgyzstan"]])

# 6-masala: nusxa ustida o'zgartirish (asl df o'zgarmaydi)

print("\n6-masala")
df_nusxa = df.copy()

df_nusxa.at[2017, "Turkmenistan"] = 5.85

shart = df_nusxa["Kyrgyzstan"] > 6.3
df_nusxa.loc[shart, "Kyrgyzstan"] += 0.1

print(df_nusxa)
print(df_nusxa.at[2017, "Turkmenistan"])  # 5.85
print(df.at[2017, "Turkmenistan"])  # 5.8 (asl df o'zgarmagan)