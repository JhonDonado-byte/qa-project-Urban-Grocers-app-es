import requests
import configuration
import data


def post_new_client_kit(kit_body, auth_token):
    return requests.post(
        configuration.URL_SERVICE.rstrip('/') + configuration.KITS_PATH,
        json=kit_body,
        timeout=20,
        headers={
            "Authorization": f"Bearer {auth_token}"
        }
    )

def post_new_user(user_body):
    return requests.post(
        configuration.URL_SERVICE.rstrip('/') + configuration.CREATE_USER_PATH,
        json=user_body,
        timeout=20,
        headers=data.headers
    )