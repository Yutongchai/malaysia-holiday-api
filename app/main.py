"""HTTP layer. Run with: uvicorn app.main:app --reload"""

from datetime import date
from enum import Enum

from fastapi import FastAPI, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, RedirectResponse

from app import core

app = FastAPI(
    title="Malaysia Holiday API",
    version="0.1.0",
    description="Public holidays and working days by Malaysian state. Not an official government source.",
)

# Public, read-only data with no cookies or keys, so any website may call it.
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["GET"])

State = Enum("State", {code: code for code in core.STATES}, type=str)


@app.exception_handler(ValueError)
def bad_value(request: Request, exc: ValueError):
    return JSONResponse(status_code=400, content={"detail": str(exc)})


@app.get("/", include_in_schema=False)
def home():
    return RedirectResponse("/docs")


@app.get("/states")
def states():
    return [{"code": code, "name": name} for code, name in core.STATES.items()]


@app.get("/holidays")
def get_holidays(state: State, year: int, month: int | None = Query(None, ge=1, le=12)):
    if not core.MIN_YEAR <= year <= core.MAX_YEAR:
        raise ValueError(f"Only years {core.MIN_YEAR} to {core.MAX_YEAR} are supported.")
    return {"state": state.value, "year": year, "holidays": core.list_holidays(state.value, year, month)}


@app.get("/check")
def check(state: State, day: date = Query(alias="date")):
    return {"state": state.value, **core.check_day(state.value, day)}


@app.get("/workdays")
def workdays(state: State, start: date, end: date):
    return {
        "state": state.value,
        "start": start,
        "end": end,
        "working_days": core.count_working_days(state.value, start, end),
    }


@app.get("/workdays/add")
def workdays_add(state: State, day: date = Query(alias="date"), days: int = Query(ge=-500, le=500)):
    return {
        "state": state.value,
        "date": day,
        "days": days,
        "result": core.add_working_days(state.value, day, days),
    }
