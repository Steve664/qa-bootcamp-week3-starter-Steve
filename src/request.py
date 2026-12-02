import requests 

r = requests.get(url='https://api.practicesoftwaretesting.com/products', timeout=10)
print(f"Status Code: {r.status_code}")
print(f"Total products: {r.json()['total']}")
print(f"First product name: {r.json()['data'][0]['name']}")
print(f"First product price: {r.json()['data'][0]['price']}")
print(f"First product ID: {r.json()['data'][0]['id']}")