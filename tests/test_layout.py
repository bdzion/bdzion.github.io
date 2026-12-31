"""Smoke-test the built site at phone, tablet and laptop widths when Chrome is installed."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
import re
import shutil
import subprocess
import tempfile
import threading
import unittest

SITE = Path(__file__).resolve().parents[1] / '_site'
CHROME = shutil.which('google-chrome') or shutil.which('chrome')
HARNESS = b"""<!doctype html><meta charset="utf-8"><body><script>
const errors = [];
function check(ok, msg) { if (!ok) errors.push(msg); }

async function test(name, width) {
  const frame = document.createElement('iframe');
  frame.width = width;
  frame.height = 860;
  const ready = new Promise(resolve => { frame.onload = resolve; });
  frame.src = name + '.html';
  document.body.append(frame);
  await ready;
  const doc = frame.contentDocument;
  const tag = name + ' @' + width;
  const find = selector => doc.querySelector(selector);
  const box = selector => find(selector).getBoundingClientRect();
  check(!!find('main h1'), tag + ' missing title');
  const overflow = doc.documentElement.scrollWidth - doc.documentElement.clientWidth;
  check(overflow <= 1, tag + ' horizontal overflow ' + overflow);
  if (name === 'index') {
    const portrait = box('.hero-photo img');
    const identity = box('.home-identity');
    check(portrait.width > 0 && find('.hero-photo img').naturalWidth, tag + ' portrait');
    check(identity.right <= box('.headshot-frame').left + 1, tag + ' header overlap');
    check(box('.academic-home .actions a').top < 860, tag + ' project link below fold');
    check(box('.field-bar').height > 0, tag + ' field chart');
    const counts = [...doc.querySelectorAll('.field-counts li strong')].map(el => Number(el.textContent));
    check(counts.reduce((a,b) => a+b,0) === 756, tag + ' field count');
  }
  if (name === 'publications') {
    const form = find('#publication-lookup');
    const input = find('#lookup-term');
    const shown = () => doc.querySelectorAll('.publication-entry:not([hidden])').length;
    const total = shown();
    check(!form.hidden && box('#lookup-term').top < 650, tag + ' search position');
    find('.quick-filters button').click();
    check(shown() > 0 && shown() < total, tag + ' topic filter');
    input.value = 'Process-informed machine learning for field-level';
    form.requestSubmit();
    check(shown() === 1 && !find('#pub-topic').value, tag + ' lookup after topic filter');
    find('#pub-reset').click();
    check(shown() === total && !input.value, tag + ' reset');
    find('.pub-bars button').click();
    check(!!find('#pub-year').value && shown() > 0 && shown() < total, tag + ' year filter');
  }
  frame.remove();
}

(async () => {
  try {
    for (const w of [390, 820, 1348]) {
      for (const n of ['index','publications','projects','research','teaching','experience','collaboration','cv','contact']) {
        await test(n,w);
      }
    }
  } catch(err) { errors.push(String(err)); }
  document.body.textContent = JSON.stringify(errors);
})();
</script>"""

class SiteHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        if self.path != '/check-layout':
            return super().do_GET()
        self.send_response(200)
        self.send_header('Content-Type', 'text/html')
        self.end_headers()
        self.wfile.write(HARNESS)


@unittest.skipUnless(CHROME and (SITE/'index.html').exists(), 'Requires Google Chrome and a Quarto build')
class LayoutTest(unittest.TestCase):
    def test_responsive_pages_and_search(self):
        handler = partial(SiteHandler, directory=str(SITE))
        with ThreadingHTTPServer(('127.0.0.1', 0), handler) as server, tempfile.TemporaryDirectory() as profile:
            threading.Thread(target=server.serve_forever, daemon=True).start()
            try:
                result = subprocess.run([
                    CHROME, '--headless', '--disable-background-networking',
                    '--user-data-dir=' + profile, '--dump-dom', '--virtual-time-budget=20000',
                    f'http://127.0.0.1:{server.server_port}/check-layout'
                ], capture_output=True, text=True, timeout=75)
            finally:
                server.shutdown()
            self.assertEqual(result.returncode, 0, result.stderr[-1000:])
            body = re.search(r'<body>(\[.*?\])</body>', result.stdout)
            self.assertIsNotNone(body, 'Layout checks did not finish')
            self.assertEqual(json.loads(body[1]), [])


if __name__ == '__main__':
    unittest.main()
