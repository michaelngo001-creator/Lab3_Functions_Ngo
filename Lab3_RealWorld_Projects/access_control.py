
FAVORITE_ARTIST = ""  # set by main.py


def compute_access_level(control):
    # access_level = CONTROL_NUM * 3 + len(FAVORITE_ARTIST)
    return control * 3 + len(FAVORITE_ARTIST)


def validate_access(level, control):
    # threshold = CONTROL_NUM * 5
    threshold = control * 5
    return level >= threshold, threshold


def audit_log(func):
    # logs: "Authorization Started" -> "Authorization Completed"
    def wrapper(*args, **kwargs):
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper


@audit_log
def authorize(control):
    access_level = compute_access_level(control)
    allowed, threshold = validate_access(access_level, control)
    decision = "ACCESS GRANTED" if allowed else "ACCESS DENIED"
    return decision, access_level, threshold