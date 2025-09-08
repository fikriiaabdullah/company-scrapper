import requests
from bs4 import BeautifulSoup
import json

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/127.0.0.0 Safari/537.36",
    "Referer": "https://www.indonetwork.co.id/",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCIsImN0eSI6IkpXVCJ9.eyJ1c2VyX2lkIjoiMTQ3MDY5OCIsImVtYWlsIjoidGhpbW90eXBhc2NhbDk4NkBnbWFpbC5jb20iLCJjb21wYW55X2lkIjoiMTQ1MTQ2MyIsIm5iZiI6MTc1NzIzNDA5MywiZXhwIjoxNzU5ODI2MDkzLCJpYXQiOjE3NTcyMzQwOTMsImlzcyI6ImluZG9uZXR3b3JrLmNvLmlkIiwiYXVkIjoiaW5kb25ldHdvcmsuY28uaWQifQ.w-82b9anj60hjeU22a-lthR_wT8Z-G3NWIFRG1b2pog",
}

url = "https://www.indonetwork.co.id/search?q=computer&type=produk"
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.content, 'html.parser')

content_div = soup.find('div', class_='main-list')
id_telephone = []

all_elements = content_div.find_all(['a', 'button'])

current_product = None

for element in all_elements:
    if element.name == 'a':
        href = element.get('href', '')
        text = element.text.strip()

        if '/product/' in href and text and 'Personal Computer' in text:
            current_product = text
            print(f"Found product: {current_product}")

    elif element.name == 'button':
        data_id = element.get('data-id')
        data_text = element.get('data-text')
        data_type = element.get('data-type')

        if data_id and data_type in ['phone', 'wa'] and current_product:
            item = {
                "product_title": current_product,
                "contact_type": data_type,
                "data-id": data_id,
                "data-text": data_text,
                "data-type": data_type,
            }
            id_telephone.append(item)


products_dict = {}
for item in id_telephone:
    product_title = item['product_title']
    if product_title not in products_dict:
        products_dict[product_title] = {
            "product_title": product_title,
            "contacts": []
        }

    products_dict[product_title]["contacts"].append({
        "type": item['contact_type'],
        "data-id": item['data-id'],
        "data-text": item['data-text']
    })

final_data = list(products_dict.values())

with open("id_telephone.json", "w", encoding="utf-8") as f:
    json.dump(final_data, f, indent=4, ensure_ascii=False)

print(f"Data saved to id_telephone.json - Total products: {len(final_data)}")
print(f"Total contact entries: {len(id_telephone)}")