from analyse.analyse_nlp import AnalyseNLP
from analyse.client_llm import ClientLLM
from collecte.registre_scrapers import RegistreScrapers
from donnees.depot_logements import DepotLogements
from donnees.logement import Logement


class ServiceAnnonces:
    def __init__(self, registre: RegistreScrapers, analyses: list[AnalyseNLP],
                 client_llm: ClientLLM, depot: DepotLogements):
        self.registre = registre
        self.analyses = analyses
        self.client_llm = client_llm
        self.depot = depot

    def ajouter(self, url: str) -> Logement:
        pass

    def run(self):
        """
        ici on lancera le bazar
        """
        pass
