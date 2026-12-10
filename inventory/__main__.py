import argparse
import tomllib
from pathlib import Path
from .source import collect
from .excel import export


def main():
    parser = argparse.ArgumentParser(description="YÖK akademik alan envanteri")
    parser.add_argument("--config", type=Path, default=Path("config.toml"))
    args = parser.parse_args()
    config = tomllib.loads(args.config.read_text(encoding="utf-8"))
    name, records = collect(config["university"])
    path = args.config.parent / config["output"]
    export(name, records, path)
    print(f"{name} · {len(records)} akademisyen · {path}")


if __name__ == "__main__":
    main()
