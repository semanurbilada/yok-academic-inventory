import argparse
import tomllib
from pathlib import Path
from urllib.error import URLError

from .excel import export
from .source import SITE, collect


def main():
    parser = argparse.ArgumentParser(description="YÖK akademik alan envanteri")
    parser.add_argument("--config", type=Path, default=Path("config.toml"))
    args = parser.parse_args()
    config = tomllib.loads(args.config.read_text(encoding="utf-8"))
    try:
        name, records = collect(config["university"])
    except (URLError, TimeoutError, ConnectionError) as error:
        parser.exit(1, f"YÖK Akademik isteği başarısız ({SITE}). {error}\n")
    path = args.config.parent / config["output"]
    export(name, records, path)
    print(f"{name} · {len(records)} akademisyen · {path}")


if __name__ == "__main__":
    main()
