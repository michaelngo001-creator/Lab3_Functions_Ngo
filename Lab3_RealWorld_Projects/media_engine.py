FAVORITE_ARTIST = ""  # set by main.py


def audit_log(func):
    # logs: "Authorization Started" -> "Authorization Completed"
    def wrapper(*args, **kwargs):
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper


def _shutdown_recursive(power):
    """
    Internal recursive helper (NOT decorated).
    Required behavior:
      - Print: "Shutting down. Signal strength: <power>"
      - Decrement by 1.5
      - Base case: power <= 0
      - Return total recursive calls
    """
    print(f"Shutting down. Signal strength: {round(power, 2)}")

    if power <= 0:
        return 1

    return 1 + _shutdown_recursive(power - 1.5)


@audit_log
def signal_shutdown(power):
    """
    Decorated wrapper so the audit log prints ONCE for the whole shutdown.
    """
    return _shutdown_recursive(power)


def play_count_stream(limit):
    """
    Generator: yield squared even numbers up to limit (0..limit-1).
    """
    for i in range(limit):
        if i % 2 == 0:
            yield i ** 2


def monitor(func):
    # logs: "Processing Started" -> "Processing Completed"
    def wrapper(*args, **kwargs):
        print("Processing Started")
        result = func(*args, **kwargs)
        print("Processing Completed")
        return result
    return wrapper


@monitor
def run_stream_analytics(control):
    """
    limit = CONTROL_NUM + len(FAVORITE_ARTIST)

    Aggregate:
      - Generated play counts
      - Total plays
      - Number of records processed
    """
    limit = control + len(FAVORITE_ARTIST)

    generated = []
    total_plays = 0
    records = 0

    for value in play_count_stream(limit):
        generated.append(value)
        total_plays += value
        records += 1

    return limit, generated, total_plays, records