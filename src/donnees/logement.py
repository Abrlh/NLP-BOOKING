from .analyse_llm import AnalyseLLM
from .commentaire import Commentaire
from .lieu_proximite import LieuProximite
from .note_critere import NoteCritere
from .resultat_analyse import ResultatAnalyse


class Logement:
    def __init__(self, source: str, titre: str | None, lien: str,
                 adresse: str | None, latitude: float | None,
                 longitude: float | None, description: str | None,
                 note_generale: float | None,
                 type: str | None,
                 nombre_avis: int | None):
        self.source = source
        self.titre = titre
        self.lien = lien
        self.adresse = adresse
        self.latitude = latitude
        self.longitude = longitude
        self.description = description
        self.note_generale = note_generale
        self.type = type
        self.nombre_avis = nombre_avis
        self.notes: list[NoteCritere] = []
        self.commentaires: list[Commentaire] = []
        self.lieux: list[LieuProximite] = []
        self.resultats: list[ResultatAnalyse] = []
        self.analyses_llm: list[AnalyseLLM] = []
