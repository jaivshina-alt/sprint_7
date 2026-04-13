import random
import string
import requests

from urls import SERVICE_URL, CREATE_COURIER_PATH, LOGIN_COURIER_PATH


def generate_random_string(length):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def generate_courier_payload():
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10)
    }


def create_courier(payload):
    return requests.post(SERVICE_URL + CREATE_COURIER_PATH, json=payload)



def login_courier(payload):
    return requests.post(SERVICE_URL + LOGIN_COURIER_PATH, json=payload)



def get_courier_id(payload):
    response = login_courier({
        "login": payload["login"],
        "password": payload["password"]
    })
    return response.json().get("id")



def delete_courier(courier_id):
    if courier_id:
        return requests.delete(f'{SERVICE_URL}{CREATE_COURIER_PATH}/{courier_id}')
