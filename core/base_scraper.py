from abc import ABC, abstractmethod
from playwright.async_api import Page

class BaseScraper(ABC):
    def __init__(self, page: Page):
        self.page = page

    @abstractmethod
    async def run(self):
        """Execute the scraping logic."""
        pass

    @abstractmethod
    def get_results(self):
        """Return the scraped data."""
        pass
