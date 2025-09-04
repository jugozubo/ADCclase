# main.py -- put your code here!
from machine import Pin, ADC
from time import sleep, sleep_ms, sleep_us

led = Pin(2, Pin.OUT)
potenciometro = ADC(26)
potenciometro.atten(ADC.ATTN_11DB)
potenciometro.width(ADC.WIDTH_10BIT)

while True:
    valor = potenciometro.read()
    print(valor)  # Corregido: se imprime 'valor' en lugar de 'valor2'
    led.on()
    sleep_ms(valor)
    led.off()
    sleep_ms(valor)

