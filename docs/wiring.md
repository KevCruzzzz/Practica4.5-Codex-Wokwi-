# Conexiones de hardware (Raspberry Pi Pico W + Keypad 4x4 + 12 LEDs)

Este documento describe el cableado para reproducir exactamente el comportamiento del código original: control de 12 LEDs mediante un teclado matricial 4x4.

## 1) GPIO usados

### Teclado 4x4
- Filas (`ROW_PINS`):
  - R1 -> GP26
  - R2 -> GP22
  - R3 -> GP21
  - R4 -> GP20
- Columnas (`COL_PINS`):
  - C1 -> GP19
  - C2 -> GP18
  - C3 -> GP17
  - C4 -> GP16

> En el código MicroPython, las columnas están como `Pin.IN` con `Pin.PULL_UP` interno y las filas se escanean activando una fila por vez en nivel bajo.

### LEDs
- Lista en orden (`LED_PINS`):
  1. LED1 -> GP11
  2. LED2 -> GP10
  3. LED3 -> GP9
  4. LED4 -> GP8
  5. LED5 -> GP7
  6. LED6 -> GP6
  7. LED7 -> GP5
  8. LED8 -> GP4
  9. LED9 -> GP3
  10. LED10 -> GP2
  11. LED11 -> GP28
  12. LED12 -> GP27

## 2) Recomendación eléctrica

Para cada LED:
- GPIO -> resistencia (220Ω a 1kΩ) -> ánodo del LED
- cátodo del LED -> GND

En el JSON de Wokwi se observan resistencias de `1000` ohms, que son válidas para simulación.

## 3) Alimentación y tierra

- Asegura masa común (GND compartida) entre todos los elementos.
- En simulación Wokwi, basta con cableado lógico correcto del keypad y los LEDs.

## 4) Comportamiento funcional esperado

- Teclas `1..8`: encienden LEDs 1..8 individualmente.
- Tecla `9`: enciende LEDs 1..8.
- Tecla `0`: apaga LEDs 1..8.
- Teclas `A..D`: encienden LEDs 9..12 individualmente.
- Tecla `*`: enciende LEDs 9..12.
- Tecla `#`: apaga LEDs 9..12.

No existe ninguna tecla que apague individualmente un LED de `1..8` o `9..12` (solo apagados por grupo con `0` y `#`), porque así está definido en el programa original.
