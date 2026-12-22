# ============================================================
# PYTHON DATETIME MODULE - COMPLETE STUDY
# ============================================================

from datetime import date, time, datetime, timedelta, timezone
import calendar

# ============================================================
# 1. CURRENT DATE
# ============================================================

today = date.today()

print("Current Date:", today)
print("Year:", today.year)
print("Month:", today.month)
print("Day:", today.day)


# ============================================================
# 2. CREATE CUSTOM DATE
# ============================================================

d = date(2026, 12, 25)

print(d)  # 2026-12-25
print(d.year)  # 2026
print(d.month)  # 12
print(d.day)  # 25


# ============================================================
# 3. CREATE CUSTOM TIME
# ============================================================

t = time(14, 30, 45, 123456)

print(t)  # 14:30:45.123456
print(t.hour)  # 14
print(t.minute)  # 30
print(t.second)  # 45
print(t.microsecond)  # 123456


# ============================================================
# 4. CURRENT DATE AND TIME
# ============================================================

now = datetime.now()

print("Current DateTime:", now)
print("Date:", now.date())
print("Time:", now.time())


# ============================================================
# 5. CREATE CUSTOM DATETIME
# ============================================================

dt = datetime(2026, 12, 25, 10, 30, 45)

print(dt)

print(dt.year)  # 2026
print(dt.month)  # 12
print(dt.day)  # 25
print(dt.hour)  # 10
print(dt.minute)  # 30
print(dt.second)  # 45


# ============================================================
# 6. CURRENT UTC DATETIME
# ============================================================

utc_now = datetime.now(timezone.utc)

print("UTC DateTime:", utc_now)

# timezone-aware datetime
# Recommended for storing backend timestamps.


# ============================================================
# 7. DATE FORMATTING - STRFTIME
# ============================================================

dt = datetime(2026, 12, 25, 14, 30, 45)

print(dt.strftime("%d-%m-%Y"))  # 25-12-2026
print(dt.strftime("%Y-%m-%d"))  # 2026-12-25
print(dt.strftime("%d/%m/%Y"))  # 25/12/2026

print(dt.strftime("%H:%M:%S"))  # 14:30:45
print(dt.strftime("%I:%M:%S %p"))  # 02:30:45 PM

print(dt.strftime("%A"))  # Friday
print(dt.strftime("%B"))  # December
print(dt.strftime("%a"))  # Fri
print(dt.strftime("%b"))  # Dec


# ============================================================
# 8. STRING TO DATETIME - STRPTIME
# ============================================================

date_string = "25-12-2026"

parsed_date = datetime.strptime(date_string, "%d-%m-%Y")

print(parsed_date)  # 2026-12-25 00:00:00


# ============================================================
# 9. STRING TO DATE
# ============================================================

date_string = "2026-12-25"

d = date.fromisoformat(date_string)

print(d)  # 2026-12-25
print(type(d))  # <class 'datetime.date'>


# ============================================================
# 10. DATE TO STRING
# ============================================================

d = date(2026, 12, 25)

print(d.isoformat())  # 2026-12-25
print(str(d))  # 2026-12-25


# ============================================================
# 11. ADD DAYS TO DATE
# ============================================================

today = date(2026, 12, 22)

future = today + timedelta(days=10)

print(future)  # 2027-01-01


# ============================================================
# 12. SUBTRACT DAYS FROM DATE
# ============================================================

today = date(2026, 12, 22)

past = today - timedelta(days=10)

print(past)  # 2026-12-12


# ============================================================
# 13. DATE DIFFERENCE
# ============================================================

d1 = date(2026, 12, 1)
d2 = date(2026, 12, 25)

difference = d2 - d1

print(difference)  # 24 days, 0:00:00
print(difference.days)  # 24


# ============================================================
# 14. TIMEDELTA
# ============================================================

duration = timedelta(days=2, hours=5, minutes=30, seconds=15)

print(duration)

print(duration.days)
print(duration.seconds)
print(duration.total_seconds())

# IMPORTANT:
# .seconds excludes whole days.
# .total_seconds() includes the complete duration.


