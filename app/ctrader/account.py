import requests
from app.ctrader.token_manager import load_tokens


class AccountManager:

    def __init__(self):
        self.tokens = load_tokens()

    def get_accounts(self):

        url = "https://openapi.ctrader.com/api/accounts"

        headers = {
            "Authorization": f"Bearer {self.tokens['access_token']}"
        }

        response = requests.get(url, headers=headers)

        print("Status Code:", response.status_code)
        print("Response:")
        print(response.text)

        return response.text