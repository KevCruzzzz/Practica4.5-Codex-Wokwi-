# Explicación del proyecto y del JSON de hardware (Wokwi)

## 1) Qué hace el sistema

El sistema implementa una interfaz simple de entrada/salida:
- **Entrada**: teclado matricial 4x4.
- **Salida**: 12 LEDs conectados a GPIO de la Raspberry Pi Pico W.

El software escanea continuamente el teclado. Cuando detecta una tecla, ejecuta una acción de control sobre LEDs específica para esa tecla.

## 2) Lectura del JSON de Wokwi

El JSON proporcionado define elementos de la escena de simulación:
- `wokwi-pi-pico`: la placa principal (Pico/Pico W en entorno Wokwi).
- `wokwi-membrane-keypad`: el teclado matricial 4x4.
- `wokwi-led`: al menos un LED explícito en el fragmento mostrado.
- `wokwi-resistor` (rp1..rp4): resistencias de 1000Ω incluidas en el circuito.

Aunque el fragmento JSON no enumera todas las conexiones (`connections`), el código fuente sí define de forma inequívoca qué GPIO se usan para filas, columnas y LEDs.

## 3) Lógica de escaneo de teclado en MicroPython

La migración usa técnica clásica de matriz:
1. Configurar filas como salida y dejarlas inactivas en alto.
2. Configurar columnas como entrada con pull-up.
3. Activar una fila (ponerla en bajo) y leer columnas.
4. Si alguna columna cae a bajo, se identifica la tecla por índice fila/columna.

Se añade un debounce básico (`sleep_ms(20)`) y espera de liberación de tecla para evitar repeticiones espurias.

## 4) Equivalencia con Arduino C++

Se conserva:
- Mismo mapa de teclas (`1..9,0,A..D,*,#`).
- Mismos GPIO (`ledPins`, `rowPins`, `colPins`).
- Mismas acciones por tecla (encendido/apagado por LED o por grupo).
- Ciclo principal con pausa de 10ms.

Resultado: comportamiento funcional equivalente en Raspberry Pi Pico W con MicroPython.
