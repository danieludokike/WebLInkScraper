from scraper import LinkScraper


url = input("Enter the url: ")
link_scraper = LinkScraper(url)

link_scraper.run_scraper()