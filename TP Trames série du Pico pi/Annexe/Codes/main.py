from machine import Pin, I2C, UART
from time import sleep, ticks_ms, ticks_diff
from lcd import LcdApi
from i2c_lcd import I2cLcd

# LCD I2C
i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=100000)
lcd = I2cLcd(i2c, 0x27, 2, 16)
lcd.clear()
lcd.putstr("Pret...")

# UART
uart = UART(0, tx=Pin(0) baudrate=4800)

# Bouton
button = Pin(14, Pin.IN, Pin.PULL_UP)

SEND_INTERVAL_MS = 10
DISPLAY_TIME_MS = 5000
last_send_ms = ticks_ms()
display_until_ms = 0

while True:
    now = ticks_ms()

    # Envoi 'X' toutes les 10 ms (visible dans Serial Monitor)
    if ticks_diff(now, last_send_ms) >= SEND_INTERVAL_MS:
        uart.write(b'X')  # remplace uart.write(b'X') pour Wokwi
        last_send_ms = now

    # Bouton
    if button.value() == 0 and display_until_ms == 0:
        lcd.clear()
        lcd.putstr("BTS CIEL")
        display_until_ms = now + DISPLAY_TIME_MS

    # Retour à "Pret..."
    if display_until_ms and ticks_diff(now, display_until_ms) >= 0:
        lcd.clear()
        lcd.putstr("Pret...")
        display_until_ms = 0

    sleep(0.01)

