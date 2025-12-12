import json
import os

from src.models.mamifero import Mamifero
from src.models.ave import Ave
from src.models.reptil import Reptil
from src.models.acuatico import Acuatico

RUTA = "src/data/inventario.json"

CLASES = {
    "Mamifero": Mamifero,
    "Ave": Ave,
    "Reptil": Reptil,
    "Acuatico": Acuatico
}


def cargar_inventario():
    if not os.path.exists(RUTA):
        return []

    with open(RUTA, "r", encoding="utf-8") as f:
        datos = json.load(f)

    inventario = []
    for d in datos:
        tipo = d["tipo"]
        cls = CLASES[tipo]
        atributos = {k: v for k, v in d.items() if k not in ("tipo")}
        inventario.append(cls(**atributos))

    return inventario


def guardar_inventario(inventario):
    os.makedirs(os.path.dirname(RUTA), exist_ok=True)

    data = [animal.to_dict() for animal in inventario]

    with open(RUTA, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
