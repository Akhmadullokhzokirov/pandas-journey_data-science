"""
Pandas: elementlarni tanlash va filtrlash
=========================================

Mavzu: Series va DataFrame'dan ustun, qator tanlash va shart bo'yicha filtrlash.

SAVOLLAR
--------
1. `maosh` ustunini Series ko'rinishida, `maosh` va `ism` ni DataFrame
   ko'rinishida oling. Ikkalasining turini (type) chiqaring va farqini izohlang.
2. HR menejeri faqat `ism` va `bolim` ustunlarini so'radi. Ularni oling,
   natija DataFrame ekanini tekshiring.
3. Maoshi 800 dan yuqori xodimlarni toping va nechta ekanini chiqaring.
4. IT bo'limida va tajribasi 2 yildan ko'p xodimlarni toping
   (`&` va qavslardan foydalaning). `and` nega ishlamasligini tushuntiring.
5. HR va Sotuv bo'limi xodimlarining faqat `ism` va `maosh` ustunlarini chiqaring
   (`isin` bilan).
6. Tajribasi 5 yildan ko'p xodimlarning maoshini 10% oshirib, `ism` va yangi
   maoshni chiqaring. Asl jadval o'zgarmasligi kerak.
"""

import pandas as pd

xodim = pd.DataFrame({
    "ism":     ["Ali", "Vali", "Sami", "Dilya", "Nodir", "Hamida"],
    "bolim":   ["IT", "HR", "IT", "Sotuv", "IT", "HR"],
    "maosh":   [900, 600, 1100, 700, 800, 650],
    "tajriba": [3, 2, 6, 4, 1, 5],
})


# ---------------------------------------------------------------
# 1-masala: [] va [[]] farqi
# ---------------------------------------------------------------
maosh_s = xodim["maosh"]               # bitta [] -> Series (1 o'lchovli)
maosh_ism_df = xodim[["maosh", "ism"]]  # ichida ro'yxat -> DataFrame (jadval)

print("1-masala")
print(type(maosh_s))        # pandas.core.series.Series
print(type(maosh_ism_df))   # pandas.core.frame.DataFrame
# Xulosa: ro'yxat uzatilsa (bitta ustun bo'lsa ham) natija DataFrame bo'ladi.


# ---------------------------------------------------------------
# 2-masala: bir nechta ustun tanlash
# ---------------------------------------------------------------
ism_bolim = xodim[["ism", "bolim"]]

print("\n2-masala")
print(ism_bolim)
print(type(ism_bolim))      # DataFrame


# ---------------------------------------------------------------
# 3-masala: oddiy filtr
# ---------------------------------------------------------------
# xodim["maosh"] > 800 -> har bir qator uchun True/False (mask)
# xodim[mask]          -> faqat True qatorlar qoladi
yuqori_maosh = xodim[xodim["maosh"] > 800]

print("\n3-masala")
print(yuqori_maosh)
print(len(yuqori_maosh))    # 2 (Nodir 800 -> ">" uni kiritmaydi)


# ---------------------------------------------------------------
# 4-masala: ikki shartli filtr
# ---------------------------------------------------------------
# Har bir shart o'z qavsida, ular & ("va") bilan bog'lanadi.
it_tajribali = xodim[(xodim["bolim"] == "IT") & (xodim["tajriba"] > 2)]

print("\n4-masala")
print(it_tajribali)         # Ali va Sami

# `and` ishlatilsa:
#   xodim[(xodim["bolim"] == "IT") and (xodim["tajriba"] > 2)]
#   ValueError: The truth value of a Series is ambiguous
# Sabab: `and` butun Series'dan bitta True/False kutadi,
#        `&` esa har bir qatorni alohida solishtiradi.
# Qoida: and -> &,  or -> |,  not -> ~


# ---------------------------------------------------------------
# 5-masala: isin bilan filtr + ustun tanlash
# ---------------------------------------------------------------
# isin(["HR", "Sotuv"]) -> bo'limi shu ro'yxatdagilardan biri bo'lsa True
# Birinchi [...] qatorlarni filtrlaydi, ikkinchi [[...]] ustunlarni tanlaydi.
hr_sotuv = xodim[xodim["bolim"].isin(["HR", "Sotuv"])][["ism", "maosh"]]

print("\n5-masala")
print(hr_sotuv)             # Vali, Dilya, Hamida

# Teskarisi (HR va Sotuv bo'lmaganlar): ~ belgisi
# xodim[~xodim["bolim"].isin(["HR", "Sotuv"])]


# ---------------------------------------------------------------
# 6-masala: filtr + hisoblash (asl jadvalni o'zgartirmasdan)
# ---------------------------------------------------------------
# .copy() alohida jadval yaratadi: asl `xodim` o'zgarmaydi va
# SettingWithCopyWarning chiqmaydi.
tajribali = xodim[xodim["tajriba"] > 5][["ism", "maosh"]].copy()
tajribali["yangi_maosh"] = tajribali["maosh"] * 1.1   # 10% oshirish

print("\n6-masala")
print(tajribali)            # Sami: 1100 -> 1210.0
# Jadvalning ichidagi qiymatni shartli o'zgartirish keyingi mavzuda (loc).