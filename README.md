# Control de 12 LEDs con teclado 4x4 en Raspberry Pi Pico W (MicroPython)

Migración de un proyecto Arduino/C++ a **MicroPython** para **Raspberry Pi Pico W (RP2040)**, manteniendo el mismo comportamiento: controlar 12 LEDs usando un teclado matricial 4x4.

## Estructura propuesta del repositorio

```text
/
├── README.md
├── src/
│   └── main.py
└── docs/
    ├── wiring.md
    └── explicacion.md
```

## Objetivo funcional

- Teclas `1..8`: encienden LEDs 1..8 de forma individual.
- Tecla `9`: enciende LEDs 1..8 (grupo).
- Tecla `0`: apaga LEDs 1..8 (grupo).
- Teclas `A..D`: encienden LEDs 9..12 de forma individual.
- Tecla `*`: enciende LEDs 9..12 (grupo).
- Tecla `#`: apaga LEDs 9..12 (grupo).

> Este comportamiento replica el sketch original en C++ sin cambios de lógica.

## Requisitos

- Raspberry Pi Pico W con firmware MicroPython.
- Teclado matricial 4x4.
- 12 LEDs + resistencias (220Ω a 1kΩ recomendado).
- Cables/jumpers y protoboard (físico) o Wokwi (simulación).

## Pines GPIO usados

- LEDs: `11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 28, 27`
- Filas keypad: `26, 22, 21, 20`
- Columnas keypad: `19, 18, 17, 16`

Consulta detalles de cableado en [`docs/wiring.md`](docs/wiring.md).

## Cómo ejecutar

1. Copia `src/main.py` a la Pico W (por ejemplo con Thonny).
2. Renómbralo a `main.py` en la raíz del sistema de archivos de MicroPython.
3. Reinicia la placa.
4. Pulsa teclas del keypad para controlar los LEDs.

## Documentación

- Cableado y uso de GPIO: [`docs/wiring.md`](docs/wiring.md)
- Explicación de hardware/JSON y migración: [`docs/explicacion.md`](docs/explicacion.md)
