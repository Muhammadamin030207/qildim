# 1. Ro‘yxatdagi sonlarning yig‘indisini hisoblovchi funksiya yozing.
def yigindi(sonlar):
    s = 0
    for i in sonlar:
        s += i
    return s
print("Yigindi:", yigindi([1, 2, 3, 4]))

print("_" * 30)

# 2. Matn uzunligini qaytaruvchi funksiya yozing.
def matn_uzunligi(matn):
    return len(matn)
print("Matn uzunligi:", matn_uzunligi("Salom dunyo"))

print("_" * 30)

# 3. Berilgan sonning faktorialini hisoblovchi funksiya yozing.
def l(s):
    son = 1
    for i in range(1, s + 1):
        son *= i
    return son
print("Faktorial:", l(3))

print("_" * 30)

# 4. N ta Fibonacci sonini hosil qilib qaytaruvchi funksiya yozing.
def f(N):
    a1, a2 = 0, 1
    natija = []
    for _ in range(N):
        natija.append(a1)
        a1, a2 = a2, a1 + a2
    return natija
print("Fibonacci:", f(6))

print("_" * 30)

# 5. Berilgan ro‘yxatdan faqat juft sonlarni qaytaruvchi funksiya yozing.
def juft_sonlar(sonlar):
    natija = []
    for i in sonlar:
        if i % 2 == 0:
            natija.append(i)
    return natija
print("Juft sonlar:", juft_sonlar([1, 2, 3, 4, 5, 6]))

print("_" * 30)

# 6. So‘z palindrom ekanligini tekshiruvchi funksiya yozing.
def palindrommi(soz):
    soz = soz.lower()
    return soz == soz[::-1]
print("Palindrommi:", palindrommi("radar"))

print("_" * 30)

# 7. Sonni berilgan darajaga oshiruvchi funksiya yozing.
def daraja(son, d):
    return son ** d
print("Daraja:", daraja(2, 3))

print("_" * 30)

# 8.  Ismlar ro‘yxatini bosh harfi katta qilib qaytaruvchi funksiya yozing.
def bosh_harfli_ismlar(ismlar):
    yangi = []
    for i in ismlar:
        yangi.append(i.capitalize())
    return yangi
print("Bosh harfli ismlar:", bosh_harfli_ismlar(["aLi", "valI"]))

print("_" * 30)

# 9. Lug‘atdan eng katta qiymatni qaytaruvchi funksiya yozing.
def eng_katta_qiymat(lugat):
    return max(lugat.values())
print("Eng katta qiymat:", eng_katta_qiymat({"ahmad": 10, "bahrom": 20}))

print("_" * 30)

# 10. Ro‘yxatdagi qiymatlarni faqat bir martadan qaytaruvchi funksiya yozing.
def qiymatlar(royxat):
    yangi = []
    for i in royxat:
        if i not in yangi:
            yangi.append(i)
    return yangi
print("Unikal qiymatlar:", qiymatlar([1, 2, 2, 3, 3, 3]))

print("_" * 30)

# 11. Matndagi so‘zlar sonini hisoblovchi funksiya yozing.
def soz_soni(matn):
    return len(matn.split())
print("Soz soni:", soz_soni("Men maktabda alo bahoga o'qiyman man katta katta progmamis bo'lmoqchiman"))

print("_" * 30)

# 12. Ro‘yxatdagi sonlarning o‘rtacha qiymatini qaytaruvchi funksiya yozing.
def ortacha(sonlar):
    if not sonlar:
        return 0
    jami = sum(sonlar)
    return jami / len(sonlar)
print("Ortacha:", ortacha([1, 2, 3, 4, 5]))

print("_" * 30)

# 13. Ikki matnni birlashtiruvchi funksiya yozing.
def birlashtir(matn1, matn2):
    return matn1 + " " + matn2
print("Birlashtir:", birlashtir("Salom", "dunyo"))

print("_" * 30)

# 14. Ro‘yxatdan faqat musbat sonlarni qaytaruvchi funksiya yozing.
def musbat_sonlar(sonlar):
    yangi = []
    for s in sonlar:
        if s > 0:
            yangi.append(s)
    return yangi
print("Musbat sonlar:", musbat_sonlar([-1, 2, -3, 4]))

print("_" * 30)

# 15. Berilgan sonning barcha raqamlari yig‘indisini hisoblovchi funksiya yozing.
def raqam_yigindi(son):
    son = abs(son)
    yig = 0
    for i in str(son):
        yig += int(i)
    return yig
print("Raqam yigindi:", raqam_yigindi(123))

print("_" * 30)

# 16. Matndagi eng ko‘p uchraydigan harfni aniqlovchi funksiya yozing.
def eng_kop_harf(matn):
    matn = matn.replace(" ", "").lower()
    if not matn:
        return ""
    eng = ""
    max_son = 0
    for h in set(matn):
        soni = matn.count(h)
        if soni > max_son:
            max_son = soni
            eng = h
    return eng
print("Eng kop harf:", eng_kop_harf("hello world"))

print("_" * 30)

# 17. Ikki ro‘yxat kesishmasini qaytaruvchi funksiya yozing.
def kesishma(r1, r2):
    natija = []
    for i in r1:
        if i in r2 and i not in natija:
            natija.append(i)
    return natija
print("Kesishma:", kesishma([1, 2, 3], [2, 3, 4]))

print("_" * 30)

# 18. Son tub ekanligini tekshiruvchi funksiya yozing.

def tub(son):
    
    if son < 2:
       return False
    else:
     for i in range(2, int(son),1):
        if son % i == 0:
            return False
    return True

while True:
    son = int(input("Son kiriting: "))
    if tub(son):
        print("Tub son!")
        break
    else:
        print("Tub son emas!")

print("_" * 30)

# 19. Ro‘yxatni tartiblab, undagi unikal qiymatlarni qaytaruvchi funksiya yozing.
def tartiblangan(royxat):
    royxat.sort()
    yangi = []
    for i in royxat:
        if not yangi or yangi[-1] != i:
            yangi.append(i)
    return yangi
print("Tartiblangan:", tartiblangan([3, 1, 2, 2, 3, 12, 1, 999, 12, 32, 456, 43, 214534, 0]))

print("_" * 30)

# 20. Foydalanuvchidan ism va baholar ro‘yxatini olib, o‘rtacha bahosini hisoblab qaytaruvchi funksiya yozing.
def ortacha_baho(ism, baholar):
    if not baholar:
        return f"{ism}ning o'rtacha bahosi: 0"
    return f"{ism}ning o'rtacha bahosi: {round(sum(baholar) / len(baholar), 2)}"
print(ortacha_baho("Azizbek", [90, 85, 91, 99, 95])) 

print("_" * 30)