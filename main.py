import os

ENTRY = (
    "HOOK 0-2s: 'Did my AI lose money?' alarm 06:00, blurred $; "
    "loop '03:30 decides it.' CAPS: 3-word bold, yellow nums, top. "
    "BEATS: 2-7s 02:00/03:30/05:00, 7s re-hook, 12s fail -$40, 20s balance +$18, 28s "
    "'sell tomorrow?' 73% at 7s. TOOLS: Claude EL 1.0x, CapCut 9:16. "
    "Series: same Q"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
