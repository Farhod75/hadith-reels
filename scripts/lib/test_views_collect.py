"""scripts/views - P541: a short browser file stops the report instead of passing as "ok"."""
import datetime as dt
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
VIEWS = os.path.join(os.path.dirname(HERE), "views")
_spec = importlib.util.spec_from_file_location("views_collect", os.path.join(VIEWS, "collect.py"))
vc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vc)

TODAY = dt.date(2027, 1, 1)


def js(name):
    with open(os.path.join(VIEWS, name), encoding="utf-8") as fh:
        return fh.read()


@pytest.mark.parametrize("text,want", [
    ("Jan 1, 12:15 PM", dt.date(2027, 1, 1)),            # this year, no year shown
    ("Dec 12, 2026, 1:50 PM", dt.date(2026, 12, 12)),    # TikTok since 2027-01-01: comma after the year
    ("Dec 12, 2026 1:50 PM", dt.date(2026, 12, 12)),     # the older form
    ("Dec 30, 9:00 AM", dt.date(2026, 12, 30)),          # no year and still ahead: last year
    ("1 январь 2027 г. 10:25", dt.date(2027, 1, 1)),
    ("31 дек 2026 г.", dt.date(2026, 12, 31)),           # Meta's short month was not read before
    ("5 мая 2026 г.", dt.date(2026, 5, 5)),
    ("7 март 2026 г.", dt.date(2026, 3, 7)),
])
def test_p541_post_dates(text, want):
    assert vc.post_date(text, TODAY) == want


def test_p541_tt_js_takes_both_date_forms():
    rx = re.search(r"const DATE = /(.+)/;", js("tt.js")).group(1)
    for s in ("Jan 1, 12:15 PM", "Dec 12, 2026, 1:50 PM", "Dec 12, 2026 1:50 PM"):
        assert re.match(rx, s), s
    assert not re.match(rx, "2026-12-12 13:50")


def test_p541_an_incomplete_file_is_named():
    rows = [{"id": str(i)} for i in range(466)]
    assert "526" in vc.incomplete("yt", {"expected": 526, "error": None, "rows": rows})
    assert vc.incomplete("yt", {"rows": rows})           # a file from the old yt.js has no count to check
    assert vc.incomplete("fb", {"error": "do not meet", "rows": rows}) == "do not meet"
    assert vc.incomplete("yt", {"expected": 466, "error": None, "rows": rows}) is None
    assert vc.incomplete("tt", {"error": None, "rows": rows}) is None


def test_p541_a_short_file_stops_before_anything_is_written(tmp_path, monkeypatch):
    (tmp_path / "views-yt.json").write_text(json.dumps({"expected": 2, "error": None, "rows": [{"id": "a"}]}))
    out = tmp_path / "out"
    monkeypatch.setattr(vc, "OUT", str(out))
    monkeypatch.setattr(vc, "parse_tracker", lambda: [])
    monkeypatch.setattr(sys, "argv", ["collect.py", "--raw", str(tmp_path), "--skip", "tg"])
    with pytest.raises(SystemExit) as e:
        vc.main()
    assert "1 rows, Studio says 2" in str(e.value)
    assert not out.exists()


def test_p541_raw_folder_is_the_one_with_the_newest_files(tmp_path):
    temp = tmp_path / "Temp" / ".playwright-mcp"
    app = tmp_path / "AnthropicClaude" / "app-6.28899.6" / ".playwright-mcp"
    env = {"LOCALAPPDATA": str(tmp_path), "TEMP": str(tmp_path / "Temp")}
    assert vc.raw_default(env) == str(temp)              # nothing anywhere: %TEMP%
    for d, t in ((temp, 2000), (app, 1000)):
        d.mkdir(parents=True)
        (d / "views-yt.json").write_text("{}")
        os.utime(str(d / "views-yt.json"), (t, t))
    assert vc.raw_default(env) == str(temp)
    os.utime(str(app / "views-yt.json"), (3000, 3000))
    assert vc.raw_default(env) == str(app)
    assert vc.raw_default(dict(env, HR_PLAYWRIGHT_DIR="X")) == "X"


# A Studio list of 7 Shorts, 2 to a page, that turns a page DELAY ms after the click; a click during
# the wait moves on one page more, as Studio does (seen live 2027-01-01: 91-120 -> 151-180).
FAKE_STUDIO = """
const N = 7, SIZE = 2, DROP = %(drop)s, DELAY = %(delay)d;
let shown = 0, target = 0;
const last = Math.ceil(N / SIZE) - 1;
const all = [...Array(N).keys()];
const pageIds = p => all.slice(p * SIZE, p * SIZE + SIZE).filter(i => i !== DROP);
const row = i => ({ querySelector: s => s.startsWith('a[') ? { getAttribute: () => '/video/id' + i + '/edit' }
                                                           : { innerText: 'v' + i } });
const next = { hasAttribute: () => false, getAttribute: () => String(shown === last),
               click: () => { target = Math.min(last, target + 1); const t = target; setTimeout(() => { shown = t; }, DELAY); } };
globalThis.document = {
  querySelectorAll: () => pageIds(shown).map(row),
  querySelector: s => s === '#navigate-after' ? next : s === 'ytcp-table-footer'
    ? { innerText: 'Rows per page: 2 ' + (shown * SIZE + 1) + '\\u2013' + (shown * SIZE + pageIds(shown).length) + ' of about ' + N }
    : pageIds(shown).map(row)[0] };
const f = eval(require('fs').readFileSync(process.argv[2], 'utf8').replace(/^\\/\\/.*$/gm, ''));
f().then(r => console.log(JSON.stringify(r)));
"""


def run_yt(tmp_path, drop="null", delay=10):
    node = shutil.which("node")
    if not node:
        pytest.skip("node is not installed")
    p = tmp_path / "studio.cjs"
    p.write_text(FAKE_STUDIO % {"drop": drop, "delay": delay}, encoding="utf-8")
    r = subprocess.run([node, str(p), os.path.join(VIEWS, "yt.js")], capture_output=True, text=True,
                       encoding="utf-8", timeout=90)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)


def test_p541_yt_js_waits_for_a_slow_page(tmp_path):
    r = run_yt(tmp_path, delay=3200)                     # slower than the old fixed 2.5 s
    assert r["error"] is None
    assert [x["id"] for x in r["rows"]] == ["id%d" % i for i in range(7)]


def test_p541_yt_js_reports_a_row_studio_left_out(tmp_path):
    r = run_yt(tmp_path, drop="3")
    assert r["expected"] == 7 and len(r["rows"]) == 6
    assert "6 rows, Studio says 7" in r["error"] and "4-4" in r["error"]
