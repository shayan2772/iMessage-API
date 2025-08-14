import requests
import json

BASE_URL = 'http://0.0.0.0:8001'

def get_token(username: str, password: str) -> str:
    """Get authentication token from the API."""
    response = requests.post(
        f'{BASE_URL}/token',
        data={'username': username, 'password': password}
    )
    if response.status_code == 200:
        return response.json()['access_token']
    else:
        raise Exception(f'Failed to get token: {response.text}')

def send_message(token: str, phone: str, message: str) -> dict:
    """Send an iMessage using the API."""
    headers = {'Authorization': f'Bearer {token}'}
    response = requests.post(
        f'{BASE_URL}/send',
        headers=headers,
        json={'phone': phone, 'message': message}
    )
    return response.json()

def main():
    # Get authentication token using test credentials
    try:
        token = get_token('testuser', 'testpass')
        print('Successfully obtained authentication token')
        
        # Send a test message
        phone = input('Enter phone number to send message to: ')
        message = input('Enter message to send: ')
        
        result = send_message(token, phone, message)
        print(f'Message sending result: {json.dumps(result, indent=2)}')
        
    except Exception as e:
        print(f'Error: {str(e)}')

if __name__ == '__main__':
    main()