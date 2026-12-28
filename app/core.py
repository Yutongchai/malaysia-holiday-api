"""Holiday and working-day rules for Malaysia, built on the `holidays` package."""

from datetime import date, timedelta
from functools import lru_cache

import holidays

MIN_YEAR = 2015
MAX_YEAR = 2030

STATES = {
    "JHR": "Johor",
    "KDH": "Kedah",
    "KTN": "Kelantan",
    "MLK": "Melaka",
    "NSN": "Negeri Sembilan",
    "PHG": "Pahang",
    "PNG": "Pulau Pinang",
    "PRK": "Perak",
    "PLS": "Perlis",
    "SGR": "Selangor",
    "TRG": "Terengganu",
    "SBH": "Sabah",
    "SWK": "Sarawak",
    "KUL": "Kuala Lumpur",
    "LBN": "Labuan",
    "PJY": "Putrajaya",
}


@lru_cache(maxsize=None)
def _calendar(state: str):
    return holidays.MY(
        subdiv=state,
        years=range(MIN_YEAR, MAX_YEAR + 1),
        expand=False,
        language="en_US",
    )


def _check_year(day: date) -> None:
    if not MIN_YEAR <= day.year <= MAX_YEAR:
        raise ValueError(f"Only years {MIN_YEAR} to {MAX_YEAR} are supported.")


def _entry(day: date, name: str) -> dict:
    return {
        "date": day.isoformat(),
        "weekday": day.strftime("%A"),
        "name": name,
        # The package marks dates that still depend on moon sighting or an announcement.
        "estimated": "estimated" in name,
    }


def list_holidays(state: str, year: int, month: int | None = None) -> list[dict]:
    _check_year(date(year, 1, 1))
    return [
        _entry(day, name)
        for day, name in sorted(_calendar(state).items())
        if day.year == year and (month is None or day.month == month)
    ]


def check_day(state: str, day: date) -> dict:
    _check_year(day)
    calendar = _calendar(state)
    name = calendar.get(day)
    weekend = calendar.is_weekend(day)
    return {
        "date": day.isoformat(),
        "weekday": day.strftime("%A"),
        "is_weekend": weekend,
        "is_holiday": name is not None,
        "holiday": name,
        "is_working_day": name is None and not weekend,
    }


def count_working_days(state: str, start: date, end: date) -> int:
    """Count working days from start to end, including both."""
    _check_year(start)
    _check_year(end)
    if end < start:
        raise ValueError("end must not be before start.")
    calendar = _calendar(state)
    return sum(
        calendar.is_working_day(start + timedelta(days=offset))
        for offset in range((end - start).days + 1)
    )


def add_working_days(state: str, start: date, days: int) -> date:
    """Move `days` working days from start (negative goes back). start is not counted."""
    _check_year(start)
    calendar = _calendar(state)
    step = timedelta(days=1 if days >= 0 else -1)
    current, remaining = start, abs(days)
    while remaining:
        current += step
        _check_year(current)
        if calendar.is_working_day(current):
            remaining -= 1
    return current
