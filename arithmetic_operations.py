"""
Pandas: arifmetik amallar va label bo'yicha moslash (alignment).

Mavzu: Series va DataFrame ustida +, -, *, / amallari, mos kelmagan
labellar uchun NaN, add/sub/div metodlari va fill_value, teskari amallar
(rsub, rdiv), DataFrame va Series o'rtasidagi amallar (broadcasting).
"""

import numpy as np
import pandas as pd

# 1. Series: amal index (label) bo'yicha moslanadi

s1 = pd.Series([7.3, -2.5, 3.4, 1.5], index=["a", "c", "d", "e"])
s2 = pd.Series([-2.1, 3.6, -1.5, 4, 3.1], index=["a", "c", "e", "f", "g"])

print("s1 + s2:\n", s1 + s2, "\n")
# Faqat ikkalasida bor labellar hisoblanadi (a, c, e); d, f, g -> NaN.
# Diqqat: e uchun 1.5 + (-1.5) = 0.0 (NaN emas, haqiqiy nol).

# 2. DataFrame: qator va ustunlar bo'yicha moslash

df1 = pd.DataFrame(
    np.arange(9.0).reshape(3, 3),
    columns=list("bcd"),
    index=["olma", "anor", "uzum"],
)
df2 = pd.DataFrame(
    np.arange(12.0).reshape(4, 3),
    columns=list("abc"),
    index=["olma", "anor", "qovun", "anjir"],
)

print("df1:\n", df1, "\n")
print("df2:\n", df2, "\n")

# Natijada qator va ustunlar birlashmasi chiqadi; ortiqchalari NaN
print("df1 + df2:\n", df1 + df2, "\n")

# 3. Metodlar va fill_value: yo'q qiymat 0 deb olinadi

print("df1.add(df2, fill_value=0):\n", df1.add(df2, fill_value=0), "\n")
# Ikkalasida ham yo'q katak (masalan: uzum, a) baribir NaN qoladi

print("df2.sub(df1, fill_value=0):\n", df2.sub(df1, fill_value=0), "\n")

# r- metodlari teskari tartibda hisoblaydi: df1.rsub(df2) = df2 - df1
same = df1.rsub(df2, fill_value=0).equals(df2.sub(df1, fill_value=0))
print("rsub == teskari sub:", same, "\n")

# Bo'lish: 0 ga bo'lish -> inf, 0 / 0 -> NaN
print("df2.div(df1, fill_value=0):\n", df2.div(df1, fill_value=0), "\n")
print("df2.rdiv(df1, fill_value=0):\n", df2.rdiv(df1, fill_value=0), "\n")  # df1 / df2

# 4. DataFrame va Series: Series index i ustun nomlariga moslanadi

df = pd.DataFrame(
    np.arange(1, 13.0).reshape(3, 4),
    index=list("abc"),
    columns=["olma", "anor", "qovun", "anjir"],
)
print("df:\n", df, "\n")

obj_full = pd.Series([1, 1, 2, 2], index=df.columns)
print("df + obj_full:\n", df + obj_full, "\n")  # har bir ustunga o'z qiymati qo'shiladi

# Series da ba'zi labellar yo'q/ortiqcha bo'lsa, ustunlar birlashmasi va NaN chiqadi
obj_part = pd.Series([2, 3, 1], index=["olma", "uzum", "qovun"])
print("df.sub(obj_part):\n", df.sub(obj_part), "\n")

# Skalyar: har bir katakka qo'llanadi
print("df + obj_part['olma']:\n", df + obj_part["olma"], "\n")

# Qatorlar bo'yicha moslash uchun axis='index'
row_values = pd.Series([1, 2, 3], index=list("abc"))
print("df.sub(row_values, axis='index'):\n", df.sub(row_values, axis="index"))