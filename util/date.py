import datetime


def date_to_utc_milliseconds(date_str: str) -> int:
    """Convert a "YYYY-MM-DD" string to a UTC timestamp in milliseconds (将 "YYYY-MM-DD" 格式日期转换为 UTC 毫秒时间戳)."""
    dt = datetime.datetime.strptime(date_str, "%Y-%m-%d")
    dt_utc = dt.replace(tzinfo=datetime.timezone.utc)
    timestamp_ms = int(dt_utc.timestamp() * 1000)
    return timestamp_ms
