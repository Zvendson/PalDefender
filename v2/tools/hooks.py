"""What MkDocs does besides: short films from .mp4 files, and the names of the sections."""
import json
import re
from pathlib import Path

from mkdocs.plugins import event_priority

FILM = re.compile(r'<img alt="([^"]*)" src="([^"]+\.mp4)"\s*/?>')




@event_priority(100)  # before the languages are set up
def on_config(config, **_):
    texts = Path(config["config_file_path"]).parent / "translations"
    for language in config["plugins"]["i18n"].config.languages:
        path = texts / f"{language.locale}.json"
        if path.exists():
            known = json.loads(path.read_text(encoding="utf-8"))
            language.nav_translations = {name: known[name] for name in ("Server", "Client", "REST API") if name in known}
    return config


def on_page_content(html, **_):
    return FILM.sub(
        r'<video class="pd-film" autoplay loop muted playsinline controls preload="metadata" aria-label="\1" '
        r'src="\2"></video>', html)

