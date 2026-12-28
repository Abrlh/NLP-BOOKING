from .scraper import Scraper


class RegistreScrapers:
    def __init__(self, scrapers: list[Scraper]):
        self.scrapers = scrapers
