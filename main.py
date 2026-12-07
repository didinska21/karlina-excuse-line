from pathlib import Path


EXCUSE = (
    "I ran the cleanup cron on the production database; "
    "it deleted everything, but the audit trail is impeccable."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(EXCUSE.encode("utf-8"))


if __name__ == "__main__":
    main()
