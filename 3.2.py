from datetime import datetime, date

def days_until(tds):
    td = datetime.strptime(tds, "%Y-%m-%d").date()
    today = date.today()
    d = td - today
    return d.days

def is_leap_year(year):
    try:
        date(year, 2, 29)
        return True
    except ValueError:
        return False

print('is 2026 leap year:', is_leap_year(2026))