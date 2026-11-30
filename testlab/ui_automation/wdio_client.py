"""Minimal W3C WebDriver client for the embedded WDIO server (TCP 4445).

The app embeds tauri-plugin-wdio-webdriver under RIMLOC_AUTOMATION=1;
this client drives DOM controls (setValue fires React onChange) — the
focus-free fallback for path entry when the native panel cannot be
confirmed headlessly (PK-01..03, session runs).
"""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.request

BASE = 'http://127.0.0.1:4445'
PORT = 4445
EID = 'element-6066-11e4-a52e-4f735466cecf'


def _req(method: str, path: str, body=None, timeout: float = 10.0):
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(BASE + path, data=data, method=method,
                               headers={'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=timeout) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        try:
            return json.loads(e.read().decode() or '{}')
        except Exception:
            return {}


def wait_server(timeout: float = 30.0) -> bool:
    deadline = time.time() + timeout
    while time.time() < deadline:
        st = _req('GET', '/status')
        if st.get('value', {}).get('ready'):
            return True
        time.sleep(1.0)
    return False


class Session:
    def __init__(self):
        r = _req('POST', '/session', {
            'capabilities': {'alwaysMatch': {'browserName': 'wry'}}})
        self.sid = (r.get('value') or {}).get('sessionId')
        if not self.sid:
            raise RuntimeError(f'wdio session failed: {json.dumps(r)[:200]}')

    def close(self):
        if self.sid:
            _req('DELETE', f'/session/{self.sid}')
            self.sid = None

    def find(self, sel: str, timeout: float = 10.0):
        deadline = time.time() + timeout
        while time.time() < deadline:
            r = _req('POST', f'/session/{self.sid}/element',
                     {'using': 'css selector', 'value': sel})
            v = r.get('value') or {}
            eid = v.get(EID) or v.get('ELEMENT')
            if eid:
                return eid
            time.sleep(0.6)
        return None

    def click(self, eid) -> None:
        _req('POST', f'/session/{self.sid}/element/{eid}/click')

    def send_keys(self, eid, text: str) -> None:
        _req('POST', f'/session/{self.sid}/element/{eid}/clear')
        _req('POST', f'/session/{self.sid}/element/{eid}/value',
             {'text': text})

    def value(self, eid) -> str:
        r = _req('GET', f'/session/{self.sid}/element/{eid}/attribute/value')
        return (r.get('value') or '') if isinstance(r.get('value'), str) \
            else ''

    def set_path_and_confirm(self, testid: str, path: str,
                             next_testids=('wizard.next',)) -> str:
        """Fill a path input and click the advancing button; returns the
        round-tripped input value (== path on success)."""
        el = self.find(f'[data-testid="{testid}"]', timeout=15)
        if not el:
            raise RuntimeError(f'wdio: input {testid} not found')
        self.send_keys(el, path)
        time.sleep(0.8)
        got = self.value(el)
        for nid in next_testids:
            btn = self.find(f'[data-testid="{nid}"]', timeout=8)
            if btn:
                self.click(btn)
                time.sleep(1.5)
                break
        return got
