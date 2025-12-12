from abc import ABC, abstractmethod
from datetime import datetime


class Animal(ABC):
    def __init__(self, nombre, especie, edad, peso_kg):
        self.__nombre = nombre
        self.__especie = especie
        self.edad = edad
        self.peso_kg = peso_kg
        self._estado_salud = "bueno"
        self.__historial_medico = []

    @property
    def nombre(self):
        return self.__nombre

    @property
    def edad(self):
        return self.__edad

    @edad.setter
    def edad(self, valor):
        if valor < 0:
            raise ValueError("La edad no puede ser negativa")
        self.__edad = valor

    @property
    def peso_kg(self):
        return self.__peso_kg

    @peso_kg.setter
    def peso_kg(self, valor):
        if valor <= 0:
            raise ValueError("El peso debe ser mayor que cero")
        self.__peso_kg = valor

    @abstractmethod
    def tipo_alimentacion(self):
        pass

    @abstractmethod
    def calcular_costo_mantenimiento_diario(self):
        pass

    def registrar_chequeo_medico(self, fecha):
        fecha_obj = datetime.strptime(fecha, "%Y-%m-%d")
        self.__historial_medico.append(fecha_obj)
        self._estado_salud = "chequeado"

    def obtener_historial(self):
        return [f.date() for f in self.__historial_medico]
