"""
Pandas: DataFrame'dan element tanlash
=====================================

Ma'lumot: Markaziy Osiyo davlatlari aholisi (mln), 2015-2020 yillar.

SAVOLLAR
--------
1. `Uzbekistan` va `Kazahstan` ustunlarini DataFrame ko'rinishida oling,
   turini tekshiring. Keyin shu ikki ustunni numpy massivga aylantirib,
   `.shape` ini chiqaring.
2. `Uzbekistan` ustunini avval Series, keyin DataFrame ko'rinishida oling.
   Ikkalasida `type()` va `.shape` ni chiqaring, farqini izohlang.
3. Jadvalning birinchi 3 qatorini va oxirgi 2 qatorini slice bilan oling.
   Qaysi yillar chiqqanini yozing.
4. `df > 10` mask'ini oling. Har bir davlatda nechta yil aholi 10 mln dan
   katta ekanini `.sum()` bilan hisoblang. `df[df > 10]` da nega `NaN`
   paydo bo'lishini tushuntiring.
5. Qaysi yillarda `Uzbekistan` 32 dan katta VA `Kazahstan` 18.5 dan katta
   bo'lgan? Natijada faqat shu ikki ustunni ko'rsating.
6. O'zbekiston aholisi Tojikistonnikidan necha marta ko'pligini yillar
   bo'yicha hisoblab, jadval nusxasiga `Nisbat` ustuni sifatida qo'shing.
   Asl jadval o'zgarmasligi kerak.
"""

import pandas as pd

uz_data = {2020: 33.5, 2019: 32.9, 2018: 32.5, 2017: 31.9, 2016: 31.4, 2015: 30.9}
kz_data = {2020: 18.8, 2019: 18.5, 2018: 18.3, 2017: 18.1, 2016: 17.8, 2015: 17.5}
tj_data = {2020: 9.5, 2019: 9.3, 2018: 9.1, 2017: 8.9, 2016: 8.7, 2015: 8.5}
kg_data = {2020: 6.5, 2019: 6.4, 2018: 6.3, 2017: 6.2, 2016: 6.1, 2015: 6.0}
tr_data = {2020: 6.0, 2019: 5.9, 2018: 5.9, 2017: 5.8, 2016: 5.6, 2015: 5.5}

df = pd.DataFrame({
    "Uzbekistan": uz_data,
    "Kazahstan": kz_data,
    "Tajikistan": tj_data,
    "Kirgizistan": kg_data,
    "Turkmenistan": tr_data,
})
print(df)


# ---------------------------------------------------------------
# 1-masala: bir nechta ustun -> DataFrame -> numpy massiv
# ---------------------------------------------------------------
uzkz_df = df[["Uzbekistan", "Kazahstan"]]   # ro'yxat uzatildi -> DataFrame
uzkz_arr = uzkz_df.to_numpy()               # ustun/yil nomlarisiz, faqat sonlar

print("\n1-masala")
print(type(uzkz_df))    # DataFrame
print(type(uzkz_arr))   # numpy.ndarray
print(uzkz_arr.shape)   # (6, 2) -> 6 qator (yil), 2 ustun (davlat)


# ---------------------------------------------------------------
# 2-masala: Series va DataFrame farqi
# ---------------------------------------------------------------
uz_s = df["Uzbekistan"]       # bitta []  -> Series
uz_df = df[["Uzbekistan"]]    # [[ ]]     -> DataFrame

print("\n2-masala")
print(type(uz_s), uz_s.shape)    # Series,    (6,)   1 o'lchovli
print(type(uz_df), uz_df.shape)  # DataFrame, (6, 1) 2 o'lchovli
# Ko'p modellar kirish (X) uchun 2 o'lchovli (n, 1) shaklni kutadi.


# ---------------------------------------------------------------
# 3-masala: slice bilan qatorlarni kesish
# ---------------------------------------------------------------
birinchi3 = df[:3]     # pozitsiya 0, 1, 2 -> 2020, 2019, 2018
oxirgi2 = df[-2:]      # oxirgi 2 qator    -> 2016, 2015

print("\n3-masala")
print(birinchi3)
print(oxirgi2)
# Slice'ning oxiri kirmaydi. [-2:] jadval uzunligidan mustaqil.


# ---------------------------------------------------------------
# 4-masala: mask va sanash
# ---------------------------------------------------------------
mask_10 = df > 10             # har bir katak uchun True/False

print("\n4-masala")
print(mask_10.sum())          # ustun bo'yicha True lar soni (True = 1)
# Uzbekistan 6, Kazahstan 6, qolgan uchtasi 0

print(df[df > 10])
# Shakl o'zgarmaydi: shartdan o'tmagan KATAKLAR NaN bo'ladi
# (Tajikistan, Kirgizistan, Turkmenistan hamma yili 10 dan kichik).
# Qatorni tashlab yuboradigan filtr: df[df["Uzbekistan"] > 32]


# ---------------------------------------------------------------
# 5-masala: ikki shartli filtr
# ---------------------------------------------------------------
# Avval har bir shart alohida mask, keyin & bilan birlashtiramiz,
# filtr oxirida bir marta qo'llanadi.
uz_mask = df["Uzbekistan"] > 32
kz_mask = df["Kazahstan"] > 18.5
mask = uz_mask & kz_mask
natija = df[mask][["Uzbekistan", "Kazahstan"]]

print("\n5-masala")
print(natija)           # faqat 2020 (2019 da Kazahstan aynan 18.5, ">" kiritmaydi)


# ---------------------------------------------------------------
# 6-masala: nusxaga yangi ustun qo'shish
# ---------------------------------------------------------------
df_nusxa = df.copy()    # asl df o'zgarmasligi uchun
df_nusxa["Nisbat"] = df_nusxa["Uzbekistan"] / df_nusxa["Tajikistan"]

print("\n6-masala")
print(df_nusxa[["Uzbekistan", "Tajikistan", "Nisbat"]])
print(df.columns)       # asl df da "Nisbat" yo'q
# Nisbat 2015 da 3.64, 2020 da 3.53: Tojikiston nisbatan tezroq o'sgan.