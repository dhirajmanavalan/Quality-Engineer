import requests

params = {
    'page': 2,
    'per_page': 1
}

url = 'https://gorest.co.in/public/v2/users'

response = requests.get(url=url,params=params)

print(response.json())
