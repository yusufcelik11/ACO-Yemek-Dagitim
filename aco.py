import numpy as np

def aco(mesafe, karinca_sayisi=30, iterasyon=100,
        alfa=1, beta=3, buharlasma=0.5):

    n = len(mesafe)
    feromon = np.ones((n, n))
    sezgisel = 1 / np.maximum(mesafe, 0.000001)

    en_iyi_rota = None
    en_iyi_mesafe = float("inf")
    gecmis = []

    for i in range(iterasyon):
        rotalar = []
        uzunluklar = []

        for k in range(karinca_sayisi):
            rota = [0]
            kalan = list(range(1, n))

            while kalan:
                mevcut = rota[-1]

                p = (
                    feromon[mevcut, kalan] ** alfa
                    * sezgisel[mevcut, kalan] ** beta
                )

                p = p / p.sum()

                secim = np.random.choice(kalan, p=p)

                rota.append(secim)
                kalan.remove(secim)

            rota.append(0)

            toplam = sum(
                mesafe[a, b]
                for a, b in zip(rota[:-1], rota[1:])
            )

            rotalar.append(rota)
            uzunluklar.append(toplam)

            if toplam < en_iyi_mesafe:
                en_iyi_mesafe = toplam
                en_iyi_rota = rota.copy()

        feromon *= 1 - buharlasma

        for rota, uzunluk in zip(rotalar, uzunluklar):
            for a, b in zip(rota[:-1], rota[1:]):
                feromon[a, b] += 1 / max(uzunluk, 0.000001)

        gecmis.append(en_iyi_mesafe)

    return en_iyi_rota, en_iyi_mesafe, gecmis
