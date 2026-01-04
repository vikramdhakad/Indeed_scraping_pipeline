import asyncio
from playwright.async_api import async_playwright
import datetime
import time

class Web_Scraper():
    def __init__(self, keyword, location, timestamps):
        self.keyword = keyword
        self.location = location
        self.timestamps = timestamps

    async def indeed(self):
        print("Start the project Idea from here.")
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=False)
            context = await browser.new_context(
                extra_http_headers={
                    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
                    "Accept-Language": "en-US,en;q=0.9",
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                    "Referer": "https://www.google.com/",
                    "sec-ch-ua": '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
                }
            )
            page = await context.new_page()
            await page.goto(f"https://in.indeed.com/jobs?q={self.keyword}&l={self.location}&ts={self.timestamps}&from=searchOnHP&rq=1&rsIdx=0&newcount=1122&fromage=last")
            await page.wait_for_timeout(10_000)
            print(await page.title())
            await browser.close()

current_datetime = datetime.datetime.now()
timestamp = current_datetime.timestamp()
temps = round(timestamp)
first = Web_Scraper("data engineer","Remote",temps)

asyncio.run(first.indeed())

# current_datetime = datetime.datetime.now()
# timestamp = current_datetime.timestamp()
# temps = round(timestamp)
# keywords = 'data engineer'

# async def main(keywords, tim):
#     async with async_playwright() as p:
#         browser = await p.chromium.launch(headless=True)
#         context = await browser.new_context(
#             extra_http_headers={
#                 "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
#                 "Accept-Language": "en-US,en;q=0.9",
#                 "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
#                 "Referer": "https://www.google.com/",
#                 "sec-ch-ua": '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
#             }
#         )
#         current_datetime = datetime.datetime.now()
#         timestamp = current_datetime.timestamp()
#         temps = round(timestamp)
#         keyword = 'data engineer'
#         page = await context.new_page()
#         await page.goto(f"https://in.indeed.com/jobs?q={keyword}&l=Remote&ts={temps}&from=searchOnHP&rq=1&rsIdx=0&newcount=1122&fromage=last")
#         print(await page.title())
#         await browser.close()

# asyncio.run(main())