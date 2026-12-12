"""
Pandas: arifmetik amallar va ma'lumotlarni moslashtirish (data alignment)
=========================================================================

Asosiy g'oya: pandas +, -, *, / ni joyi bo'yicha emas, LABEL (nom) bo'yicha
bajaradi. Ikkala tomonda bor label'lar hisoblanadi, birida yo'q bo'lsa NaN.

Metodlar: add, sub, mul, div  (r bilan boshlanadigani operandlarni almashtiradi:
          a.rsub(b) = b - a,  a.rdiv(b) = b / a)
fill_value: bir tomonda yo'q katakni hisoblashdan OLDIN shu qiymat deb oladi.
axis:       Series jadvalning qaysi o'qi bilan moslashishini belgilaydi
            (axis=1 odatiy: ustunlar bilan, axis=0: qatorlar bilan).

SAVOLLAR
--------
1. Ikki filial sotuvini qo'shing. `+` bilan nechta NaN chiqadi? `add` va
   `fill_value=0` bilan umumiy sotuvni toping. Nega 0 to'g'ri?
2. Yanvar va fevral jadvallari: `sub` va `rsub` bilan o'zgarishni toping,
   keyin foiz o'zgarishni hisoblang.
3. Narx va miqdor: jami summani toping. `fill_value=0` bilan nima bo'ladi?
   Hisobotda qaysi variant to'g'ri?
4. Talabalar baholari: har bir bahodan fan bo'yicha sinf o'rtachasini ayiring.
5. Har bir bahodan shu talabaning o'z o'rtachasini ayiring (axis=0).
6. Reja va fakt: nega NaN chiqdi? Sababini toping, tuzating, foizni hisoblang.
"""

import pandas as pd

# ---------------------------------------------------------------
# 1-masala: Series alignment va fill_value
# ---------------------------------------------------------------
fil1 = pd.Series({"olma": 120, "anor": 80, "uzum": 60})
fil2 = pd.Series({"olma": 100, "anor": 90, "qovun": 70})

print("1-masala")
print(fil1 + fil2)                    # uzum va qovun: NaN (faqat bittasida bor)
jami = fil1.add(fil2, fill_value=0)
print(jami)                           # olma 220, anor 170, uzum 60, qovun 70
# fill_value=0 to'g'ri: filialda mahsulot sotilmagan bo'lsa, sotuv haqiqatan 0.


# ---------------------------------------------------------------
# 2-masala: sub, rsub va foiz o'zgarish
# ---------------------------------------------------------------
yanvar = pd.DataFrame({"sotuv": [500, 300, 200], "xarajat": [300, 250, 100]},
                      index=["A", "B", "C"])
fevral = pd.DataFrame({"sotuv": [550, 280, 260], "xarajat": [320, 240, 90]},
                      index=["A", "B", "C"])

print("\n2-masala")
ayrima = fevral.sub(yanvar)           # fevral - yanvar
ayrima_r = yanvar.rsub(fevral)        # xuddi shu: rsub operandlarni almashtiradi
print(ayrima.equals(ayrima_r))        # True

# foiz = (yangi - eski) / eski * 100  -> bo'luvchi doim ESKI (boshlang'ich) qiymat
foiz = ayrima.div(yanvar) * 100
print(foiz.round(1))                  # A sotuv 10.0, B sotuv -6.7, C sotuv 30.0


# ---------------------------------------------------------------
# 3-masala: fill_value tuzog'i (noma'lum != nol)
# ---------------------------------------------------------------
narx = pd.Series([10, 20, 30], index=["olma", "anor", "uzum"])
miqdor = pd.Series([5, 4, 2, 7], index=["olma", "anor", "uzum", "qovun"])

print("\n3-masala")
print(narx * miqdor)                  # qovun: NaN (narxi noma'lum)
print(narx.mul(miqdor, fill_value=0)) # qovun: 0 -> yolg'on (0 so'mga sotilmagan)

# Eng yaxshi usul: noma'lumni yashirmaslik, bor qiymatni alohida ustunda ko'rsatish
hisobot = pd.DataFrame({"narx": narx, "miqdor": miqdor})
hisobot["jami"] = hisobot["narx"] * hisobot["miqdor"]
print(hisobot)                        # qovun: miqdor 7, narx va jami NaN
print(hisobot[hisobot["narx"].isna()])  # narxi yo'q mahsulotlar


# ---------------------------------------------------------------
# 4-masala: DataFrame - Series (ustunlar bo'yicha)
# ---------------------------------------------------------------
baho = pd.DataFrame({"mat": [80, 60, 90], "fizika": [70, 50, 85], "kimyo": [75, 65, 95]},
                    index=["Ali", "Vali", "Sami"])

print("\n4-masala")
orta = baho.mean()                    # Series, indeksi: fan nomlari (ustunlarga mos)
farq = baho - orta                    # har bir ustundan o'z o'rtachasi
print(f"fan o'rtachalari:\n{orta.round(1)}")
print(f"farqi:\n{farq.round(1)}")


# ---------------------------------------------------------------
# 5-masala: DataFrame - Series (qatorlar bo'yicha, axis=0)
# ---------------------------------------------------------------
print("\n5-masala")
talaba_orta = baho.mean(axis=1)       # Series, indeksi: talaba ismlari (qatorlarga mos)

# axis siz: Series label'lari ustun nomlari bilan moslashmoqchi bo'ladi -> hamma NaN
xato = baho.sub(talaba_orta)
print(xato.shape)                     # (3, 6): 6 ustun, hammasi NaN

farq_talaba = baho.sub(talaba_orta, axis=0)   # qator indeksi bo'yicha moslashtirish
print(farq_talaba.round(1))
print(farq_talaba.sum(axis=1).round(1))       # har qatorda yig'indi 0 (-0.0 ham 0 demak)


# ---------------------------------------------------------------
# 6-masala: label xatosi (katta-kichik harf)
# ---------------------------------------------------------------
reja = pd.Series({"Toshkent": 100, "Samarqand": 80, "Buxoro": 60})
fakt = pd.Series({"toshkent": 95, "Samarqand": 85, "Buxoro": 65})

print("\n6-masala")
print(fakt - reja)                    # Toshkent va toshkent: NaN (4 ta label)

# Sababni topish: qaysi label'lar mos kelmayapti?
print(reja.index.difference(fakt.index))   # ['Toshkent']
print(fakt.index.difference(reja.index))   # ['toshkent']

fakt_t = fakt.rename(index={"toshkent": "Toshkent"})
print(fakt_t - reja)                  # Toshkent -5, Samarqand 5, Buxoro 5 (butun sonlar)
print(fakt_t / reja * 100)            # 95.0, 106.25, 108.33
# Ikkala indeks bir xil bo'lsa, pandas natijani qayta tartiblamaydi.