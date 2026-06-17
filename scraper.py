import requests
from bs4 import BeautifulSoup
import json

def fetch_page(url):    
    response = requests.get(url)
    if response.status_code == 200:
        return response.text
    else:
        print(f"Failed to fetch page: {response.status_code}")
        return None

def parse_quotes(html):    
    soup = BeautifulSoup(html, 'html.parser')

    quotes_data=[]

    soup_quotes = soup.find_all('div', class_='quote')

    for quote in soup_quotes:
        text= quote.find('span', class_='text').text.strip()
        author= quote.find('small', class_='author').text.strip()

        quotes_data.append({
            'text': text,
            'author': author
        })

    return quotes_data
    
def save_to_json(data, filename):

    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)

    print(f"Data saved to {filename}")

def main():
    url = 'https://quotes.toscrape.com/'

    print("--- Quote Scraper ---")
 
    print("\nStep 1: Fetching webpage...")
    html = fetch_page(url)

    if html is None:
        print("Exiting due to fetch error.")
        return
    
    print("\nStep 2: Parsing quotes...")
    quotes = parse_quotes(html)
    print(f"Found {len(quotes)} quotes!")
    
    print("\nStep 3: Saving to JSON...")
    save_to_json(quotes, 'quotes.json')
    
    print("\nDone! Check quotes.json for your results.")
 
if __name__ == "__main__":
    main()