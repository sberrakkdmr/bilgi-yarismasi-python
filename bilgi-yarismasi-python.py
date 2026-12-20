sorular = [
    "Türkiye'nin başkenti neresidir?",
    "Bir haftada kaç gün vardır?",
    "Suyun kimyasal formülü nedir?",
    "En büyük gezegen hangisidir?"
]

cevaplar = ["ankara", "7", "h2o", "jüpiter"]

puan = 0

for i in range(len(sorular)):
    cevap = input(sorular[i] + " ").lower()
    if cevap == cevaplar[i]:
        print("Doğru!")
        puan += 1
    else:
        print("Yanlış! Doğru cevap:", cevaplar[i])

print("\nPuanın:", puan, "/", len(sorular))