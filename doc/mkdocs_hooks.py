# SPDX-License-Identifier: GPL-3.0-or-later
#
# SPDX-FileCopyrightText: 2026 CERN

"""MkDocs hooks for the Cheby user guide.

Before each build, run cheby on the example in doc/srcs so that the pages can
include the generated files with pymdownx.snippets.  Also add the cheby version
to the footer.
"""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRCS = ROOT / "doc" / "srcs"
CHEBY = [sys.executable, str(ROOT / "proto" / "cheby-local.py")]


def _cheby(*args):
    return subprocess.run(
        CHEBY + list(args), check=True, capture_output=True, text=True
    ).stdout


def _write(path, text):
    # Only write if changed, to avoid a rebuild loop with 'mkdocs serve'.
    if not path.exists() or path.read_text() != text:
        path.write_text(text)


def _version():
    # Use the command line so that the [tool.setuptools_scm] settings of
    # pyproject.toml (e.g. local_scheme) apply, as for the package itself.
    try:
        return subprocess.run(
            [sys.executable, "-m", "setuptools_scm"],
            cwd=ROOT, check=True, capture_output=True, text=True,
        ).stdout.strip() or None
    except (OSError, subprocess.CalledProcessError):
        return None


def on_config(config):
    # pymdownx.snippets resolves base_path from the current directory: make it
    # relative to this config file instead.
    snippets = config.mdx_configs.get("pymdownx.snippets", {})
    config_dir = Path(config.config_file_path).parent
    snippets["base_path"] = [
        str((config_dir / p).resolve()) for p in snippets.get("base_path", [])
    ]

    version = _version()
    if version:
        parts = [config.copyright, f"Cheby {version}"]
        config.copyright = " &mdash; ".join(p for p in parts if p)
    return config


def on_pre_build(config):
    src = str(SRCS / "counter.cheby")

    # Entity part of the generated VHDL.
    vhdl = _cheby("gen-hdl", "-i", src)
    m = re.search(r"^entity .*?^end .*?$", vhdl, re.M | re.S)
    _write(SRCS / "counter_entity.vhdl", m.group(0) + "\n")

    # C header.
    _write(SRCS / "counter.h", _cheby("gen-c", "-i", src))

    # Markdown documentation, with headings shifted down one level so that
    # they nest under the page title.
    doc = _cheby("gen-doc", "--doc=md", "-i", src)
    doc = re.sub(r"^#", "##", doc, flags=re.M)
    _write(SRCS / "counter-doc.md", doc)
