import argparse
import re
import tomllib
from pathlib import Path
from urllib.error import URLError

from .excel import export
from .source import SITE, collect, normalize


def default_output(name):
    if normalize(name) == normalize("Piri Reis Üniversitesi"):
        name = "PRU"
    filename = re.sub(r'[<>:"/\\|?*\x00-\x1f]+', "-", name.strip())
    return Path("output") / f"{filename} Akademik Envanter.xlsx"


def main():
    parser = argparse.ArgumentParser(description="YÖK akademik alan envanteri")
    parser.add_argument("--config", type=Path, default=Path("config.toml"))
    args = parser.parse_args()
    config = tomllib.loads(args.config.read_text(encoding="utf-8"))
    try:
        name, records = collect(config["university"])
    except (URLError, TimeoutError, ConnectionError) as error:
        parser.exit(1, f"YÖK Akademik isteği başarısız ({SITE}). {error}\n")
    path = args.config.parent / config.get("output", default_output(name))
    export(name, records, path)
    print(f"{name} · {len(records)} akademisyen · {path}")


if __name__ == "__main__":
    main()
