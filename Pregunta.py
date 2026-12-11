from dataclasses import dataclass


@dataclass
class Pregunta:
    pregunta: str
    opciones: list[str]
