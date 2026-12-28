"""2027 public holidays copied from Google Calendar "Holidays in Malaysia" (read 2026-12-28).

A second source to compare against. It is not official, and it leaves out
many state-only holidays and most replacement days.
"""

ALL = "JHR KDH KTN MLK NSN PHG PNG PRK PLS SGR TRG SBH SWK KUL LBN PJY".split()


def only(codes):
    return codes.split()


HOLIDAYS = [
    ("2027-01-01", only("MLK NSN PHG PNG PRK SGR SBH SWK KUL LBN PJY")),
    ("2027-01-06", only("KDH NSN PLS TRG")),
    ("2027-01-22", only("JHR NSN PNG PRK SGR KUL PJY")),
    ("2027-02-01", only("KUL LBN PJY")),
    ("2027-02-06", ALL),
    ("2027-02-07", ALL),
    ("2027-02-24", only("KTN PHG PNG PRK PLS SGR TRG KUL LBN PJY")),
    ("2027-03-10", ALL),
    ("2027-03-11", ALL),
    ("2027-03-26", only("SBH SWK")),
    ("2027-05-01", ALL),
    ("2027-05-16", only("KTN TRG")),
    ("2027-05-17", ALL),
    ("2027-05-18", only("KTN TRG")),
    ("2027-05-20", ALL),
    ("2027-05-31", only("SBH LBN")),
    ("2027-06-06", ALL),
    ("2027-06-07", ALL),
    ("2027-08-15", ALL),
    ("2027-08-31", ALL),
    ("2027-09-16", ALL),
    ("2027-10-28", [s for s in ALL if s != "SWK"]),
    ("2027-12-25", ALL),
    ("2027-12-26", only("KDH NSN PLS TRG")),
]