# ============================================================
# 15. ADD HOURS AND MINUTES
# ============================================================

dt = datetime(2026, 12, 25, 10, 30)

new_dt = dt + timedelta(hours=5, minutes=45)

print(new_dt)  # 2026-12-25 16:15:00


# ============================================================
# 16. COMPARE DATES
# ============================================================

d1 = date(2026, 12, 20)
d2 = date(2026, 12, 25)

print(d1 == d2)  # False
print(d1 < d2)  # True
print(d1 > d2)  # False
print(d1 != d2)  # True


# ============================================================
# 17. CHECK LEAP YEAR
# ============================================================

print(calendar.isleap(2024))  # True
print(calendar.isleap(2026))  # False
print(calendar.isleap(2000))  # True
print(calendar.isleap(1900))  # False


# ============================================================
# 18. FIND WEEKDAY
# ============================================================

d = date(2026, 12, 25)

print(d.weekday())  # 4
print(d.isoweekday())  # 5

# weekday():
# Monday = 0
# Sunday = 6
#
# isoweekday():
# Monday = 1
# Sunday = 7


# ============================================================
# 19. FIND DAY NAME
# ============================================================

d = date(2026, 12, 25)

print(d.strftime("%A"))  # Friday
print(d.strftime("%a"))  # Fri


# ============================================================
# 20. FIND MONTH NAME
# ============================================================

d = date(2026, 12, 25)

print(d.strftime("%B"))  # December
print(d.strftime("%b"))  # Dec


# ============================================================
# 21. REPLACE DATE COMPONENTS
# ============================================================

d = date(2026, 12, 25)

new_date = d.replace(year=2027, month=1, day=15)

print(new_date)  # 2027-01-15

# replace() returns a new object.
# It does not modify the original date.


# ============================================================
# 22. REPLACE DATETIME COMPONENTS
# ============================================================

dt = datetime(2026, 12, 25, 10, 30)

new_dt = dt.replace(hour=15, minute=45)

print(new_dt)  # 2026-12-25 15:45:00


# ============================================================
# 23. ISO FORMAT
# ============================================================

dt = datetime(2026, 12, 25, 10, 30)

print(dt.isoformat())

# Output:
# 2026-12-25T10:30:00


# ============================================================
# 24. UNIX TIMESTAMP
# ============================================================

dt = datetime(2026, 12, 25, 10, 30, tzinfo=timezone.utc)

timestamp = dt.timestamp()

print("Timestamp:", timestamp)

# Unix timestamp represents seconds since
# 1970-01-01 00:00:00 UTC.


# ============================================================
# 25. TIMESTAMP TO DATETIME
# ============================================================

timestamp = 1609459200

dt = datetime.fromtimestamp(timestamp, tz=timezone.utc)

print(dt)

# Output:
# 2021-01-01 00:00:00+00:00


# ============================================================
# 26. TIMEZONE - INDIA
# ============================================================

india_timezone = timezone(timedelta(hours=5, minutes=30))

india_time = datetime.now(india_timezone)

print("India Time:", india_time)


# ============================================================
# 27. UTC TO INDIA TIME
# ============================================================

utc_time = datetime(2026, 12, 25, 10, 0, tzinfo=timezone.utc)

india_timezone = timezone(timedelta(hours=5, minutes=30))

india_time = utc_time.astimezone(india_timezone)

print(india_time)

# Output:
# 2026-12-25 15:30:00+05:30


# ============================================================
# 28. NAIVE VS AWARE DATETIME
# ============================================================

naive = datetime(2026, 12, 25, 10, 30)

aware = datetime(2026, 12, 25, 10, 30, tzinfo=timezone.utc)

print(naive.tzinfo)  # None
print(aware.tzinfo)  # UTC

# Naive datetime has no timezone information.
# Aware datetime includes timezone information.


# ============================================================
# 29. CHECK FUTURE DATE
# ============================================================

expiry_date = date(2027, 1, 1)

if expiry_date > date.today():
    print("Not Expired")
else:
    print("Expired")


