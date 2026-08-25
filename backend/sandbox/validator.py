FORBIDDEN = [
    "import os",
    "from os",
    "import sys",
    "from sys",
    "subprocess",
    "eval(",
    "exec(",
    "open(",
    "__import__",
    "socket",
    "requests",
    "urllib",
    "shutil",
    "pathlib",
]

def validate(code):
    for item in FORBIDDEN:
        if item in code:
            raise Exception(f"Unsafe code detected: {item}")

    return True