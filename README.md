# Flujo de Testing Asistido por IA con PocketFlow y Gemini

## ¿Qué es este proyecto?

Este proyecto es el resultado del taller sobre flujos de testing asistido por inteligencia artificial. La idea era probar cómo un modelo como Gemini puede participar en varias etapas del ciclo de pruebas, no solo al final revisando resultados.

Trabajamos en tres equipos y cada uno eligió una función diferente. En nuestro caso elegimos la multiplicación. Por eso todo el flujo está pensado para probar la función:

```python
def multiplicar(a, b):
    return a * b
```

## Equipo

- Henry Morales
- Alan Gómez
- Luis Estrada

## ¿Cómo funciona el flujo?

El flujo tiene cuatro etapas conectadas:

```
Inicio
  │
  ▼
Preparar casos de prueba
(Asistido por IA)
  │
  ▼
Ejecutar función a probar
(Asistido por IA)
  │
  ▼
Validar los resultados
(Asistido por IA)
  │
  ▼
Mostrar reporte
```

### 1. Preparar casos de prueba

En este nodo le pedimos a Gemini que genere automáticamente los casos de prueba para la función `multiplicar`. Le pedimos que responda con un JSON con pares de valores `a` y `b`. Luego convertimos esa respuesta en una lista de diccionarios de Python para poder usarlos.

### 2. Ejecutar la función

Cada caso generado se ejecuta con la función `multiplicar(a, b)`. Guardamos las entradas y el resultado obtenido en una lista.

### 3. Validar los resultados

Enviamos cada resultado a Gemini para que decida si es correcto o no. Gemini responde únicamente `PASS` o `FAIL`. Así evitamos comparaciones fijas como `resultado == 6` y dejamos que la IA sea la que valide.

### 4. Mostrar reporte

Al final se imprime un reporte con cada caso, su resultado y la decisión de Gemini. También se muestran los totales de pruebas aprobadas y fallidas.

## ¿Qué hace PocketFlow?

PocketFlow es el que organiza todo. Define los tres nodos (`Preparar`, `Ejecutar`, `Validar`) y se encarga de que se ejecuten en orden, pasando la información de uno a otro. Así no tenemos que escribir todo el flujo a mano con muchas funciones sueltas.

## ¿Qué hace Gemini?

Gemini actúa como asistente durante casi todo el proceso:

- **En Preparar:** genera los casos de prueba.
- **En Ejecutar:** aunque el cálculo lo hace Python, los casos que se ejecutan vienen de Gemini.
- **En Validar:** revisa cada resultado y decide si la prueba pasa o falla.

De esta forma Gemini no solo está al final validando, sino que también ayuda a armar las pruebas desde el inicio.

## Requisitos

Para correr el proyecto se necesita:

- Python 3.10 o superior.
- Las librerías: `pocketflow` y `google-genai`.
- Una API key de Gemini. Que debes agregar en el archivo `utils.py`  en la parte donde dice:

```bash
client = genai.Client(api_key="") #Ahi debes de agregar tu API_KEY
```


## Cómo ejecutar

```bash
python main.py
```

## Ejemplo de salida

```
Caso 1

Entradas:
2,3

Resultado:
6

Gemini:
PASS

----------------------------

Caso 2

Entradas:
-5,8

Resultado:
-40

Gemini:
PASS

----------------------------

Total pruebas:
10
Pruebas aprobadas:
10
Pruebas fallidas:
0
```

## Notas del equipo

- Elegimos `multiplicar` porque nos pareció un buen punto medio entre sencillez y la posibilidad de generar casos interesantes como negativos, ceros y números grandes.
- Intentamos que la validación no dependa de comparaciones directas en el código, sino que sea Gemini quien decida.