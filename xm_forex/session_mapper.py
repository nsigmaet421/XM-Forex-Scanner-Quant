import pandas as pd
try:
    from zoneinfo import ZoneInfo
    LONDON = ZoneInfo("Europe/London")
    NY = ZoneInfo("America/New_York")
    TOKYO = ZoneInfo("Asia/Tokyo")
except Exception:
    LONDON = NY = TOKYO = None


def map_session(dt_utc):
    if LONDON is None:
        h = dt_utc.hour
        if 0 <= h < 7: return "Asia"
        if 7 <= h < 12: return "London"
        if 12 <= h < 17: return "NY"
        if 17 <= h < 21: return "NY_Close"
        return "Off"
    london_h = dt_utc.tz_convert(LONDON).hour
    ny_h = dt_utc.tz_convert(NY).hour
    tokyo_h = dt_utc.tz_convert(TOKYO).hour
    if 8 <= london_h < 16 and 8 <= ny_h < 12:
        return "London_NY_overlap"
    if 8 <= london_h < 17:
        return "London"
    if 8 <= ny_h < 17:
        return "NY"
    if 9 <= tokyo_h < 18:
        return "Asia"
    return "Off"


def add_session_column(df, datetime_col="datetime"):
    dt = pd.to_datetime(df[datetime_col], utc=True)
    df = df.copy()
    df["session"] = dt.apply(map_session)
    return df

