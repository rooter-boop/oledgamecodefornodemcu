from machine import Pin, SoftI2C
import ssd1306
import framebuf
import time
import gc

# D6 = Pin(12) -> SCL, D5 = Pin(14) -> SDA
_i2c = SoftI2C(scl=Pin(12), sda=Pin(14))
_ekran = ssd1306.SSD1306_I2C(128, 64, _i2c)

def temizle():
    _ekran.fill(0)
    _ekran.show()

def _aralik_coz(deger):
    if isinstance(deger, str) and "-" in deger:
        parcalar = deger.split("-")
        a, b = int(parcalar[0].strip()), int(parcalar[1].strip())
    elif isinstance(deger, (tuple, list)):
        a, b = int(deger[0]), int(deger[1])
    else:
        a = b = int(deger)
    return (a, b) if a <= b else (b, a)

def cizgi(satir_y, baslangic_x, bitis_x=None):
    y1, y2 = _aralik_coz(satir_y)
    
    if bitis_x is None:
        x1, x2 = _aralik_coz(baslangic_x)
    else:
        x1, _ = _aralik_coz(baslangic_x)
        _, x2 = _aralik_coz(bitis_x)
        if x1 > x2:
            x1, x2 = x2, x1

    genislik = x2 - x1 + 1
    yukseklik = y2 - y1 + 1
    
    _ekran.fill_rect(x1, y1, genislik, yukseklik, 1)
    _ekran.show()

def _olcekli_ciz(metin, x, y, boyut):
    genislik = len(metin) * 8
    tampon = bytearray(genislik)
    fb = framebuf.FrameBuffer(tampon, genislik, 8, framebuf.MONO_VLSB)
    fb.text(metin, 0, 0, 1)
    
    for px in range(genislik):
        ciz_x = x + px * boyut
        if ciz_x + boyut <= 0 or ciz_x >= 128:
            continue
        for py in range(8):
            if fb.pixel(px, py):
                _ekran.fill_rect(ciz_x, y + py * boyut, boyut, boyut, 1)
    gc.collect()

def yaz(metin, boyut=1, x=0, y=0, temizle_once=True):
    if temizle_once:
        _ekran.fill(0)
    if boyut <= 1:
        _ekran.text(str(metin), x, y, 1)
    else:
        _olcekli_ciz(str(metin), x, y, boyut)
    _ekran.show()

def kayayaz(metin, kaymahizi=0.02, boyut=1, y=24):
    metin = str(metin)
    if not metin:
        return
        
    ham_genislik = len(metin) * 8
    toplam_genislik = ham_genislik * boyut
    
    tampon = bytearray(ham_genislik)
    fb = framebuf.FrameBuffer(tampon, ham_genislik, 8, framebuf.MONO_VLSB)
    fb.text(metin, 0, 0, 1)
    
    noktalar = []
    for px in range(ham_genislik):
        for py in range(8):
            if fb.pixel(px, py):
                noktalar.append((px * boyut, py * boyut))
    gc.collect()

    adim = max(2, boyut)
    for x in range(128, -toplam_genislik, -adim):
        _ekran.fill(0)
        for dx, dy in noktalar:
            cx = x + dx
            if -boyut < cx < 128:
                if boyut == 1:
                    _ekran.pixel(cx, y + dy, 1)
                else:
                    _ekran.fill_rect(cx, y + dy, boyut, boyut, 1)
        _ekran.show()
        if kaymahizi > 0:
            time.sleep(kaymahizi)

def buyukortaharf(harf):
    metin = str(harf)
    if not metin:
        return
    tek_harf = metin[0]
    
    _ekran.fill(0)
    _olcekli_ciz(tek_harf, 32, 0, 8)
    _ekran.show()

def icubuk(baslangic_x, bitis_x, hiz=3, kalinlik=10, y=None, temizle_once=True):
    """
    baslangic_x: Soldan baslangic pikseli (0-127)
    bitis_x: Soldan bitis pikseli (0-127)
    hiz: Cubugun tamamen dolmasi icin gececek toplam sure (saniye)
    kalinlik: Cubugun dikey yuksekligi (piksel)
    """
    if baslangic_x > bitis_x:
        baslangic_x, bitis_x = bitis_x, baslangic_x
        
    toplam_genislik = bitis_x - baslangic_x + 1
    if y is None:
        y = max(0, (64 - kalinlik) // 2)  # Dikeyde tam ortaya hizalar

    if temizle_once:
        _ekran.fill(0)

    # Dis cerceveyi ciz
    _ekran.rect(baslangic_x, y, toplam_genislik, kalinlik, 1)
    _ekran.show()

    if hiz <= 0:
        _ekran.fill_rect(baslangic_x, y, toplam_genislik, kalinlik, 1)
        _ekran.show()
        return

    baslangic_ms = time.ticks_ms()
    toplam_ms = int(hiz * 1000)

    while True:
        gecen_ms = time.ticks_diff(time.ticks_ms(), baslangic_ms)
        if gecen_ms >= toplam_ms:
            _ekran.fill_rect(baslangic_x, y, toplam_genislik, kalinlik, 1)
            _ekran.show()
            break
            
        dolu_genislik = int((gecen_ms / toplam_ms) * toplam_genislik)
        if dolu_genislik > 0:
            _ekran.fill_rect(baslangic_x, y, dolu_genislik, kalinlik, 1)
            _ekran.show()
        time.sleep(0.02)

