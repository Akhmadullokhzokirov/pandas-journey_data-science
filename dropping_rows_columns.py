"""
Pandas: qatorlar va ustunlarni tashlab yuborish (drop).

Mavzu: df.drop() yordamida label bo'yicha qator va ustunlarni o'chirish,
axis / index / columns parametrlari, yo'q label uchun errors='ignore'.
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
print("Asl df:\n", df, "\n")

# 2. Qatorlarni tashlash (drop label bo'yicha ishlaydi;
#    bu yerda index 0, 1, 2, ... bo'lgani uchun label = pozitsiya)

df1 = df.drop(0)  # bitta qator
print("df.drop(0):\n", df1, "\n")

df2 = df.drop([0, 1, 2, 3])  # bir nechta qator
print("df.drop([0, 1, 2, 3]):\n", df2, "\n")

# index= parametri bilan yozish ham mumkin (aniqroq o'qiladi)
print("index= bilan bir xilmi?", df.drop(index=[0, 1, 2, 3]).equals(df2), "\n")

# 3. Ustunlarni tashlash (axis=1 yoki axis='columns')

df3 = df.drop("Yil", axis="columns")
print("df.drop('Yil', axis='columns'):\n", df3, "\n")

# Quyidagilar ham xuddi shu natijani beradi
print("axis=1 bilan bir xilmi?", df.drop("Yil", axis=1).equals(df3))
print("columns= bilan bir xilmi?", df.drop(columns="Yil").equals(df3), "\n")

# Bir nechta ustunni birdan tashlash
df4 = df.drop(columns=["Yil", "Temp"])
print("df.drop(columns=['Yil', 'Temp']):\n", df4, "\n")

# 4. drop() yangi DataFrame qaytaradi, asl df o'zgarmaydi

print("Asl df shakli o'zgarmadi:", df.shape, "\n")

# 5. Yo'q label berilsa

try:
    df.drop(100)
except KeyError as err:
    print("df.drop(100) ->", type(err).__name__, err)

print("errors='ignore' bilan shakl:", df.drop(100, errors="ignore").shape)