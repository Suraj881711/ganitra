"""Wave 380: service worker purana composer cache na de.

Jad: /sw.js par no-cache header nahi tha (send_static_file ka
lamba max-age), register bina updateViaCache ke tha, aur
precache/navigation plain fetch HTTP cache se purana shell
(purana composer) utha sakte the. Naya worker activate hone
par bhi khula page reload nahi hota tha.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = (ROOT / "app.py").read_text(encoding="utf-8")
BASE = (ROOT / "templates" / "base.html").read_text(encoding="utf-8")
SW = (ROOT / "static" / "sw.js").read_text(encoding="utf-8")


def test_sw_script_always_revalidates():
    assert 'resp.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"' in APP
    assert 'resp.headers["Service-Worker-Allowed"] = "/"' in APP


def test_register_bypasses_http_cache_and_checks_update():
    assert 'register("/sw.js", { updateViaCache: "none" })' in BASE
    assert "reg.update()" in BASE
    assert "visibilitychange" in BASE


def test_new_worker_reloads_open_page_once_not_first_install():
    assert "controllerchange" in BASE
    assert "hadController" in BASE
    assert "swReloaded" in BASE
    assert "window.location.reload()" in BASE


def test_precache_and_navigation_bypass_stale_http_cache():
    assert 'fetch(url, { cache: "reload" })' in SW
    assert 'fetch(req, { cache: "no-cache" })' in SW
    # error/502 page shell cache ko zeher na kare
    assert "if (resp && resp.ok)" in SW


def test_old_cache_purged_and_pins_moved():
    assert 'GANITRA_CACHE = "ganitra-static-v49"' in SW
    assert "ganitra-static-v47" not in SW
    assert '"/static/style.css?v=75"' in SW
    assert "v='75'" in BASE
    # activate par purane saare cache saaf, naya turant control le
    assert "caches.delete(key)" in SW
    assert "self.skipWaiting()" in SW
    assert "self.clients.claim()" in SW
