import hashlib
import json
import time

class Bloque:
    def __init__(self, indice, transacciones, hash_anterior):
        self.indice = indice
        self.transacciones = transacciones
        self.hash_anterior = hash_anterior
        self.nonce = 0 
        self.timestamp = time.time()
        self.hash = self.calcular_hash()

    def calcular_hash(self):
        # Unimos todas las variables estructurales en una sola cadena de texto
        contenido_bloque = (
            json.dumps(self.transacciones, sort_keys=True) + 
            str(self.indice) + 
            str(self.hash_anterior) + 
            str(self.nonce) +
            str(self.timestamp)
        )
        # Retornamos el hash SHA-256 en formato hexadecimal
        return hashlib.sha256(contenido_bloque.encode('utf-8')).hexdigest()

    def minar_bloque(self, dificultad):
        # Definimos el patrón que debe cumplir el hash (Ej: si dificultad es 4, el objetivo es "0000")
        objetivo = "0" * dificultad
        
        print(f"Minando Bloque #{self.indice}... Buscando hash que empiece con: '{objetivo}'")
        
        # Bucle de Fuerza Bruta (Prueba de Trabajo)
        while self.hash[:dificultad] != objetivo:
            self.nonce += 1
            self.hash = self.calcular_hash()
            
        print(f"¡Bloque #{self.indice} Minado con éxito!")
        print(f"   Nonce ganador (intentos): {self.nonce}")
        print(f"   Hash resultante: {self.hash}\n")


class Blockchain:
    def __init__(self, dificultad_red=4):
        self.cadena = []
        self.dificultad = dificultad_red
        self.crear_bloque_genesis()

    def crear_bloque_genesis(self):
        # El bloque génesis no tiene transacciones reales ni hash anterior
        bloque_genesis = Bloque(0, {"info": "Bloque Génesis de la Red"}, "0")
        # Por simplicidad el bloque génesis no requiere minado pesado
        self.cadena.append(bloque_genesis)
        print("Blockchain inicializada con éxito. Bloque Génesis creado.\n")

    def añadir_bloque(self, transacciones):
        # 1. Recuperamos el hash del último bloque registrado
        ultimo_bloque = self.cadena[-1]
        
        # 2. Instanciamos el nuevo bloque enlazándolo criptográficamente al anterior
        nuevo_bloque = Bloque(len(self.cadena), transacciones, ultimo_bloque.hash)
        
        # 3. Ejecutamos el algoritmo de minado antes de admitirlo en la lista
        nuevo_bloque.minar_bloque(self.dificultad)
        
        # 4. Lo guardamos en la cadena oficial
        self.cadena.append(nuevo_bloque)


# ==========================================
# SIMULACIÓN DE EJECUCIÓN EN VIVO
# ==========================================
if __name__ == "__main__":
    # Inicializamos la red con una dificultad de 4 ceros iniciales
    mi_red_blockchain = Blockchain(dificultad_red=4)

    # Añadimos la primera transacción simulada
    print("--- Transacción 1 en proceso ---")
    mi_red_blockchain.añadir_bloque({
        "remitente": "Mateo", 
        "receptor": "Anthony", 
        "monto": 12.50
    })

    # Añadimos la segunda transacción simulada
    print("--- Transacción 2 en proceso ---")
    mi_red_blockchain.añadir_bloque({
        "remitente": "Anthony", 
        "receptor": "Marlon", 
        "monto": 5.00
    })

    # Mostramos el estado completo de la Base de Datos Distribuida
    print("REVISIÓN DE LA CADENA COMPLETA:")
    for b in mi_red_blockchain.cadena:
        print(f"Bloque #{b.indice}")
        print(f"   Transacciones: {b.transacciones}")
        print(f"   Hash Anterior: {b.hash_anterior}")
        print(f"   Hash Actual  : {b.hash}")
        print("-" * 50)