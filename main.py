class Avtomobil:
    def __init__(self, marka, model, yil, rang):
        # Obyekt xususiyatlari (atributlari)
        self.marka = marka
        self.model = model
        self.yil = yil
        self.rang = rang
        self.tezlik = 0

    def tezlik_oshir(self, miqdor):
        self.tezlik += miqdor
        print(f"{self.marka} {self.model} tezligi {self.tezlik} km/soat ga oshdi.")

    def malumot(self):
        print(
            f"Avtomobil: {self.marka} {self.model}, "
            f"Yili: {self.yil}, Rangi: {self.rang}, "
            f"Joriy tezlik: {self.tezlik} km/soat"
        )


# Klassdan obyekt olish (namuna yaratish)
mashina1 = Avtomobil("Chevrolet", "Cobalt", 2024, "Oq")
mashina2 = Avtomobil("Kia", "K5", 2025, "Qora")

# Obyektlarni ishlatish
mashina1.malumot()
mashina1.tezlik_oshir(40)
mashina1.tezlik_oshir(20)

print("---")

mashina2.malumot()
mashina2.tezlik_oshir(60)
