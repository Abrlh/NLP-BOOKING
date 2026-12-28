from datetime import datetime


class AnnonceEcartee:
    def __init__(self, lien: str, raison: str, date: datetime):
        self.lien = lien
        self.raison = raison
        self.date = date
