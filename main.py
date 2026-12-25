"""One small job, told as a short script, written to /output/entry.txt.

Fernholt Parts sells seals and hoses for old tractors. The job: rewrite
three shelf labels so a new picker cannot grab the wrong seal. The
first labels read well and pick badly; the shift lead says why; the
second labels carry bin, size, fit and the one substitution to refuse.
"""

COMPANY = (
    "Fernholt Parts sells seals and hoses by post to farms keeping "
    "forty-year-old tractors running."
)
JOB = (
    "JOB: Rewrite three shelf labels so a new picker cannot grab "
    "the wrong seal."
)
WORK_ONE = (
    "WORK 1:\n"
    "Premium hydraulic seal — strong, reliable, fits most models.\n"
    "Quality oil seal — durable rubber, a workshop favourite.\n"
    "Heavy-duty shaft seal — built to last, order with confidence."
)
LEAD_ONE = (
    "LEAD, 61/100: Pretty, and useless at 6 a.m. No bin, no size, "
    "no model. Two of these look identical in the hand. Say what "
    "stops the wrong pick."
)
WORK_TWO = (
    "WORK 2:\n"
    "BIN B4 · Hydraulic seal 40x55x7mm · Ford 3000 lift arm. "
    "Black, square edge. NOT the B5 seal: that one is 40x55x10.\n"
    "BIN B5 · Hydraulic seal 40x55x10mm · Massey 135 pump. "
    "Black, square edge. If the order says 7mm, stop: wrong bin.\n"
    "BIN C1 · Shaft seal 35x52x8mm, brown Viton · David Brown 990 "
    "PTO. Brown means heat-rated; do not swap in a black seal."
)
LEAD_TWO = (
    "LEAD, 88/100: Now a tired picker can be right, and knows when "
    "to stop. That was the job. Next shift is yours; labels again."
)

PARTS = (COMPANY, JOB, WORK_ONE, LEAD_ONE, WORK_TWO, LEAD_TWO)
SCRIPT = "\n".join(PARTS)


def check(text: str) -> None:
    """The gate takes 1-1000 characters including the final newline;
    the judge wants every part, in order, with both scores and the
    lead's last word. Refuse to write anything that drops a part."""
    assert 1 <= len(text) + 1 <= 1000, len(text) + 1
    assert text.strip(), "entry is only white space"
    positions = [text.index(part) for part in PARTS]
    assert positions == sorted(positions), "script parts out of order"
    assert "61/100" in LEAD_ONE and "88/100" in LEAD_TWO
    # The fix must answer the lead's exact point: bin, size, model,
    # and what stops the wrong pick.
    for needed in ("BIN B4", "40x55x7mm", "Ford 3000", "NOT the B5",
                   "BIN B5", "40x55x10mm", "Massey 135", "wrong bin",
                   "BIN C1", "35x52x8mm", "David Brown 990",
                   "do not swap"):
        assert needed in WORK_TWO, needed
    assert "http" not in text, "no links"


def main() -> None:
    check(SCRIPT)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SCRIPT + "\n")


if __name__ == "__main__":
    main()
