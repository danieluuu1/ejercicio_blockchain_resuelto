import hashlib
import json
import time
# pyrefly: ignore [missing-import]
from flask import Flask, render_template

app = Flask(__name__)

class Bloque:
    def __init__(self, indice, transacciones, hash_anterior):
        self.indice = indice
        self.transacciones = transacciones
        self.hash_anterior = hash_anterior
        self.nonce = 0 
        self.timestamp = time.time()
        self.hash = self.calcular_hash()

    def calcular_hash(self):
        contenido_bloque = (
            json.dumps(self.transacciones, sort_keys=True) + 
            str(self.indice) + 
            str(self.hash_anterior) + 
            str(self.nonce) +
            str(self.timestamp)
        )
        return hashlib.sha256(contenido_bloque.encode('utf-8')).hexdigest()

    def minar_bloque(self, dificultad):
        objetivo = "0" * dificultad
        while self.hash[:dificultad] != objetivo:
            self.nonce += 1
            self.hash = self.calcular_hash()

class Blockchain:
    def __init__(self, dificultad_red=4):
        self.cadena = []
        self.dificultad = dificultad_red
        self.crear_bloque_genesis()

    def crear_bloque_genesis(self):
        bloque_genesis = Bloque(0, {"info": "Bloque Génesis de la Red"}, "0")
        self.cadena.append(bloque_genesis)

    def añadir_bloque(self, transacciones):
        ultimo_bloque = self.cadena[-1]
        nuevo_bloque = Bloque(len(self.cadena), transacciones, ultimo_bloque.hash)
        nuevo_bloque.minar_bloque(self.dificultad)
        self.cadena.append(nuevo_bloque)

# Inicializamos la Blockchain con transacciones realistas (Hashes de billeteras)
blockchain_global = Blockchain(dificultad_red=4)

blockchain_global.añadir_bloque({
    "tx_id": "8bfa7f92",
    "desde": "0x71C...6974",
    "hacia": "0x4A2...1102",
    "monto": "0.450 ETH",
    "comision": "0.002 ETH"
})
blockchain_global.añadir_bloque({
    "tx_id": "4c9e10a5",
    "desde": "0x4A2...1102",
    "hacia": "0x9Bc...5541",
    "monto": "1.200 ETH",
    "comision": "0.003 ETH"
})
blockchain_global.añadir_bloque({
    "tx_id": "fe812b36",
    "desde": "0xf39...8823",
    "hacia": "0x71C...6974",
    "monto": "0.085 ETH",
    "comision": "0.001 ETH"
})
# Ruta Web Principal
@app.route('/')
def home():
    # Enviamos la lista de bloques directamente al archivo HTML
    return render_template('index.html', cadena=blockchain_global.cadena)

if __name__ == '__main__':
    # Arranca el servidor web local
    app.run(debug=True)