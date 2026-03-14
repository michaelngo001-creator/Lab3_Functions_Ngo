import access_control
import media_engine

STUDENT_ID = "tupm-25-0718"

SEED_NUM = int(STUDENT_ID[-1])      # required input: last digit
CONTROL_NUM = max(1, SEED_NUM)      # appendix rule

# Your favorite artist/band (UPPERCASE required)
FAVORITE_ARTIST = "Cuervo Messiah".upper()   # -> "CUERVO MESSIAH"

# Inject into modules (keeps required function signatures unchanged)
access_control.FAVORITE_ARTIST = FAVORITE_ARTIST
media_engine.FAVORITE_ARTIST = FAVORITE_ARTIST


def line():
    print("=" * 55)


# ------------------------------------------------------------
# EXERCISE 1: AUTHORIZATION PROTOCOL
# ------------------------------------------------------------
line()
print("EXERCISE 1: AUTHORIZATION PROTOCOL")
line()

decision, access_level, threshold = access_control.authorize(CONTROL_NUM)

print("Assessment Data:")
print("CONTROL_NUM Used:", CONTROL_NUM)
print("FAVORITE_ARTIST Length:", len(FAVORITE_ARTIST))
print("Computed Access Level:", access_level)
print("Threshold Applied:", threshold)
print("Final Authorization Decision:", decision)


# ------------------------------------------------------------
# EXERCISE 2: RECURSIVE SIGNAL SHUTDOWN
# ------------------------------------------------------------
line()
print("EXERCISE 2: RECURSIVE SIGNAL SHUTDOWN")
line()

initial_signal = CONTROL_NUM + len(FAVORITE_ARTIST)
total_calls = media_engine.signal_shutdown(initial_signal)

print("Assessment Data:")
print("CONTROL_NUM Used:", CONTROL_NUM)
print("Initial Signal Strength:", initial_signal)
print("Base Case Condition:", "power <= 0")
print("Total Recursive Calls:", total_calls)


# ------------------------------------------------------------
# EXERCISE 3: STREAMING MEDIA ANALYTICS
# ------------------------------------------------------------
line()
print("EXERCISE 3: STREAMING MEDIA ANALYTICS")
line()

limit, generated, total_plays, records = media_engine.run_stream_analytics(CONTROL_NUM)

print("Assessment Data:")
print("CONTROL_NUM Used:", CONTROL_NUM)
print("FAVORITE_ARTIST Used:", FAVORITE_ARTIST)
print("Computed Stream Limit:", limit)
print("Generated Play Counts:", generated)
print("Total Plays:", total_plays)
print("Number of Records Processed:", records)

line()