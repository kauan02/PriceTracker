import requests
from bs4 import BeautifulSoup
from typing import Optional
from ..models.product import Product

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                  'AppleWebKit/537.36 (KHTML, like Gecko) '
                  'Chrome/91.0.4472.124 Safari/537.36'
}

def product_kbm(url: str) -> Optional[Product]:
    try:
        print(f"Searching URL: {url}")
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        name_tag = soup.find('h1', class_="text-sm desktop:text-xl text-black-800 font-bold desktop:font-bold")
        price_tag = soup.find('h4', class_="text-4xl text-secondary-500 font-bold transition-all duration-500")
        rating_div = soup.find('div', attrs={'data-testid': 'ratingStars'})
        image_tag = soup.find('img', attrs={'data-testid': 'main-image'})
        
        name_text = name_tag.text.strip() if name_tag else None
        price_text = price_tag.text.strip() if price_tag else None
        rating_text = rating_div['aria-label'] if rating_div else "No rating"
        
        image_url = image_tag['src'] if image_tag else None
        
        if not name_text or not price_text:
            print("Could not find name or price. Has the site layout changed?")
            return None
        
        product = Product(
            name = name_text,
            price_text = price_text,
            rating_text = rating_text,
            image_url = image_url,
            product_url = url
        )
        
        return product
    
    except requests.RequestException as e:
        print(f"Network error while fetching URL: {e}")
        return None
    except Exception as e:
        print(f"Unexpected error while parsing HTML: {e}")
        return None

if __name__ == "__main__":
    
    TEST_URL = "https://www.kabum.com.br/produto/461376/placa-mae-asus-tuf-gaming-a620m-plus-amd-am5-matx-ddr5-preto-90mb1ez0-m0eay0"
    
    test_product = product_kbm(TEST_URL)
    
    if test_product:
        print("\n--- SUCCESS! PRODUCT FOUND ---")
        
        print(test_product) 
        
        print("\n--- CALCULATED DATA ---")
        print(f"Price (float): {test_product.price_float}")
        print(f"Rating (float): {test_product.rating_score}")
        
        print("\n--- DICTIONARY ---")
        print(test_product.to_dict())
        
    else:
        print("\n--- FAILURE! Product not found. ---")
        print("Check your selectors (classes) or the URL.")