# ============================================================
# 30. CHECK DATE RANGE
# ============================================================

start_date = date(2026, 12, 1)
end_date = date(2026, 12, 31)

check_date = date(2026, 12, 25)

if start_date <= check_date <= end_date:
    print("Date is within range")
else:
    print("Date is outside range")


# ============================================================
# 31. REAL-WORLD: TOKEN EXPIRATION
# ============================================================

created_at = datetime.now(timezone.utc)

expires_at = created_at + timedelta(minutes=30)

print("Created:", created_at)
print("Expires:", expires_at)

if datetime.now(timezone.utc) >= expires_at:
    print("Token Expired")
else:
    print("Token Valid")

# Example only:
# Production token validation must also verify the
# token signature, issuer, audience and other claims.


# ============================================================
# 32. REAL-WORLD: API REQUEST TIMESTAMP
# ============================================================

request_timestamp = datetime.now(timezone.utc).isoformat()

print("API Request Timestamp:", request_timestamp)


# ============================================================
# 33. REAL-WORLD: EMPLOYEE EXPERIENCE
# ============================================================

joining_date = date(2020, 6, 15)
today = date.today()

years = today.year - joining_date.year

if (today.month, today.day) < (joining_date.month, joining_date.day):
    years -= 1

print("Completed Years:", years)


# ============================================================
# 34. REAL-WORLD: SUBSCRIPTION EXPIRY
# ============================================================

subscription_start = date(2026, 12, 1)

subscription_end = subscription_start + timedelta(days=30)

print("Subscription Start:", subscription_start)
print("Subscription End:", subscription_end)

# This example uses a fixed 30-day duration.
# A calendar month is not always 30 days.


# ============================================================
# 35. REAL-WORLD: AGE CALCULATION
# ============================================================

dob = date(1995, 5, 10)
today = date.today()

age = today.year - dob.year

if (today.month, today.day) < (dob.month, dob.day):
    age -= 1

print("Age:", age)


# ============================================================
# 36. REAL-WORLD: EXECUTION DURATION
# ============================================================

start = datetime.now(timezone.utc)

total = sum(range(100000))

end = datetime.now(timezone.utc)

duration = end - start

print("Execution Time:", duration.total_seconds())

# For accurate elapsed-time measurements,
# time.perf_counter() is usually preferred.


# ============================================================
# 37. REAL-WORLD: GENERATE DATE RANGE
# ============================================================

start_date = date(2026, 12, 1)
end_date = date(2026, 12, 5)

current = start_date

while current <= end_date:
    print(current)
    current += timedelta(days=1)


# ============================================================
# 38. REAL-WORLD: WEEKEND CHECK
# ============================================================

d = date(2026, 12, 26)

if d.weekday() >= 5:
    print("Weekend")
else:
    print("Weekday")


# ============================================================
# 39. ERROR HANDLING
# ============================================================

try:
    invalid_date = date(2026, 2, 30)
except ValueError as error:
    print("Invalid Date:", error)


# ============================================================
# 40. IMPORTANT INTERVIEW POINTS
# ============================================================

# 1. date stores year, month and day.
# 2. time stores hour, minute, second and microsecond.
# 3. datetime stores both date and time.
# 4. timedelta represents a duration.
# 5. strftime() converts datetime to string.
# 6. strptime() converts string to datetime.
# 7. date.fromisoformat() parses ISO date strings.
# 8. datetime.now() returns current local datetime.
# 9. datetime.now(timezone.utc) returns aware UTC datetime.
# 10. date.today() returns current local date.
# 11. datetime objects are immutable.
# 12. replace() creates a new date/datetime object.
# 13. weekday() starts Monday at 0.
# 14. isoweekday() starts Monday at 1.
# 15. timestamp() converts datetime to Unix timestamp.
# 16. fromtimestamp() converts timestamp to datetime.
# 17. timedelta supports date/time arithmetic.
# 18. Aware datetimes contain timezone information.
# 19. Naive datetimes have no timezone information.
# 20. Prefer aware UTC timestamps for backend applications.
