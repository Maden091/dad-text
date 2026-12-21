# Text From Dad

> Dad treats our family group chat like live television, signing every message. -Dad

A tiny Python program that prints one dad-text joke (13 words) to stdout.
When the `MAKEFUN_OUTPUT_DIR` environment variable is set, it also writes
the exact same line to `entry.txt` inside that folder.

## Run

```sh
python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/dad-text-out python3 main.py
```

No arguments, no input, standard library only.
