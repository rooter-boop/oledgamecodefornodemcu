import gc
gc.collect()
from time import sleep

import oled


oled.icubuk(8, 120, 2, 10)
sleep(1)
oled.yaz("MINI", 2)
sleep(0.5)
oled.yaz("GAME", 2)
sleep(0.5)
oled.yaz("CONSOLE", 2)
sleep(0.5)
oled.yaz("BY", 2)
sleep(0.5)
oled.yaz("HASAN", 2)
sleep(0.5)
oled.yaz("HUSEYIN ", 2)
sleep(0.5)
oled.buyukortaharf("K")
sleep(0.5)
gc.collect()
import hgame
