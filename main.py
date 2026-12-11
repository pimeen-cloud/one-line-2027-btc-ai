# A 2027 forecast about Bitcoin and AI, kept to one line on purpose.

# The prediction: by late 2027 an AI agent pays for something in Bitcoin
# before its owner is even awake, and the owner still takes the credit.
# The 70% is my own judgement call, not a measured statistic.
forecast = (
    "By late 2027, an AI agent will buy coffee with Bitcoin before its "
    "owner wakes up — 70% likely, and the owner will still insist "
    "it was their idea."
)

# One line means one line: enforce the 200-character cap at import time,
# so a longer rewrite can never slip through silently.
assert len(forecast) <= 200, "prediction must fit in 200 characters"


def announce():
    """Print the forecast exactly as written."""
    print(forecast)


if __name__ == "__main__":
    announce()
