import requests

BASE_URL = 'http://127.0.0.1:8787/dar/user/queryUser'

data = {
    'user_id': "123839387391912"
}

response = requests.post(BASE_URL, data=data, timeout=10)

print('Status Code: ', response.status_code)
print('Response: ', response.json())