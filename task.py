import requests
from bs4 import BeautifulSoup
from datetime import datetime
import time

def scrape_bbc_news():
    """
    Scrape top headlines from BBC News
    """
    print("Starting BBC News scraper...")
    print("-" * 50)
    
    # URL to scrape
    url = "https://www.bbc.com/news"
    
    # Set headers to mimic a browser request
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        # Step 1: Fetch the HTML content
        print(f"Fetching content from {url}...")
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raise an error for bad status codes
        print("✓ Successfully fetched the webpage!\n")
        
        # Step 2: Parse HTML with BeautifulSoup
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Step 3: Find headlines (BBC uses h2 tags for headlines)
        headlines = []
        
        # Look for h2 tags with headlines
        for h2 in soup.find_all('h2'):
            headline_text = h2.get_text(strip=True)
            if headline_text and len(headline_text) > 10:  # Filter out short/empty text
                headlines.append(headline_text)
        
        # Remove duplicates while preserving order
        headlines = list(dict.fromkeys(headlines))
        
        # Step 4: Display headlines
        print(f"Found {len(headlines)} unique headlines:\n")
        for i, headline in enumerate(headlines[:20], 1):  # Show top 20
            print(f"{i}. {headline}")
        
        # Step 5: Save to file
        filename = f"news_headlines_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"BBC News Headlines\n")
            f.write(f"Scraped on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Source: {url}\n")
            f.write("=" * 70 + "\n\n")
            
            for i, headline in enumerate(headlines, 1):
                f.write(f"{i}. {headline}\n")
        
        print(f"\n✓ Headlines saved to '{filename}'")
        return headlines
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Error fetching the webpage: {e}")
        return []
    except Exception as e:
        print(f"✗ An error occurred: {e}")
        return []


def scrape_reuters_news():
    """
    Scrape top headlines from Reuters
    """
    print("\nStarting Reuters scraper...")
    print("-" * 50)
    
    url = "https://www.reuters.com"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    try:
        print(f"Fetching content from {url}...")
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        print("✓ Successfully fetched the webpage!\n")
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        headlines = []
        
        # Reuters uses various heading tags
        for tag in soup.find_all(['h2', 'h3']):
            headline_text = tag.get_text(strip=True)
            if headline_text and len(headline_text) > 10:
                headlines.append(headline_text)
        
        headlines = list(dict.fromkeys(headlines))
        
        print(f"Found {len(headlines)} unique headlines:\n")
        for i, headline in enumerate(headlines[:20], 1):
            print(f"{i}. {headline}")
        
        filename = f"reuters_headlines_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"Reuters Headlines\n")
            f.write(f"Scraped on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Source: {url}\n")
            f.write("=" * 70 + "\n\n")
            
            for i, headline in enumerate(headlines, 1):
                f.write(f"{i}. {headline}\n")
        
        print(f"\n✓ Headlines saved to '{filename}'")
        return headlines
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Error fetching the webpage: {e}")
        return []
    except Exception as e:
        print(f"✗ An error occurred: {e}")
        return []


def scrape_the_guardian():
    """
    Scrape top headlines from The Guardian
    """
    print("\nStarting The Guardian scraper...")
    print("-" * 50)
    
    url = "https://www.theguardian.com/international"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    try:
        print(f"Fetching content from {url}...")
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        print("✓ Successfully fetched the webpage!\n")
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        headlines = []
        
        for tag in soup.find_all(['h3', 'h2']):
            headline_text = tag.get_text(strip=True)
            if headline_text and len(headline_text) > 10:
                headlines.append(headline_text)
        
        headlines = list(dict.fromkeys(headlines))
        
        print(f"Found {len(headlines)} unique headlines:\n")
        for i, headline in enumerate(headlines[:20], 1):
            print(f"{i}. {headline}")
        
        filename = f"guardian_headlines_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"The Guardian Headlines\n")
            f.write(f"Scraped on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Source: {url}\n")
            f.write("=" * 70 + "\n\n")
            
            for i, headline in enumerate(headlines, 1):
                f.write(f"{i}. {headline}\n")
        
        print(f"\n✓ Headlines saved to '{filename}'")
        return headlines
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Error fetching the webpage: {e}")
        return []
    except Exception as e:
        print(f"✗ An error occurred: {e}")
        return []


def main():
    """
    Main function to run the news scraper
    """
    print("\n" + "=" * 50)
    print("       NEWS HEADLINES WEB SCRAPER")
    print("=" * 50 + "\n")
    
    print("Select a news source to scrape:")
    print("1. BBC News")
    print("2. Reuters")
    print("3. The Guardian")
    print("4. All sources")
    print("0. Exit")
    
    choice = input("\nEnter your choice (0-4): ").strip()
    
    if choice == '1':
        scrape_bbc_news()
    elif choice == '2':
        scrape_reuters_news()
    elif choice == '3':
        scrape_the_guardian()
    elif choice == '4':
        scrape_bbc_news()
        time.sleep(2)  # Be polite with requests
        scrape_reuters_news()
        time.sleep(2)
        scrape_the_guardian()
    elif choice == '0':
        print("\nExiting... Goodbye!")
        return
    else:
        print("\n✗ Invalid choice! Please try again.")
        return
    
    print("\n" + "=" * 50)
    print("Scraping completed!")
    print("=" * 50)


if __name__ == "__main__":
    main()