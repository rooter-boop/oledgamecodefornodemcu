
import time
import gc
import oled
import trprint

from machine import Pin, SoftI2C
import ssd1306
import json
import urandom


gc.collect()

d = ssd1306.SSD1306_I2C(
    128, 64,
    SoftI2C(scl=Pin(12), sda=Pin(14))
)

tus = Pin(0, Pin.IN, Pin.PULL_UP)

ayar = {"r": 0, "o": False, "k": 0, "m": 0}

try:
    with open("ayar.json") as f:
        ayar.update(json.load(f))
except:
    pass

ayar["m"] = 1 if ayar["m"] >= 1 else 0
ayar["k"] = max(0, min(2, ayar["k"]))

def yaz(yazi, x, y):
    trprint.text(d, yazi, x, y)

def kaydet():
    try:
        with open("ayar.json", "w") as f:
            json.dump(ayar, f)
    except:
        pass
    gc.collect()


# KARAKTER KONUMU
KAR_X = 14
KAR_Y = 2


def ciz_kar(x, y):
    if ayar["k"] == 0:
        d.fill_rect(x, y, 10, 12, 1)
        d.pixel(x+7, y+3, 0)
        d.pixel(x+3, y+7, 0)
        d.pixel(x+6, y+9, 0)

    elif ayar["k"] == 1:
        d.fill_rect(x+3, y, 7, 5, 1)
        d.pixel(x+7, y+1, 0)
        d.fill_rect(x+1, y+5, 6, 5, 1)
        d.fill_rect(x, y+6, 2, 3, 1)
        d.fill_rect(x+2, y+10, 2, 2, 1)
        d.fill_rect(x+5, y+10, 2, 2, 1)

    else:
        d.fill_rect(x, y, 10, 10, 1)
        d.pixel(x+3, y+4, 0)
        d.pixel(x+7, y+4, 0)
        d.pixel(x+2, y+10, 1)
        d.pixel(x+5, y+10, 1)
        d.pixel(x+8, y+10, 1)


def cubuk(sure, hedef):
    d.fill_rect(2, 61, 124, 3, 0)
    uzunluk = min(124, int(sure * 124 / hedef))

    if uzunluk > 0:
        d.fill_rect(2, 61, uzunluk, 3, 1)


def tus_oku():
    while tus.value():
        time.sleep(0.01)

    baslangic = time.ticks_ms()

    while not tus.value():
        sure = time.ticks_diff(time.ticks_ms(), baslangic)
        cubuk(sure, 1000)
        d.show()
        time.sleep(0.02)

    sure = time.ticks_diff(time.ticks_ms(), baslangic)
    d.fill_rect(0, 61, 128, 3, 0)
    d.show()

    return sure >= 1000


def menu(baslik, secenekler, secili, alt=""):
    d.fill(0)
    yaz(baslik, 4, 0)
    d.hline(0, 9, 128, 1)

    for i in range(len(secenekler)):
        if secenekler[i]:
            yy = 12 + i * 10
            yaz((">" if secili == i else " ") + secenekler[i], 2, yy)

    if alt:
        yaz(alt, 0, 50)

    d.show()


def ayarlar():
    k_ad = ("Patates", "Dinozor", "Hayalet")
    s = 0

    while True:
        menu(
            "AYARLAR",
            [
                "Mod: " + ("JUMPER" if ayar["m"] == 0 else "UZAY SAVASI"),
                "Otomatik / Rekor >",
                "Karakter: " + k_ad[ayar["k"]],
                "Sifirla / Cikis >"
            ],
            s,
            "Kisa: Gez Uzun: Sec"
        )

        if not tus_oku():
            s = (s + 1) % 4

        elif s == 0:
            ayar["m"] = 1 - ayar["m"]
            kaydet()

        elif s == 1:
            a = 0

            while True:
                menu(
                    "OTOMATIK VE REKOR",
                    [
                        "Otomatik: " + ("ACIK" if ayar["o"] else "KAPALI"),
                        "Rekoru 10 Artir",
                        "Rekoru 999999 Yap",
                        "< Geri Don"
                    ],
                    a,
                    "Kisa: Gez Uzun: Sec"
                )

                if not tus_oku():
                    a = (a + 1) % 4
                elif a == 0:
                    ayar["o"] = not ayar["o"]
                    kaydet()
                elif a == 1:
                    ayar["r"] += 10
                    kaydet()
                elif a == 2:
                    ayar["r"] = 999999
                    kaydet()
                else:
                    break

        elif s == 2:
            ayar["k"] = (ayar["k"] + 1) % 3
            kaydet()

        else:
            t = 0

            while True:
                menu(
                    "CIKIS VE SIFIRLAMA",
                    [
                        "Fabrika Ayarlarina Don",
                        "Oyuna Don",
                        "ÇIK",
                        ""
                    ],
                    t,
                    "Kisa: Gez Uzun: Sec"
                )

                if not tus_oku():
                    t = (t + 1) % 3

                elif t == 0:
                    e = 0

                    while True:
                        menu(
                            "EMIN MISIN?",
                            [
                                "Hayir, Iptal Et",
                                "Evet, Sifirla",
                                "",
                                ""
                            ],
                            e,
                            "Kisa: Gez Uzun: Onay"
                        )

                        if not tus_oku():
                            e = (e + 1) % 2
                        else:
                            if e == 1:
                                ayar["r"] = 0
                                ayar["o"] = False
                                ayar["k"] = 0
                                ayar["m"] = 0
                                kaydet()

                                d.fill(0)
                                yaz("SIFIRLANDI!", 20, 28)
                                d.show()
                                time.sleep(0.9)
                            break

                elif t == 1:
                    return

                else:
                    oled.temizle()
                    raise SystemExit


