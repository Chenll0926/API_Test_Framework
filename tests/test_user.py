import requests
import pytest

BASE_URL = 'http://127.0.0.1:8787'

@pytest.mark.parametrize(
    'user_id, except_code',
    [
        ("123839387391912", 200),
        ("999999", 9001),
        ("", 9001),
        ("@#$%", 9001),
    ]
)

def test_user_query(user_id, except_code):
    response = requests.post(f'{BASE_URL}/dar/user/queryUser', 
                            data={'user_id': user_id},
                            timeout=10)


    assert response.status_code == 200
    assert response.json()['msg_code'] == except_code