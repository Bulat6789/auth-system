import requests

response = requests.post('http://127.0.0.1:8000/api/register/', json={
    "email": "test@example.com",
    "first_name": "Иван", 
    "last_name": "Петров",
    "middle_name": "Сергеевич",
    "password": "password123",
    "password_confirm": "password123"
})
print(response.json())