import datetime
import pytz

# important : this module uses client's time from the system

date = datetime.date(2024, 4, 13)
time = datetime.time(4, 4, 45, 400)

x = datetime.datetime.now()
print(x)  # 2026-10-17 20:09:07.067678 as of recording
# the format of the above is year, month, day, hour, minute, second and microsecond
print(x.day)  # 17
print(x.weekday())  # 5 monday is 0 sunday 6
print(x.isoweekday())  # 6 monday is 1 sunday 7

# time delta
tdelta = datetime.timedelta(days=7)
print(x + tdelta)  # 2026-10-24 21:17:56.705408

custom = datetime.datetime(2026, 9, 24, 12, 30, 45)
print(custom)  # 2026-09-24 12:30:45

# time diff
print(x - custom)  # 23 days, 8:48:56.410238
print((x - custom).total_seconds())  # 2020002.078642

formatting = f"{custom:%B %d, %Y}"
print(formatting)  # September 24, 2026

sen = (
    f"{custom:%B %d, %Y} fell on a {custom:%A} and was the {custom:%j} day of the year."
)
print(sen)  # September 24, 2026, Thursday, 267

# using pytz
# pytz recommends using utc time

dt = datetime.datetime(2026, 7, 27, 12, 30, 45, tzinfo=pytz.UTC)

dt_utcnow = datetime.datetime.now(tz=pytz.UTC)
print(dt_utcnow)  # prints current time at +00:00

dt_dhaka = dt_utcnow.astimezone(pytz.timezone("Asia/Dhaka"))
print(dt_dhaka)  # prints current time at +06:00
print(datetime.datetime.now(pytz.timezone("Asia/Dhaka")))  # also prints current time




# Directive |	Description |	Example
# %a |	Weekday, short version |	Wed

# %w |  Weekday as a number 0-6, 0 is Sunday |	3
# %d |	Day of month 01-31 |	31
# %b |	Month name, short version |	Dec

# %m |	Month as a number 01-12 |	12
# %y |	Year, short version, without century |	18
# %Y |	Year, full version |	2018
# %H |	Hour 00-23 |	17
# %I |	Hour 00-12 |	05
# %p |	AM/PM | PM
# %M |	Minute 00-59 |	41
# %S |	Second 00-59 |	08

# %z |	UTC offset |	+0100
# %Z |	Timezone |	CST
# %j |	Day number of year 001-366 |	365
# %U |	Week number of year, Sunday as the first day of week, 00-53 |	52

# %c |	Local version of date and time |	Mon Dec 31 17:41:00 2018
# %C |	Century |	20
# %x |	Local version of date |	12/31/18
# %X |	Local version of time |	17:41:00
# %% |	A % character |	%
