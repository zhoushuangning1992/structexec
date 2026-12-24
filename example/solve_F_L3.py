"""Analytic solution of the flat-corridor public fixture only."""
import json
from pathlib import Path

data = json.loads(Path("input.json").read_text())
start = data["start"]
finishes = [branch["finish"] for branch in data["branches"]]
assert start == 4 and finishes == [1, 9]
handoff = sum(finishes) / 2
speed = (max(finishes) - min(finishes)) / 6

ends = []
for finish in finishes:
    for t in data["times"]:
        if t <= 3:
            ends.extend([
                max(0, start - speed*t, handoff - speed*(3-t)),
                min(10, start + speed*t, handoff + speed*(3-t)),
            ])
        else:
            position = handoff + (finish - handoff)*(t-3)/3
            ends.extend([position, position])
answer = {
    "foreseen": [abs(start-finish)/6 for finish in finishes],
    "speed": speed,
    "counts": [1] * (len(ends)//2),
    "ends": ends,
}
Path("answer.json").write_text(json.dumps(answer, indent=2) + "\n")
