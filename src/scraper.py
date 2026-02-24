import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

# Real estate sites usually require a 'category' in the URL
# Example: https://www.zameen.com/Homes/Lahore-1-1.html (Category/City-ID-Page)
cities = {
    "Lahore": "Lahore-1",
    "Karachi": "Karachi-2",
    "Islamabad": "Islamabad-3"
}

results = []

for city_name, city_slug in cities.items():
    for page in range(1,30):   # Adjust if website allowsfor page in range(1,30):   # Adjust if website allows  # Start small to test
        # Note the common URL structure: /Homes/City-ID-Page.html
        url = f"https://www.zameen.com/Homes/{city_slug}-{page}.html"
        print(f"Scraping: {url}")
        
        try:
            resp = requests.get(url, headers=headers, timeout=10)
            soup = BeautifulSoup(resp.text, "html.parser")
            
          
            cards = soup.find_all("li", role="article") 
            
            for card in cards:
                try:
                    # Using select_one (CSS selectors) is often more robust
                    title = card.select_one('h2').text.strip() if card.select_one('h2') else "N/A"
                    price = card.select_one('span[aria-label="Price"]').text.strip() if card.select_one('span[aria-label="Price"]') else "N/A"
                    location = card.select_one('div[aria-label="Location"]').text.strip() if card.select_one('div[aria-label="Location"]') else "N/A"
                    
                    results.append({
                        "Title": title,
                        "Price": price,
                        "Location": location,
                        "City": city_name
                    })
                except Exception as e:
                    continue
                    
        except Exception as e:
            print(f"Error connecting to {url}: {e}")
        
        time.sleep(3) 

if results:
    df = pd.DataFrame(results)
    df.to_csv("zameen_listings.csv", index=False)
    print(f"Success! Saved {len(results)} listings to zameen_listings.csv")
else:
    print("No data found. Check if the website has changed its layout or blocked the request.")