import requests

API_URL = "https://api.practicesoftwaretesting.com"

response = requests.get(f"{API_URL}/products", timeout=10)

print("Status code:", response.status_code)

body = response.json()
print("Total products:", body["total"])
