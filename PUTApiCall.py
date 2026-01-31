import requests

head = {
    'Accept' : 'text/plain',
    'Content-Type':'application/json'
}

raw_Data = {
    "id": 220,
    "title": "dheru",
    "dueDate": "2026-01-31T05:15:14.244Z",
    "completed": True
}

response=requests.put('https://fakerestapi.azurewebsites.net/api/v1/Activities/2',headers=head, json=raw_Data)

print(response.json())