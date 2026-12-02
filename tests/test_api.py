import requests

def test_get():
    r = requests.get(url='https://api.practicesoftwaretesting.com/products', timeout=10)
    assert r.status_code == 200
    assert r.json()['total'] > 0
    assert r.json()['data'][0]['name'] is not None
    assert r.json()['data'][0]['price'] is not None