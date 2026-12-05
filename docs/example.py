import datetime

import iso8601

d = iso8601.parse_date("2007-01-25T12:00:00Z")
print(d)
assert d == datetime.datetime(2007, 1, 25, 12, 0, tzinfo=iso8601.UTC)


def parse_with_timezone(timezone: datetime.tzinfo) -> datetime.datetime:
    return iso8601.parse_date("2007-01-25T12:00:00", default_timezone=timezone)


default_timezone = datetime.timezone(datetime.timedelta(hours=2))
assert parse_with_timezone(default_timezone) == datetime.datetime(
    2007, 1, 25, 12, 0, tzinfo=default_timezone
)
