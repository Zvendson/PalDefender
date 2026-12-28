"""Builds the wiki of version 2 into v2/ of the first wiki, so that both are one site."""
import subprocess
import sys
from pathlib import Path


def on_post_build(config, **_):
    subprocess.run([sys.executable, "-m", "mkdocs", "build", "--strict", "--quiet",
                    "--config-file", str(Path(__file__).parent / "v2" / "mkdocs.yml"),
                    "--site-dir", str(Path(config["site_dir"]).resolve() / "v2")], check=True)
