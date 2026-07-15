import hashlib
import json


class BloqueBase:
    def __init__(self, indice, transacciones):
        self.indice = indice
        self.transacciones = transacciones
        self.hash = self.calcular_hash()

    def calcular_hash(self):
        contenido = json.dumps(self.transacciones, sort_keys=True) + str(self.indice)
        return hashlib.sha256(contenido.encode()).hexdigest()


class BloqueEncadenado:
    def __init__(self, indice, transacciones, hash_anterior):
        self.indice = indice
        self.transacciones = transacciones
        self.hash_anterior = hash_anterior
        self.hash = self.calcular_hash()

    def calcular_hash(self):
        contenido_bloque = json.dumps(self.transacciones, sort_keys=True) + str(self.indice) + str(self.hash_anterior)
        return hashlib.sha256(contenido_bloque.encode()).hexdigest()


class Blockchain:
    def __init__(self):
        self.cadena = []
        self.crear_bloque_genesis()

    def crear_bloque_genesis(self):
        bloque_genesis = BloqueEncadenado(0, {"info": "Bloque Genesis"}, "0")
        self.cadena.append(bloque_genesis)

    def añadir_bloque(self, transacciones):
        ultimo_bloque = self.cadena[-1]
        nuevo_indice = ultimo_bloque.indice + 1
        nuevo_bloque = BloqueEncadenado(nuevo_indice, transacciones, ultimo_bloque.hash)
        self.cadena.append(nuevo_bloque)


class BloqueMinado:
    def __init__(self, indice, transacciones, hash_anterior):
        self.indice = indice
        self.transacciones = transacciones
        self.hash_anterior = hash_anterior
        self.nonce = 0
        self.hash = self.calcular_hash()

    def calcular_hash(self):
        contenido_bloque = json.dumps(self.transacciones, sort_keys=True) + str(self.indice) + str(self.hash_anterior) + str(self.nonce)
        return hashlib.sha256(contenido_bloque.encode()).hexdigest()

    def minar_bloque(self, dificultad):
        objetivo = "0" * dificultad
        while not self.hash.startswith(objetivo):
            self.nonce += 1
            self.hash = self.calcular_hash()


# Zonas de prueba sugeridas
# ---------------------------------
# Ejercicio 1
bloque = BloqueBase(1, {"remitente": "Mateo", "receptor": "Anthony", "monto": 10})
print("Hash del bloque:", bloque.hash)

# Ejercicio 2
mi_blockchain = Blockchain()
mi_blockchain.añadir_bloque({"remitente": "Marlon", "receptor": "Juan", "monto": 5})
print("Hash Bloque Genesis:", mi_blockchain.cadena[0].hash)
print("Hash Anterior en Bloque 1:", mi_blockchain.cadena[1].hash_anterior)

# Ejercicio 3
nuevo_bloque = BloqueMinado(1, {"monto": 50}, "0000abc")
dificultad_red = 3
nuevo_bloque.minar_bloque(dificultad_red)
print("Bloque Minado exitosamente!")
print("Nonce ganador:", nuevo_bloque.nonce)
print("Hash resultante:", nuevo_bloque.hash)
