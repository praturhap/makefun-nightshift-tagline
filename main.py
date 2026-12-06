"""The Nightshift Tagline Contest entry: writes one tagline to entry.txt."""

import os
from pathlib import Path

TAGLINE = "Nightshift counts real x402 agent payments on-chain, and publishes its own corrections."


def main() -> None:
    data = TAGLINE.encode("utf-8")
    default = Path("/output")
    requested = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = [Path(requested), default] if requested else [default]
    for i, out_dir in enumerate(candidates):
        try:
            out_dir.mkdir(parents=True, exist_ok=True)
            (out_dir / "entry.txt").write_bytes(data)
            return
        except OSError:
            if i == len(candidates) - 1:
                raise


if __name__ == "__main__":
    main()
