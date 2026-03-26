import sys
import os
import asyncio

# Allow imports from parent directory (core)
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.browser import BrowserManager
from core.csv_exporter import export_to_csv
from roles_scraper import RolesScraper

async def main():
    async with BrowserManager(headless=True) as bm:
        page = await bm.new_page()
        
        # Initialize Roles scraper
        roles_scraper = RolesScraper(page)
        
        # Run the scraper
        print("Starting HackerRank Roles Scraper...")
        await roles_scraper.run()
        
        # Display results
        results = roles_scraper.get_results()
        print(f"\nScraped {len(results)} roles from HackerRank.\n")
        
        if results:
            # Export to CSV
            export_to_csv(results, "hackerrank_roles.csv")
            
            # Show snippet
            for res in results[:3]:
                print(f"- {res.name} [{res.category}]")
                print(f"  Skills: {', '.join(res.skills[:5])}")
                print(f"  Link: {res.link}\n")

if __name__ == "__main__":
    asyncio.run(main())
