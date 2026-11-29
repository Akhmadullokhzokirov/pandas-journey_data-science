"""
Pandas: qayta indekslash (reindex).

Mavzu: reindex() yordamida indeksni tartiblash, yetishmayotgan yillarni
qo'shish (NaN, nearest, ffill) va ustunlarni qayta tanlash.
Oxirida reindex() va loc[] farqi ko'rsatilgan.
"""

import pandas as pd

# 1. Ma'lumotlarni tayyorlash

data = {
    "Yil": [2021, 2020, 2019, 2018, 2017, 2016, 2015, 2010],
    "Aholi soni": [33.9, 33.5, 33.2, 32.8, 33.3, 29.5, 28.5, 27.5],
    "Temp": [1.54, 1.48, 1.40, 1.36, 1.33, 1.30, 1.55, 1.59],
    "Zichlik": [79.77, 78.8, 77.7, 76.6, 75.5, 74.4, 73.3, 72.2],
}

df = pd.DataFrame(data)
df.index = [21, 20, 19, 18, 17, 16, 15, 10]
print("Boshlang'ich df:\n", df, "\n")

# 2. reindex: natija saqlanmasa, df o'zgarmaydi

new_order = sorted(df.index)  # [10, 15, 16, ..., 21]

df.reindex(new_order)  # natija hech qayerga saqlanmadi
print("Saqlanmagan reindex dan keyin index:", df.index.tolist())

df = df.reindex(new_order)  # natijani df ga saqlaymiz
print("Saqlangandan keyin index:", df.index.tolist(), "\n")

# 3. Faqat kerakli indekslar

print("reindex([10, 15, 20]):\n", df.reindex([10, 15, 20]), "\n")

# 4. Yetishmayotgan yillarni to'ldirish
#    (method= uchun index monoton bo'lishi shart: o'suvchi yoki kamayuvchi)

full = range(10, 22)

print("Oddiy reindex (NaN):\n", df.reindex(index=full)["Aholi soni"].tolist())
print("method='nearest':\n", df.reindex(index=full, method="nearest")["Aholi soni"].tolist())
print("method='ffill':\n", df.reindex(index=full, method="ffill")["Aholi soni"].tolist(), "\n")

# 5. Ustunlarni qayta tanlash ('Yil' ustuni tushib qoladi)

df2 = df.reindex(columns=["Aholi soni", "Temp", "Zichlik"])
print(df2.sample(4, random_state=0), "\n")

# 6. reindex va loc farqi: yo'q label bo'lsa

cols = ["Aholi soni", "Temp", "Zichlik"]
print("loc (mavjud labellar):\n", df.loc[[10, 15, 18, 20], cols], "\n")

print("reindex (yo'q label 12 -> NaN):\n", df.reindex([10, 12]), "\n")

try:
    df.loc[[10, 12]]
except KeyError as err:
    print("loc (yo'q label 12 -> KeyError):", err)