# Blockchain desde Cero en Python

Esta guía acompaña una serie de ejercicios para entender los fundamentos de una blockchain en Python: integridad criptográfica, encadenamiento de bloques y prueba de trabajo.

## Objetivo

El propósito es completar poco a poco los métodos marcados dentro del archivo base. Cada ejercicio agrega una pieza esencial del funcionamiento de una cadena de bloques.

## Cómo usar esta guía

1. Abre el archivo [`blockchain_desde_cero.py`](blockchain_desde_cero.py).
2. Completa un ejercicio a la vez.
3. Descomenta las zonas de prueba cuando termines cada método.
4. Ejecuta el archivo con Python para verificar el resultado.

## Ejercicio 1: El bloque base y la integridad criptográfica

Todo bloque dentro de una cadena de bloques debe albergar datos y una huella digital única generada mediante una función hash. Si los datos cambian, el hash también cambia.

### Tarea

Completa el método `calcular_hash()` de la clase `BloqueBase`.

### Pistas

- Serializa las transacciones con `json.dumps()` usando `sort_keys=True`.
- Convierte el texto a bytes con `.encode()`.
- Calcula el hash SHA-256 con `hashlib.sha256()`.
- Retorna el resultado en hexadecimal con `.hexdigest()`.

### Meta de aprendizaje

Entender cómo la blockchain detecta cambios en la información interna de un bloque.

## Ejercicio 2: Estructura blockchain

Una blockchain se forma cuando cada bloque guarda el hash del bloque anterior. Eso crea una cadena verificable y difícil de alterar.

### Tarea

Completa el método `añadir_bloque(self, transacciones)` dentro de la clase `Blockchain`.

### Pistas

- Obtén el último bloque de `self.cadena`.
- Lee su `hash`.
- Crea un nuevo `BloqueEncadenado` con el índice correcto, las transacciones y el hash anterior.
- Agrega el bloque nuevo a la cadena.

### Meta de aprendizaje

Comprender cómo se enlazan los bloques y por qué un cambio en un bloque afecta a los siguientes.

## Ejercicio 3: Minería avanzada y prueba de trabajo

La minería utiliza un `nonce` que se incrementa hasta encontrar un hash que cumpla una condición de dificultad.

### Tarea

Completa el método `minar_bloque(self, dificultad)` en la clase `BloqueMinado`.

### Pistas

- Crea un bucle que incremente `self.nonce`.
- Recalcula el hash en cada iteración.
- Verifica si el hash comienza con la cantidad de ceros indicada por `dificultad`.
- Detén el bucle cuando se cumpla la condición.

### Meta de aprendizaje

Entender la base de la prueba de trabajo y por qué minar un bloque cuesta tiempo y cómputo.

## Flujo sugerido de trabajo

1. Resuelve primero el Ejercicio 1.
2. Usa ese conocimiento para completar el Ejercicio 2.
3. Termina con el Ejercicio 3, que agrega el concepto de minería.
4. Prueba cada ejercicio con los ejemplos comentados al final del archivo base.

## Resultado esperado

Al finalizar, tendrás una implementación didáctica de:

- un bloque con hash propio,
- una cadena de bloques enlazada,
- y un bloque minado con prueba de trabajo.
