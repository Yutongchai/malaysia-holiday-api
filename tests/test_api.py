from datetime import date

import pytest
from fastapi.testclient import TestClient

from app import core
from app.main import app
from tests.google_2027 import HOLIDAYS

client = TestClient(app)


def get(path, **params):
    return client.get(path, params=params)


@pytest.mark.parametrize("day,states", HOLIDAYS)
def test_2027_matches_second_source(day, states):
    missing = [s for s in states if not core.check_day(s, date.fromisoformat(day))["is_holiday"]]
    assert missing == []


@pytest.mark.parametrize("state", ["KDH", "KTN", "TRG"])
def test_friday_saturday_weekend(state):
    assert core.check_day(state, date(2027, 7, 2))["is_weekend"]  # Friday
    assert not core.check_day(state, date(2027, 7, 4))["is_weekend"]  # Sunday


def test_saturday_sunday_weekend():
    assert not core.check_day("SGR", date(2027, 7, 2))["is_weekend"]
    assert core.check_day("SGR", date(2027, 7, 4))["is_weekend"]


def test_johor_weekend_changed_in_2025():
    assert core.check_day("JHR", date(2024, 7, 5))["is_weekend"]  # Friday
    assert not core.check_day("JHR", date(2025, 7, 4))["is_weekend"]


def test_replacement_holiday():
    body = get("/check", state="KUL", date="2027-02-08").json()
    assert body["is_holiday"] and not body["is_working_day"]


def test_list_one_month():
    body = get("/holidays", state="KUL", year=2027, month=3).json()
    assert [h["date"] for h in body["holidays"]] == ["2027-03-10", "2027-03-11"]


def test_count_and_add_working_days_agree():
    # 8 to 12 March 2027: Wednesday and Thursday are Hari Raya.
    body = get("/workdays", state="KUL", start="2027-03-08", end="2027-03-12").json()
    assert body["working_days"] == 3
    body = get("/workdays/add", state="KUL", date="2027-03-09", days=1).json()
    assert body["result"] == "2027-03-12"
    body = get("/workdays/add", state="KUL", date="2027-03-12", days=-1).json()
    assert body["result"] == "2027-03-09"


@pytest.mark.parametrize(
    "path,params,status",
    [
        ("/holidays", {"state": "XXX", "year": 2027}, 422),
        ("/holidays", {"year": 2027}, 422),
        ("/holidays", {"state": "KUL", "year": 1900}, 400),
        ("/holidays", {"state": "KUL", "year": 99999}, 400),
        ("/check", {"state": "KUL", "date": "2027-02-30"}, 422),
        ("/workdays", {"state": "KUL", "start": "2027-03-02", "end": "2027-03-01"}, 400),
        ("/workdays/add", {"state": "KUL", "date": "2030-12-31", "days": 5}, 400),
    ],
)
def test_bad_input(path, params, status):
    assert client.get(path, params=params).status_code == status


def test_home_goes_to_docs():
    response = client.get("/", follow_redirects=False)
    assert response.headers["location"] == "/docs"


def test_other_websites_may_call():
    response = client.get("/states", headers={"Origin": "https://example.com"})
    assert response.headers["access-control-allow-origin"] == "*"
    assert "access-control-allow-credentials" not in response.headers
