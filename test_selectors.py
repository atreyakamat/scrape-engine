import asyncio
from playwright.async_api import async_playwright

async def test_selectors():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        
        # Test directory page
        print("--- Directory Page ---")
        await page.goto("https://www.hackerrank.com/roles-directory/#roles", wait_until="networkidle")
        await asyncio.sleep(2)
        
        # Look for role cards
        # Role cards might be links with certain class
        cards = await page.query_selector_all("a[href*='/roles-directory/']")
        print(f"Found {len(cards)} role cards")
        
        if cards:
            for card in cards[:3]:
                text = await card.inner_text()
                href = await card.get_attribute("href")
                print(f"Role: {text.strip().split('\n')[0]} | Link: {href}")

        # Test specific role page
        print("\n--- Detail Page (Front-end Developer React) ---")
        await page.goto("https://www.hackerrank.com/roles-directory/front-end-developer-react/", wait_until="networkidle")
        await asyncio.sleep(2)
        
        # Role name
        name_elem = await page.query_selector("h1")
        name = await name_elem.inner_text() if name_elem else "Not found"
        print(f"Role Name: {name.strip()}")
        
        # Category (often near the title or in a breadcrumb)
        # Check for skills list
        # Skills are often in a list or specific div
        skills_elements = await page.query_selector_all(".skill-badge") # Speculative
        if not skills_elements:
            skills_elements = await page.query_selector_all("div[class*='skill']")
            
        print(f"Found {len(skills_elements)} potential skill elements")
        for i, skill in enumerate(skills_elements[:5]):
             print(f"Skill {i}: {await skill.inner_text()}")

        # Description
        desc_elem = await page.query_selector("p") # Speculative
        print(f"First P text: {(await desc_elem.inner_text())[:100] if desc_elem else 'None'}")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(test_selectors())
