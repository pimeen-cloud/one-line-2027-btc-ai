"""One Line for 2027: Bitcoin and AI, at most 200 characters.

Entry for make.fun.
"""

LINE = (
    "By end-2027, I'd put 65% on this: AI agents will settle more small "
    "payments in stablecoins than Bitcoin, while humans keep buying BTC "
    "as the reserve they refuse to spend."
)


def main() -> None:
    """Print the one line, nothing else."""
    assert len(LINE) <= 200, len(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
