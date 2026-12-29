import pytest
import requests
from config.settings import API_BASE_URL

BOOKING_PAYLOAD = {
    "firstname": "Jim",
    "lastname": "Brown",
    "totalprice": 111,
    "depositpaid": True,
    "bookingdates": {"checkin": "2026-01-01", "checkout": "2026-01-05"},
    "additionalneeds": "Breakfast",
}


@pytest.fixture
def booking_id():
    response = requests.post(f"{API_BASE_URL}/booking", json=BOOKING_PAYLOAD)
    assert response.status_code == 200
    new_id = response.json()["bookingid"]
    yield new_id
    requests.delete(f"{API_BASE_URL}/booking/{new_id}")


def test_create_booking_returns_id():
    response = requests.post(f"{API_BASE_URL}/booking", json=BOOKING_PAYLOAD)
    assert response.status_code == 200
    body = response.json()
    assert "bookingid" in body
    assert body["booking"]["firstname"] == "Jim"
    requests.delete(f"{API_BASE_URL}/booking/{body['bookingid']}")


def test_get_booking_returns_details(booking_id):
    response = requests.get(f"{API_BASE_URL}/booking/{booking_id}")
    assert response.status_code == 200
    body = response.json()
    assert body["lastname"] == "Brown"
    assert body["totalprice"] == 111


def test_get_missing_booking_returns_404():
    response = requests.get(f"{API_BASE_URL}/booking/999999999")
    assert response.status_code == 404
