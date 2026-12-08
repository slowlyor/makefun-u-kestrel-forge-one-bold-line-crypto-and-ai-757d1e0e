"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction to /output/entry.txt.
Python standard library only, fully deterministic, no network access.
"""

import os

# The prediction: a concrete, checkable claim about crypto and AI in 2027.
# It commits to two measurable outcomes: the majority share of stablecoin
# volume moving through autonomous agents, and the single largest Ethereum
# wallet belonging to an agent rather than a person or institution.
PREDICTION = (
    "In 2027, autonomous AI agents will move over half of all on-chain "
    "stablecoin volume, and the single largest Ethereum wallet will belong "
    "to an agent, not a human, company, or exchange."
)


def main() -> None:
    # Self-check against the competition gate: 1-200 chars, not only
    # whitespace. Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(PREDICTION) <= 200, "prediction out of gate range"
    assert PREDICTION.strip(), "prediction is only whitespace"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PREDICTION)


if __name__ == "__main__":
    main()
