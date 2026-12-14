"""Write one alarm-clock excuse line to entry.txt in the output directory."""

import os
import shutil

LINE = (
    "I rang at 7:00; you slapped snooze nine times, each 'one more "
    "minute,' so at 7:54 I quit — congratulations, your boss does "
    "the screaming now."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the contents of the output directory, never the dir itself.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
