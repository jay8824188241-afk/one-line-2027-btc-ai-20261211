#!/usr/bin/env python3
"""A one-line, falsifiable forecast for Bitcoin and AI agents in 2027.

The forecast is assembled from auditable parts -- a deadline, a stated
confidence, and two numeric thresholds -- so the gate checks below can
verify each ingredient is present before anything is written.
"""

import sys
from dataclasses import dataclass
from pathlib import Path

GATE_LIMIT = 200


@dataclass(frozen=True)
class Forecast:
    deadline: str
    confidence: str
    treasury_claim: str
    settlement_claim: str

    def render(self) -> str:
        return (
            f"By {self.deadline}, I expect ({self.confidence}) "
            f"{self.treasury_claim}, yet {self.settlement_claim}."
        )


FORECAST = Forecast(
    deadline="Dec 31, 2027",
    confidence="60%",
    treasury_claim=(
        "one AI-agent service will report a 100+ BTC treasury "
        "earned from machines"
    ),
    settlement_claim=(
        "90%+ of agent-to-agent payments will settle in "
        "dollar stablecoins, not Bitcoin"
    ),
)


def audit(line: str) -> None:
    """Fail loudly if the line would miss the gate or lose its stakes."""
    problems = []
    if not 1 <= len(line) <= GATE_LIMIT:
        problems.append(f"length {len(line)} outside 1..{GATE_LIMIT}")
    if "\n" in line or "\r" in line:
        problems.append("not a single line")
    if not line.strip():
        problems.append("only whitespace")
    for required in ("2027", "AI-agent", "BTC", "60%"):
        if required not in line:
            problems.append(f"missing {required!r}")
    if problems:
        raise ValueError("; ".join(problems))


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    line = FORECAST.render()
    audit(line)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} characters to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
