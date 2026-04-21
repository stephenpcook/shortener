from pathlib import Path

import yaml


def get_urls(file: Path | str):
    with open(file) as f:
        data = yaml.safe_load(f.read())
    return data


if __name__ == "__main__":
    print(get_urls("shortener.yaml"))
