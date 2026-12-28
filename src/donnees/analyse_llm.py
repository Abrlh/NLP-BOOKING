from datetime import datetime


class AnalyseLLM:
    def __init__(self, contenu: str, modele: str, date: datetime):
        self.contenu = contenu
        self.modele = modele
        self.date = date
