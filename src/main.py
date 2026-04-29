from machine import Pin
import utime

# --- Configuración equivalente al sketch Arduino original ---
LEDS = 12
ROWS = 4
COLS = 4

KEYS = (
    ('1', '2', '3', 'A'),
    ('4', '5', '6', 'B'),
    ('7', '8', '9', 'C'),
    ('*', '0', '#', 'D'),
)

# GPIOs tomados directamente del código C++ original
LED_PINS = [11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 28, 27]
ROW_PINS = [26, 22, 21, 20]
COL_PINS = [19, 18, 17, 16]

# Inicialización de LEDs (apagados al inicio)
leds = [Pin(pin, Pin.OUT) for pin in LED_PINS]
for led in leds:
    led.value(0)

# Filas del teclado: salidas (inactivas en alto)
rows = [Pin(pin, Pin.OUT) for pin in ROW_PINS]
for row in rows:
    row.value(1)

# Columnas del teclado: entradas con pull-up interno
cols = [Pin(pin, Pin.IN, Pin.PULL_UP) for pin in COL_PINS]


def get_key():
    """Escaneo 4x4: retorna la tecla detectada o None si no hay pulsación."""
    for r in range(ROWS):
        # Desactiva todas las filas y activa solo la actual (nivel bajo)
        for row in rows:
            row.value(1)
        rows[r].value(0)

        # Lee columnas: con pull-up, una pulsación produce 0 lógico
        for c in range(COLS):
            if cols[c].value() == 0:
                utime.sleep_ms(20)  # debounce básico
                while cols[c].value() == 0:
                    utime.sleep_ms(1)  # espera a liberar
                return KEYS[r][c]
    return None


def handle_key(key):
    """Replica exacta del switch-case del programa Arduino."""
    if key == '1':
        leds[0].value(1)
    elif key == '2':
        leds[1].value(1)
    elif key == '3':
        leds[2].value(1)
    elif key == '4':
        leds[3].value(1)
    elif key == '5':
        leds[4].value(1)
    elif key == '6':
        leds[5].value(1)
    elif key == '7':
        leds[6].value(1)
    elif key == '8':
        leds[7].value(1)
    elif key == '9':
        for i in range(0, 8):
            leds[i].value(1)
    elif key == '0':
        for i in range(0, 8):
            leds[i].value(0)
    elif key == 'A':
        leds[8].value(1)
    elif key == 'B':
        leds[9].value(1)
    elif key == 'C':
        leds[10].value(1)
    elif key == 'D':
        leds[11].value(1)
    elif key == '*':
        for i in range(8, 12):
            leds[i].value(1)
    elif key == '#':
        for i in range(8, 12):
            leds[i].value(0)


while True:
    pressed = get_key()
    if pressed is not None:
        handle_key(pressed)
    utime.sleep_ms(10)
