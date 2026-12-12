"""scripts/termux/release.py's tag step."""
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(_ROOT / "scripts" / "termux"))

import release  # noqa: E402


def test_tag_is_lightweight_despite_signed_tag_config(monkeypatch):
    calls = []
    monkeypatch.setattr(release, "git", lambda *args: calls.append(args) or "")

    release.create_tag("v1.2.3+termux.1")

    assert calls == [("-c", "tag.gpgSign=false", "tag", "v1.2.3+termux.1")]
