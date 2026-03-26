from core.base_scraper import BaseScraper
from .models import Challenge
from bs4 import BeautifulSoup
import asyncio

class HackerRankScraper(BaseScraper):
    def __init__(self, page):
        super().__init__(page)
        self.results = []

    async def run(self, url="https://www.hackerrank.com/domains/algorithms"):
        print(f"Scraping HackerRank: {url}")
        await self.page.goto(url, wait_until="networkidle")
        
        # Wait for the challenge cards to appear
        await self.page.wait_for_selector(".challenge-list-item")
        
        # Scroll to load more if needed (optional for now)
        # await self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        # await asyncio.sleep(2)

        content = await self.page.content()
        soup = BeautifulSoup(content, "html.parser")
        
        items = soup.select(".challenge-list-item")
        print(f"Found {len(items)} challenges.")

        for item in items:
            link = "https://www.hackerrank.com" + item['href']
            
            # Find all spans and check their text
            all_spans = item.find_all("span")
            name = "Unknown"
            difficulty = "N/A"
            success_rate = "N/A"
            
            name_elem = item.select_one(".challenge-list-item-title")
            if name_elem:
                name = name_elem.get_text(strip=True).replace("New", "")
                # Clean name if it includes difficulty/score etc.
                for sep in ["Easy", "Medium", "Hard"]:
                    if sep in name:
                        name = name.split(sep)[0].strip()
                        break
            
            for span in all_spans:
                text = span.get_text(strip=True)
                if text in ["Easy", "Medium", "Hard"]:
                    difficulty = text
                elif "%" in text:
                    success_rate = text.replace("Success Rate:", "").strip()
            
            # If name still unknown, try to find it
            if name == "Unknown":
                # The first h4 or h3 is often the name
                potential_name = item.select_one("h3") or item.select_one("h4")
                if potential_name:
                    name = potential_name.get_text(strip=True)

            self.results.append(Challenge(
                name=name,
                difficulty=difficulty,
                success_rate=success_rate,
                link=link
            ))

    def get_results(self):
        return self.results
