"""Paragraph length against the Shadow Slave benchmark (author, 2026-12-17: "the paragraphs feel too long compared to Shadow Slave").

Benchmark (bible/reference/shadow-slave-ch2.md): 81 paragraphs, median 11 words, mean 19, 74% at 25 words or fewer,
one over 80. Our chapters 1-4 ran medians of 43-79 words.

Story paragraphs only (tools/pipeline_util.py: no title, ---, windows or 【】 notices). The chapter passes when:
  - median paragraph <= 20 words
  - at least 55% of paragraphs are <= 25 words
  - no paragraph over 100 words, and at most 3 over 60
Usage: python3 tools/paragraph_check.py <chapter>   (exit 1 and the long paragraphs listed when it fails)
"""
import pathlib, statistics, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pipeline_util as pu

LIMITS = {"median": 20, "short_share": 0.55, "short": 25, "max": 100, "over60": 3}

def stats(path):
    lines = pathlib.Path(path).read_text(encoding="utf-8").splitlines()
    return [(i, len(lines[i - 1].split())) for i in pu.paragraphs(path)]

def main():
    p = sys.argv[1]
    ps = stats(p)
    w = [x for _, x in ps]
    med, share = statistics.median(w), sum(x <= LIMITS["short"] for x in w) / len(w)
    long = [(i, x) for i, x in ps if x > 60]
    bad = []
    if med > LIMITS["median"]: bad.append(f"median paragraph {med} words (max {LIMITS['median']}; benchmark 11)")
    if share < LIMITS["short_share"]: bad.append(f"{share:.0%} of paragraphs are <= 25 words (need {LIMITS['short_share']:.0%}; benchmark 74%)")
    if any(x > LIMITS["max"] for x in w): bad.append(f"paragraph over {LIMITS['max']} words")
    if len(long) > LIMITS["over60"]: bad.append(f"{len(long)} paragraphs over 60 words (max {LIMITS['over60']})")
    print(f"paragraphs: {len(w)}, median {med}, mean {statistics.mean(w):.0f}, <=25 words {share:.0%}, max {max(w)}")
    if bad:
        print("PARAGRAPHS: FAIL\n" + "\n".join("  - " + b for b in bad))
        print("  long paragraphs (line: words): " + ", ".join(f"{i}: {x}" for i, x in long))
        print("  fix: break at each new beat, reaction or thought; give his raw thoughts and short reactions their own lines, like the benchmark. Don't cut content.")
        sys.exit(1)
    print("paragraphs: ok")

if __name__ == "__main__":
    main()
