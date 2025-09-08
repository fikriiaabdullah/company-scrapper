import json
import requests
import db_service
import time

db_service.init_db()

with open("id_telephone.json", "r", encoding="utf-8") as f:
    data = json.load(f)

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/127.0.0.0 Safari/537.36",
    "Referer": "https://www.indonetwork.co.id/",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCIsImN0eSI6IkpXVCJ9.eyJ1c2VyX2lkIjoiMTQ3MDY5OCIsImVtYWlsIjoidGhpbW90eXBhc2NhbDk4NkBnbWFpbC5jb20iLCJjb21wYW55X2lkIjoiMTQ1MTQ2MyIsIm5iZiI6MTc1NzIzNDA5MywiZXhwIjoxNzU5ODI2MDkzLCJpYXQiOjE3NTcyMzQwOTMsImlzcyI6ImluZG9uZXR3b3JrLmNvLmlkIiwiYXVkIjoiaW5kb25ldHdvcmsuY28uaWQifQ.w-82b9anj60hjeU22a-lthR_wT8Z-G3NWIFRG1b2pog",
    "Content-Type": "application/json",
    "X-Requested-With": "XMLHttpRequest"
}

url = "https://www.indonetwork.co.id/ajax"

for product in data:
    product_title = product.get("product_title", "Unknown Product")
    contacts = product.get("contacts", [])

    print(f"Processing: {product_title}")

    for contact in contacts:
        contact_type = contact.get("type")
        data_id = contact.get("data-id")
        data_text = contact.get("data-text")

        if not all([contact_type, data_id, data_text]):
            print(f"  Skipping incomplete contact data: {contact}")
            continue

        payload = {
            "url": "leads/ajax",
            "id": data_id,
            "text": data_text,
            "type": contact_type
        }

        try:
            print(f"  Requesting {contact_type} contact...")
            resp = requests.post(url, json=payload, headers=headers, timeout=10)

            if resp.status_code == 200:
                print(f"  Response: {resp.text}")

                try:
                    db_service.insert_data(resp.text, product_title, contact_type)
                    print(f"  ✓ Saved {contact_type} for {product_title}")
                except Exception as db_error:
                    print(f"  ✗ Database error: {db_error}")

            else:
                print(f"  ✗ HTTP Error {resp.status_code}: {resp.text}")

        except requests.exceptions.RequestException as e:
            print(f"  ✗ Request error: {e}")
        except Exception as e:
            print(f"  ✗ Unexpected error: {e}")

        time.sleep(1)

    print("-" * 60)
