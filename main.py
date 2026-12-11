import os

EXCUSE = (
    "It works on my machine because my laptop still believes it is "
    "last Tuesday, keeps the demo cache warm, and has the one env "
    "var nobody wrote down, set at 2 a.m. during the demo."
)


def emit() -> None:
    print(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    emit()
