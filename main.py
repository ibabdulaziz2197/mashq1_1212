# 1
harorat = float(input("Haroratni kiriting (C): "))

if harorat > 30:
    print("Juda issiq uyda qoling")
elif 20 <= harorat <= 30:
    print("Havo yaxshi sayr qiling")
elif 10 <= harorat < 20:
    print("Havo salqin ko‘ylagi kiying")
else:
    print("Juda sovuq ehtiyot bo‘ling")

# 2
taom = input("Taom turini kiriting: ")

if taom == "pizza":
    print("Narxi: 50 ming som")
elif taom == "burger":
    print("Narxi: 30 ming som")
elif taom == "salat":
    print("Narxi: 20 ming som")
else:
    print("Bizda bunday taom yoq")


# 3
yosh = int(input("Yoshingizni kiriting: "))

if yosh < 18:
    print("Sizga 50% chegirma bor")
elif 18 <= yosh <= 60:
    print("Chegirma yoq to‘liq narx 100 ming")
else:
    print("Keksalarga 30% chegirma bor")
