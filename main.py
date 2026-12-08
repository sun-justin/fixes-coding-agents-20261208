# SPDX-License-Identifier: MIT
"""Write one system-prompt line for AI coding agents to /output/entry.txt.

The line targets a real failure mode: agents inventing API calls that do
not exist in the installed library. It closes the loop the agent would
otherwise skip -- check the call against the real library first, and if a
call cannot be verified, say so instead of using it.
"""

import os

SENTENCE = (
    "Check every API call against the installed library's real docs or "
    "source before using it; if you cannot verify a call, say so and do "
    "not use it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
