# Entregable: Blockchain desde Cero en Python

## Pasos Seguidos para la Resolución

### Ejercicio 1: El bloque base y la integridad criptográfica
**Problema:** Implementar el método `calcular_hash()` para generar una huella digital única del bloque basada en sus transacciones y su índice.
**Solución:** 
- Utilicé la librería `json` y el método `json.dumps(self.transacciones, sort_keys=True)` para serializar el diccionario de transacciones de manera determinista (el orden de las llaves siempre será el mismo).
- Concatené este resultado con el índice del bloque convertido a string.
- Convertí la cadena resultante a bytes usando `.encode()` y la pasé por el algoritmo SHA-256 usando `hashlib.sha256()`. Finalmente, devolví su representación hexadecimal con `.hexdigest()`.

### Ejercicio 2: Estructura blockchain
**Problema:** Encadenar los bloques haciendo que cada nuevo bloque contenga el hash del bloque anterior dentro del método `añadir_bloque()`.
**Solución:**
- Recuperé el último bloque de la lista `self.cadena` accediendo a la última posición (`self.cadena[-1]`).
- Calculé el índice del nuevo bloque sumando 1 al índice del último bloque.
- Instancié un nuevo `BloqueEncadenado` pasándole el índice calculado, las nuevas transacciones, y el `hash` del último bloque como parámetro `hash_anterior`.
- Agregué el nuevo bloque a la cadena.

### Ejercicio 3: Minería avanzada y prueba de trabajo (Proof of Work)
**Problema:** Implementar el método `minar_bloque()` para encontrar un hash válido que cumpla con una dificultad específica (cierta cantidad de ceros al inicio).
**Solución:**
- Creé una variable objetivo que contiene tantos ceros como la dificultad indique (ej. `"000"` para dificultad 3).
- Implementé un bucle `while` que se ejecuta mientras el `self.hash` del bloque **no** comience con la variable objetivo.
- Dentro del bucle, incrementé la variable `self.nonce` de 1 en 1, y luego recalculé el hash con el nuevo nonce usando `self.calcular_hash()`.
- Una vez que se generó un hash válido, el bucle se detuvo automáticamente, dejando el hash y el nonce exitosos guardados en el bloque.

### Evidencia de Ejecución

Al correr el script `blockchain_desde_cero.py` con las zonas de prueba habilitadas, la terminal muestra el siguiente resultado confirmando que todos los métodos funcionan correctamente:

```text
Hash del bloque: cf29e04cddef998be606f91675f6c0dbbefadd3ec1e1516ac7c7ccdf9b67282a
Hash Bloque Genesis: 00f478773d54ce4283ce3b3382d53764efa4ed9a14fea5bd64e33ee723f765d8
Hash Anterior en Bloque 1: 00f478773d54ce4283ce3b3382d53764efa4ed9a14fea5bd64e33ee723f765d8
Bloque Minado exitosamente!
Nonce ganador: 939
Hash resultante: 000dae8c266d945e0f90753dc683d60b03a756871aad8e2d0b1f7a99f5c2b2a8
```

---

## Respuestas a las Metas de Aprendizaje (Preguntas Planteadas)

**1. ¿Cómo detecta la blockchain cambios en la información interna de un bloque? (Meta Ejercicio 1)**
La blockchain detecta cualquier alteración porque los datos del bloque (como las transacciones) se usan como "semilla" o entrada directa para generar el hash (su huella digital). Las funciones hash criptográficas como SHA-256 cambian drásticamente su salida (efecto avalancha) incluso si se modifica un solo carácter de la entrada. Si alguien altera una transacción, el hash regenerado será totalmente distinto al original, evidenciando la manipulación.

**2. ¿Cómo se enlazan los bloques y por qué un cambio en un bloque afecta a los siguientes? (Meta Ejercicio 2)**
Los bloques se enlazan almacenando dentro de ellos el `hash` del bloque que los precede (como la variable `hash_anterior`). Si se altera la información de un bloque antiguo, su hash cambiará inmediatamente (como vimos en la respuesta anterior). Al cambiar ese hash, el bloque siguiente (que lo incluye en sus datos) también verá modificada su información base, por lo que su propio hash cambiará, y así sucesivamente en cascada. Esto rompe la cadena completa y alerta a todos los nodos de la alteración.

**3. ¿En qué se basa la prueba de trabajo y por qué minar un bloque cuesta tiempo y cómputo? (Meta Ejercicio 3)**
La prueba de trabajo se basa en obligar a las computadoras a resolver un acertijo matemático difícil pero fácil de verificar. En este caso, el acertijo es encontrar un hash que empiece con cierta cantidad de ceros. Como los hashes son impredecibles, la única forma de encontrar uno válido es "adivinando" mediante la fuerza bruta: modificando un número arbitrario (`nonce`) una y otra vez y calculando el nuevo hash en cada intento. Hacer esto millones de veces consume muchísima energía y poder de procesamiento (CPU/GPU), lo que protege a la red contra ataques de spam y reescritura del historial.
