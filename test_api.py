import requests

base = 'http://localhost:8000/api/v1'

# Test categories
r = requests.get(f'{base}/categories/')
print('Categories status:', r.status_code)
if r.status_code == 200:
    data = r.json()
    print('Categories count:', len(data))
    if data:
        print('Sample category:', data[0])

# Test clothing
r = requests.get(f'{base}/clothing/')
print('Clothing status:', r.status_code)
if r.status_code == 200:
    data = r.json()
    print('Clothing count:', len(data))
    if data:
        print('Sample product:', data[0]['name'], data[0]['type'])