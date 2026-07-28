import re


UNITS = {
    "s": 1,
    "sec": 1,
    "secs": 1,
    "second": 1,
    "seconds": 1,

    "m": 60,
    "min": 60,
    "mins": 60,
    "minute": 60,
    "minutes": 60,

    "h": 3600,
    "hour": 3600,
    "hours": 3600,

    "d": 86400,
    "day": 86400,
    "days": 86400,

    "w": 604800,
    "week": 604800,
    "weeks": 604800
}


def parse_time(value):

    if isinstance(value, int):
        return value


    value = str(value).lower().strip()


    # فقط عدد
    if value.isdigit():
        return int(value)


    match = re.match(
        r"(\d+)\s*([a-z]+)",
        value
    )


    if match:

        number = int(match.group(1))

        unit = match.group(2)


        if unit in UNITS:
            return number * UNITS[unit]


    # فارسی
    persian = {
        "ثانیه": 1,
        "دقیقه": 60,
        "ساعت": 3600,
        "روز": 86400,
        "هفته": 604800
    }


    match = re.match(
        r"(\d+)\s*(\S+)",
        value
    )


    if match:

        number = int(match.group(1))

        unit = match.group(2)


        if unit in persian:
            return number * persian[unit]


    return None
