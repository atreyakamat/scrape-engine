import asyncio
from core.browser import BrowserManager
from tasks.hackerrank.scraper import HackerRankScraper

async def main():
    async with BrowserManager(headless=True) as bm:
        page = await bm.new_page()
        
        # Initialize HackerRank scraper
        hr_scraper = HackerRankScraper(page)
        
        # Run the scraper
        await hr_scraper.run()
        
        # Display results
        results = hr_scraper.get_results()
        print(f"\nScraped {len(results)} items from HackerRank:\n")
        for res in results[:5]:  # Show first 5
            print(f"- {res.name} ({res.difficulty}) | {res.success_rate}")
            print(f"  Link: {res.link}")
        
        if len(results) > 5:
            print(f"\n... and {len(results) - 5} more.")

if __name__ == "__main__":
    asyncio.run(main())
