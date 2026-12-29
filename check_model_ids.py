"""AI First Wire | Perplexity Orchestrator only | 2026-12-29.
Read model IDs (one per line) from stdin. No API calls, logging or file writes.
Exit 1: migration needed. Exit 2: review input. Exit 3: both. Exit 0: listed replacements only.
See Model-IDs.md for scope, dates, links and examples.
"""
import sys

RULES = {
    "perplexity/deepseek-v4.1-flash": ("2027-01-15", ("perplexity/deepseek-v4.1-flash-1214",)),
    "openai/gpt-image-2": ("2027-02-10", ("openai/gpt-image-2.6-sunburst", "openai/gpt-image-2.6-flare")),
}
TARGETS = {target for _, targets in RULES.values() for target in targets}


def check(stream):
    count = 0
    status = 0
    for number, raw in enumerate(stream, 1):
        if number > 10000 or len(raw) > 258:
            print("REVIEW: maximum 10000 lines, 256 bytes per ID")
            return status | 2
        raw = raw.rstrip(b"\r\n")
        if not raw:
            continue
        if len(raw) > 256:
            print(number, "REVIEW: ID too long")
            return status | 2
        count += 1
        try:
            model = raw.decode("ascii")
        except UnicodeDecodeError:
            model = ""
        if model in RULES:
            date, targets = RULES[model]
            print(number, "MIGRATE BEFORE", date, "->", " OR ".join(targets))
            status |= 1
        elif model in TARGETS:
            print(number, "LISTED REPLACEMENT")
        else:
            print(number, "REVIEW: not an exact match in this snapshot")
            status |= 2
    if not count:
        print("REVIEW: no model IDs")
        return 2
    return status


if __name__ == "__main__":
    raise SystemExit(check(iter(lambda: sys.stdin.buffer.readline(259), b"")))
