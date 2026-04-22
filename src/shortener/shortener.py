import string
import secrets
from pathlib import Path

from jinja2 import Environment, PackageLoader

from .data import get_connection, get_urls
from .data_yaml import get_urls as get_yaml_urls

THIS_DIR = Path(__file__).parent
OUTPUT_DIR = THIS_DIR / "../../output"

env = Environment(loader=PackageLoader("shortener"))


def html_text(long_url: str):
    template = env.get_template("shortener.html.j2")
    return template.render(long_url=long_url)


def random_name(n_letters: int | None = None) -> str:
    if n_letters is None:
        n_letters = 6
    alphabet = string.ascii_lowercase + string.digits
    return "".join(secrets.choice(alphabet) for i in range(n_letters))


def populate_url(long_url: str, short_name: str | None = None):
    if short_name is None:
        short_name = random_name()
    short_dir = OUTPUT_DIR / "go" / short_name
    short_dir.mkdir(parents=True, exist_ok=True)
    with open(short_dir / "index.html", "w") as f:
        f.write(html_text(long_url))


def urls_from_db():
    conn = get_connection()
    for pair in get_urls(conn):
        populate_url(pair[1], pair[0])


def urls_from_yaml():
    breakpoint()
    for k, v in get_yaml_urls("shortener.yaml").items():
        populate_url(v, k)


def main():
    urls_from_yaml()


if __name__ == "__main__":
    main()
