from datetime import date as Date

from .resultat_analyse import ResultatAnalyse


class Commentaire:
    def __init__(self, titre: str | None, note: float | None,
                 point_positif: str | None, point_negatif: str | None,
                 date: Date | None):
        self.titre = titre
        self.note = note
        self.point_positif = point_positif
        self.point_negatif = point_negatif
        self.date = date
        self.resultats: list[ResultatAnalyse] = []
