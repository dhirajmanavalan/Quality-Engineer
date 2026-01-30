import requests

head = {
    'Accept' : 'text/plain',
    'Content-Type' : 'application/json'
}

request_payload = {
    "id": 1,
    "title": "Dhee",
    "dueDate": "2026-01-30T11:25:49.231Z",
    "completed": True
}

response = requests.post("https://fakerestapi.azurewebsites.net/api/v1/Activities",headers=head , json=request_payload)

print(response.status_code)
print(response.json())

assert response.status_code == 200

assert request_payload['id'] == 1