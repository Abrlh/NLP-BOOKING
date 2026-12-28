from datetime import datetime


class ResultatAnalyse:
    def __init__(self, type_analyse: str, valeur: float, details: dict,
                 date: datetime):
        self.type_analyse = type_analyse
        self.valeur = valeur
        self.details = details
        self.date = date
