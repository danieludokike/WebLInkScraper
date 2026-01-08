import requests
from bs4 import BeautifulSoup


class LinkScraper:
    def __init__(self, url):
        self.url = url 
    
    
    def run_scraper(self):
        target_url = self.url
        try:
            response = requests.get(target_url, timeout=10)
            response.raise_for_status() # should there be any http error
            
            soup = BeautifulSoup(response.text, "html.parser")
            page_title = soup.title.string.strip() if soup.title else "Not title Found"
            
            
            found_links = []
            for html_tag in soup.find_all("a", href=True):
                link = html_tag["href"]
                
                # Confirm that links exists
                if link.startswith("http"):
                    found_links.append(link)
            unique_links = list(dict.fromkeys(found_links))
            
            final_links = unique_links[:20]
            
            # Saving to file
            with open("link_outputs.txt", "w", encoding="utf-8") as file:
                file.write(f"Website URL: {self.url}\n")
                file.write(f"Page title: {page_title}\n")
                for final_link in final_links:
                    file.write(f"{final_link}\n")
            print("Success saved links")
        except requests.exceptions.RequestException as e:
            print(f"connection ERror: {e}")
                