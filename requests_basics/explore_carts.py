import requests

API_URL = "https://api.practicesoftwaretesting.com"

# Where are the product ids?
products = requests.get(f"{API_URL}/products", timeout=10).json()
first = products["data"][0]
print("First product id:", first["id"], "| name:", first["name"])

# Create a cart
r = requests.post(f"{API_URL}/carts", timeout=10)
print("\nPOST /carts ->", r.status_code, r.text)
cart_id = r.json()["id"]

# Add a product
r = requests.post(f"{API_URL}/carts/{cart_id}", json={"product_id": first["id"], "quantity": 2}, timeout=10)
print("\nPOST /carts/{id} with quantity ->", r.status_code, r.text)

# Look at the cart
r = requests.get(f"{API_URL}/carts/{cart_id}", timeout=10)
print("\nGET /carts/{id} ->", r.status_code, r.text[:600])

# Missing quantity
r = requests.post(f"{API_URL}/carts/{cart_id}", json={"product_id": first["id"]}, timeout=10)
print("\nPOST /carts/{id} without quantity ->", r.status_code, r.text)

# Delete the cart, then check it's gone
r = requests.delete(f"{API_URL}/carts/{cart_id}", timeout=10)
print("\nDELETE /carts/{id} ->", r.status_code, r.text)
r = requests.get(f"{API_URL}/carts/{cart_id}", timeout=10)
print("GET after delete ->", r.status_code, r.text)
