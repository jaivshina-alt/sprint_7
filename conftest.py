import pytest
from helpers import generate_courier_payload, create_courier, get_courier_id, delete_courier


@pytest.fixture
def courier():
    payload = generate_courier_payload()
    create_courier(payload)
    courier_id = get_courier_id(payload)
    yield payload, courier_id
    delete_courier(courier_id)