# OYUN DEGISKENLERI
y = 42.0
vy = 0.0
ex = 128.0
ey = 14
skor = 0
durum = 0
hak = 2

mx = 0.0
my = 0
m_akt = False
yon = 1
e_tus = False
son_z = time.ticks_ms()


def baslat():
    global y, vy, ex, ey, skor, durum
    global hak, e_tus, son_z, m_akt, yon

    y = 42.0 if ayar["m"] == 0 else 30.0
    vy = 0.0
    hak = 2
    ex = 135.0
    skor = 0
    durum = 1
    e_tus = False
    m_akt = False
    yon = 1
    ey = 14 if ayar["m"] == 0 else 28
    son_z = time.ticks_ms()


kaydet()


while True:

    if durum != 1:
        d.fill(0)

        if durum == 0:
            yaz("HW-PATATO", 28, 6)
            yaz("JUMPER" if ayar["m"] == 0 else "UZAY SAVASI", 30, 17)
            ciz_kar(59, 27)
            yaz("REKOR: " + str(ayar["r"]), 24, 38)

        else:
            yaz("OYUN BITTI!", 20, 8)
            yaz("Skor: " + str(skor), 8, 24)
            yaz("Rekor: " + str(ayar["r"]), 8, 35)

        yaz("Ayarlar: 3SN Bas", 0, 44)
        yaz("Baslat: 5SN Bas", 0, 52)
        d.show()

        if not tus.value():
            t0 = time.ticks_ms()
            ayar_acildi = False
            ters = False
            son_ters = t0

            while not tus.value():
                su = time.ticks_diff(time.ticks_ms(), t0)
                cubuk(su, 5000)
                d.show()

                if su >= 3000 and su < 5000:
                    if time.ticks_diff(time.ticks_ms(), son_ters) >= 180:
                        ters = not ters
                        d.invert(1 if ters else 0)
                        son_ters = time.ticks_ms()

                    ayar_acildi = True

                if su >= 5000:
                    while not tus.value():
                        time.sleep(0.01)

                    d.invert(0)
                    baslat()
                    break

                time.sleep(0.02)

            else:
                d.invert(0)

                if ayar_acildi:
                    ayarlar()

        gc.collect()
        continue

    simdi = time.ticks_ms()
    dt = min(0.08, time.ticks_diff(simdi, son_z) / 1000.0)
    son_z = simdi

    s_tus = not tus.value()
    yeni = s_tus and not e_tus
    e_tus = s_tus

    d.fill(0)

    if ayar["m"] == 0:

        if (yeni or (ayar["o"] and hak == 2 and 18 < ex <= 42)) and hak > 0:
            vy = -205.0
            hak -= 1

        y += vy * dt + 206.0 * dt * dt
        vy += 412.0 * dt

        if y >= 42.0:
            y, vy, hak = 42.0, 0.0, 2

        ex -= 68.0 * dt

        if ex < -8:
            ex = 128.0 + urandom.getrandbits(5)
            ey = 10 + urandom.getrandbits(3)
            skor += 1

            if skor > ayar["r"]:
                ayar["r"] = skor
                kaydet()

        ix = int(ex)

        kar_y = int(y) + KAR_Y

        if (
            KAR_X + 10 > ix and
            KAR_X < ix + 8 and
            kar_y + 12 > 54 - ey
        ):
            durum = 2
            continue

        d.hline(0, 54, 128, 1)
        ciz_kar(KAR_X, kar_y)
        d.fill_rect(ix, 54 - ey, 8, ey, 1)

    else:

        if ayar["o"]:
            if abs(y - ey) > 2:
                y += (55.0 if ey > y else -55.0) * dt
            elif not m_akt:
                m_akt = True
                mx = KAR_X + 11
                my = int(y) + KAR_Y + 4

        else:
            if yeni:
                yon = -yon

                if not m_akt:
                    m_akt = True
                    mx = KAR_X + 11
                    my = int(y) + KAR_Y + 4

            y += yon * 48.0 * dt

            if y <= 11.0:
                y, yon = 11.0, 1
            elif y >= 52.0:
                y, yon = 52.0, -1

        if m_akt:
            mx += 170.0 * dt

            if mx > 128:
                m_akt = False
            else:
                d.fill_rect(int(mx), my, 5, 2, 1)

        ex -= 56.0 * dt
        ix = int(ex)

        if (m_akt and mx + 5 >= ix and abs(my - (ey + 4)) <= 6) or ex < -10:
            if ex >= -10:
                m_akt = False

            ex = 128.0
            ey = 13 + urandom.getrandbits(5)
            skor += 1

            if skor > ayar["r"]:
                ayar["r"] = skor
                kaydet()

        kar_y = int(y) + KAR_Y

        if (
            KAR_X + 10 > ix and
            KAR_X < ix + 9 and
            abs(kar_y - ey) < 9
        ):
            durum = 2
            continue

        d.pixel((ix * 2) % 128, 18, 1)
        d.pixel((ix + 45) % 128, 46, 1)

        ciz_kar(KAR_X, kar_y)
        d.fill_rect(ix + 2, ey, 7, 8, 1)
        d.fill_rect(ix, ey + 3, 2, 2, 1)
        d.pixel(ix + 4, ey + 3, 0)

    yaz("SKOR:" + str(skor), 0, 0)

    if ayar["o"]:
        yaz("OTO", 54, 0)

    yaz("R:" + str(ayar["r"]), 76, 0)

    d.show()
    gc.collect()

