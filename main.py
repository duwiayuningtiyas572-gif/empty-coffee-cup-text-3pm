#!/usr/bin/env python3
"""Write the empty coffee cup's 3 PM text to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
import tempfile

ENTRY = (
    "It's 3. Empty since 11:53. I saw you drink from the new hire's mug "
    "at 2:38. Refill me now, or I tell the sink who drowned the good sponge."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    os.chmod(output_dir, 0o755)
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, os.path.join(output_dir, "entry.txt"))
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
