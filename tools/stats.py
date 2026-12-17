"""His sheet and the whole game system: a thin wrapper around the engine's CLI (tools/game/cli.py).

The engine (tools/game/engine.py, data in tools/game/data/, spec bible/system-math.md) does every
computation; this file only keeps the old commands working. Every number in a chapter comes from here.

Old commands (still work):
  python3 tools/stats.py sheet --after NNNN [--at I]   his sheet as the system shows it after chapter NNNN
  python3 tools/stats.py log [--after NNNN]            every event with its EXP, notices and molts
  python3 tools/stats.py log --chapter NNNN            only that chapter's events (use this at chapter 1000+)
  python3 tools/stats.py log --from NNNN               events from chapter NNNN on
  python3 tools/stats.py next [--after NNNN]           PLANNERS ONLY: stage and how close the next molt is
  python3 tools/stats.py human [--level N] [--class C] a human sheet (level 1+ needs a class; default hunter)
  python3 tools/stats.py preview eat|kill THING [--after NNNN] [...]
                                                       what one more event would do (writes nothing)
Every other engine command passes straight through: fight, through, hoard, validate, human LEVEL CLASS
(run `python3 tools/game/cli.py --help`).

Event log: state/arc-NN.json; format in bible/system-math.md 7.2 (every event has chapter and day).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "game"))
import cli  # noqa: E402
import engine as E  # noqa: E402

_DATA = E.Data()
# Names older scripts import (read from the engine's data; never edit numbers here).
STATS = _DATA.STATS
HATCHLING = dict(_DATA.rules["him"]["hatchling"])
STAGES = _DATA.stages
COUNTER = _DATA.rules["display"]["exp_label"]
fmt_stat = E.fmt_stat


def translate(argv):
    """Old argument forms -> engine CLI arguments."""
    if not argv:
        return ["--help"]
    if argv[0] == "human" and (len(argv) == 1 or argv[1].startswith("-")):
        level, cls, rest, i = 0, None, [], 1
        while i < len(argv):
            if argv[i] == "--level":
                level = int(argv[i + 1]); i += 2
            elif argv[i] == "--class":
                cls = argv[i + 1]; i += 2
            else:
                rest.append(argv[i]); i += 1
        out = ["human", str(level)]
        if level >= 1:
            out.append(cls or "hunter")
        return out + rest
    return list(argv)


def main(argv=None):
    cli.main(translate(sys.argv[1:] if argv is None else argv))


if __name__ == "__main__":
    main()
