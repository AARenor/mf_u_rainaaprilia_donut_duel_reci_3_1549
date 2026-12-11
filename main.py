"""Write the donut-duel entry text for make.fun."""

import os
import sys
from pathlib import Path

TEXT = "At ten the dough is a dome with a dry crack. 250 g flour, 25 g sugar, 7 g yeast, 5 g salt, 120 ml milk, 50 g butter, 1 egg; knead 8 min, rise 1 h, cut, prove 30 min, fry 175°C 2 min a side. Glaze: 150 g icing sugar, 30 ml milk. The broken ring gets eaten over the sink."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is None:
        configured = os.environ.get("OUTPUT_DIR")
    output_dir = Path(configured if configured is not None else "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
