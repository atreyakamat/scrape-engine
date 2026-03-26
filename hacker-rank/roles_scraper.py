import sys
import os
# Allow imports from parent directory (core)
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.base_scraper import BaseScraper
from .models import Role
from bs4 import BeautifulSoup
import asyncio

class RolesScraper(BaseScraper):
    def __init__(self, page):
        super().__init__(page)
        self.results = []

    async def run(self, url="https://www.hackerrank.com/roles-directory/#roles"):
        print(f"Scraping Roles Directory: {url}")
        await self.page.goto(url, wait_until="networkidle")
        await asyncio.sleep(3)
        
        content = await self.page.content()
        soup = BeautifulSoup(content, "html.parser")
        
        roles_to_scrape = []
        
        # Look for "All roles" heading
        all_roles_heading = soup.find(lambda tag: tag.name == "h2" and "All roles" in tag.text)
        if all_roles_heading:
            # The div after it contains the roles grouped by h3 categories
            roles_container = all_roles_heading.find_next("div", class_="roles_directory-content-nav")
            if not roles_container:
                 # Try finding any container after it
                 roles_container = all_roles_heading.find_next("div")
            
            if roles_container:
                current_category = "General"
                # Iterate through children (h3 for category, a for roles)
                for element in roles_container.find_all(["h3", "a"]):
                    if element.name == "h3":
                        current_category = element.get_text(strip=True)
                    elif element.name == "a":
                        href = element.get('href')
                        if href and "/roles-directory/" in href:
                            role_name = element.get_text(strip=True)
                            full_link = href if href.startswith("http") else "https://www.hackerrank.com" + href
                            roles_to_scrape.append({
                                "name": role_name,
                                "category": current_category,
                                "link": full_link
                            })

        print(f"Found {len(roles_to_scrape)} roles to scrape detail.")

        # 2. Scrape detail for each role
        for i, role_info in enumerate(roles_to_scrape):
            # No limit, scrape all
            
            print(f"Scraping detail ({i+1}/{len(roles_to_scrape)}): {role_info['name']}")
            try:
                await self.page.goto(role_info['link'], wait_until="networkidle")
                await asyncio.sleep(1)
                
                detail_content = await self.page.content()
                detail_soup = BeautifulSoup(detail_content, "html.parser")
                
                # Description
                desc_texts = []
                paragraphs = detail_soup.find_all("p")
                for p in paragraphs:
                    text = p.get_text(strip=True)
                    # Ignore cookie/short text
                    if len(text) > 60 and "cookies" not in text.lower():
                        desc_texts.append(text)
                description = " ".join(desc_texts[:3]) # Top 3 paragraphs
                
                # Skills
                skills = []
                skills_header = detail_soup.find(lambda tag: tag.name == "h2" and "Skills" in tag.text)
                if skills_header:
                    skill_list = skills_header.find_next_sibling("ul")
                    if skill_list:
                        skills = [li.get_text(strip=True) for li in skill_list.find_all("li")]
                
                self.results.append(Role(
                    name=role_info['name'],
                    category=role_info['category'],
                    description=description,
                    skills=skills,
                    link=role_info['link']
                ))
            except Exception as e:
                print(f"Error scraping {role_info['name']}: {e}")

    def get_results(self):
        return self.results
