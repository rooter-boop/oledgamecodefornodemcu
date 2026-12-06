# Mini Game Console

A small OLED-based game console developed by Hasan Hüseyin K using MicroPython.

## Requirements

- A MicroPython-compatible device
- MicroPython firmware
- SSD1306 MicroPython module (`ssd1306.py` or `ssd1306.mpy`)
- 128×64 OLED display

## OLED Pin Configuration

| OLED Pin | MicroPython GPIO |
| --- | --- |
| SCL | GPIO 12 |
| SDA | GPIO 14 |

## Installation

Copy the files to your MicroPython device using this directory structure:

``` text
/
├── main.py
├── hgame.py
└── lib/
    └── oled.py
```

### File placement

- `main.py` → Device root directory.
- `hgame.py` → Device root directory.
- `oled.py` → `lib` directory.

**Important:** `hgame.py` must be in the root directory, NOT inside `lib`.

### SSD1306 installation

You must separately install the SSD1306 MicroPython module.

Supported formats:

- `ssd1306.py`
- `ssd1306.mpy`

Make sure MicroPython can access the module.

## Usage

Restart your MicroPython device after copying all required files. The console starts automatically through `main.py`.

---

# Mini Game Console

Hasan Hüseyin K tarafından MicroPython kullanılarak geliştirilmiş küçük bir OLED oyun konsoludur.

## Gereksinimler

- MicroPython uyumlu bir cihaz
- MicroPython firmware
- SSD1306 MicroPython modülü (`ssd1306.py` veya `ssd1306.mpy`)
- 128×64 OLED ekran

## OLED Pin Yapılandırması

| OLED Pini | MicroPython GPIO |
| --- | --- |
| SCL | GPIO 12 |
| SDA | GPIO 14 |

## Kurulum

Dosyaları MicroPython cihazınıza aşağıdaki klasör yapısıyla kopyalayın:

``` text
/
├── main.py
├── hgame.py
└── lib/
    └── oled.py
```

### Dosyaların yerleştirilmesi

- `main.py` → Cihazın ana dizinine.
- `hgame.py` → Cihazın ana dizinine.
- `oled.py` → `lib` klasörüne.

**Önemli:** `hgame.py` dosyası `lib` klasörüne değil, ana dizine yerleştirilmelidir.

### SSD1306 kurulumu

SSD1306 MicroPython modülünü ayrıca yüklemeniz gerekmektedir.

Desteklenen formatlar:

- `ssd1306.py`
- `ssd1306.mpy`

Modülün MicroPython tarafından erişilebilir olduğundan emin olun.

## Kullanım

Gerekli dosyaları kopyaladıktan sonra MicroPython cihazınızı yeniden başlatın. Konsol `main.py` üzerinden otomatik olarak başlar.
