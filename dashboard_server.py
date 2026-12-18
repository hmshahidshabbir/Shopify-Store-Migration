"""Shopify Theme Data Importer - desktop dashboard v2.

Runs the importer exe in the background and answers its CMD questions from the forms.
- Opens in its OWN native window (pywebview). Built into ImporterDashboard.exe by build_exe.bat.
- Listens on 127.0.0.1 only, checks the Host header, secrets stay in memory.
- Test connection, pre-import counts, saved profiles, run history.
Only the standard library plus pywebview (for the window) are needed.
"""
import os, re, sys, json, time, codecs, secrets, threading, subprocess, webbrowser, traceback
import urllib.request, urllib.error, urllib.parse
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

if sys.stdout is None: sys.stdout = open(os.devnull, "w")   # --noconsole builds
if sys.stderr is None: sys.stderr = open(os.devnull, "w")

FROZEN = getattr(sys, "frozen", False)
HERE = os.path.dirname(sys.executable) if FROZEN else os.path.dirname(os.path.abspath(__file__))
RES = getattr(sys, "_MEIPASS", HERE)
EXE = "Shopify_Theme_Data_Importer.exe"
APP = "shopify-importer-dashboard"
PORT0 = int(os.environ.get("PORT", 8765))
KEY = secrets.token_hex(16)
RUNS = os.path.join(HERE, "runs")
PROFILES = os.path.join(HERE, "profiles.json")
INSTANCE = os.path.join(HERE, "instance.json")
API_VER = os.environ.get("SHOPIFY_API_VERSION", "2026-04")
HOSTS = set()
PORT = PORT0

S = dict(p=None, buf="", pos=0, A={}, sent={}, done=True, code=None, t0=0, ping=0, last_out=0, popups=[], lock=threading.Lock())
SECRET = {"demo_password", "src_token", "dst_token", "src_secret", "dst_secret"}
META_KEYS = ("mode", "demo_url", "src_domain", "dst_domain", "steps", "pagetype")
PKEYS = ("mode", "demo_url", "src_domain", "dst_domain", "src_method", "dst_method", "steps", "pagetype")
ANSI = re.compile(r"\x1b\[[0-9;?]*[A-Za-z]")
DOM = re.compile(r"^[a-z0-9][a-z0-9-]*\.myshopify\.com$")
NEED = {"src": ["read_products", "read_files", "read_content"],
        "dst": ["write_products", "write_files", "write_content", "read_themes"]}


# ---------------------------------------------------------------- importer exe
def find_tool():
    if os.environ.get("TOOL_CMD"):
        return os.environ["TOOL_CMD"].split(), HERE
    tp = os.path.join(HERE, "tool_path.txt")
    if os.path.exists(tp):
        p = open(tp, encoding="utf-8").read().strip().strip('"')
        if os.path.isfile(p):
            return [p], os.path.dirname(p)
    home = os.path.expanduser("~")
    roots = [HERE, os.path.dirname(HERE), os.getcwd()] + [os.path.join(home, d) for d in ("Desktop", "Downloads", "Documents")]
    for r in roots:
        for dp, dn, fn in os.walk(r):
            if dp[len(r):].count(os.sep) > 3:
                dn[:] = []
                continue
            if EXE in fn:
                return [os.path.join(dp, EXE)], dp
    return None, None


def pick(buf, pos, A):
    """Return (key, value) for the prompt the tool is waiting on, else None."""
    t = buf[pos:]
    if not t.strip():
        return None
    tail = t[-320:]
    big = buf[-900:]
    E = lambda p: re.search(p + r"\s*\Z", tail)
    ctx = "src" if buf.rfind("SOURCE store") > max(buf.rfind("DESTINATION store"), buf.rfind("Aapke naye store")) else "dst"
    key = None
    if (E(r"Band karne ke liye Enter dabao\.*") or E(r"(?i)(Enter|koi bhi key) (dabao|dabayen|dabayein|press karo)[^\n]*")
            or E(r"(?i)Press (Enter|any key)[^\n]*")): return "end", "\n"
    if E(r"Number likho \(1-2\):"): key = "mode"
    elif E(r"Enter = 1\):"): key = ctx + "_method"
    elif E(r"Client ID \(API key\):"): key = ctx + "_id"
    elif E(r"Client Secret:"): key = ctx + "_secret"
    elif E(r"[Aa]ccess token \(shpat_[^)]*\):"): key = ctx + "_token"
    elif E(r"1\) Demo store ka URL[^\n]*:"): key = "demo_url"
    elif E(r"2\) Demo store ka password[^\n]*:"): key = "demo_password"
    elif E(r"3\) Aapka apna Shopify store domain[^\n]*:"): key = "dst_domain"
    elif E(r"old-client-store\.myshopify\.com\):"): key = "src_domain"
    elif E(r"happy-tail-store\.myshopify\.com\):"): key = "dst_domain"
    elif E(r"Number likho \(1-[56]\):"):
        key = "pagetype" if big.rfind("Home page") > big.rfind("Sirf Images") else "steps"
    if key is None: return None
    v = A.get(key)
    return None if v is None else (key, str(v))


def emit(text):
    for k in SECRET:                      # never let a secret reach the log
        v = S["A"].get(k)
        if v and len(str(v)) > 3:
            text = text.replace(str(v), "••••••")
    S["buf"] += text


def respond():
    with S["lock"]:
        r = pick(S["buf"], S["pos"], S["A"])
        if not r or S["p"] is None: return
        key, val = r
        S["sent"][key] = S["sent"].get(key, 0) + 1
        if key != "end" and S["sent"][key] > 3:            # tool keeps re-asking: let the human take over
            return
        try:
            S["p"].stdin.write((val.strip("\n") + "\n").encode("utf-8")); S["p"].stdin.flush()
        except Exception:
            return
        emit(("\n» " + ("••••••" if key in SECRET else val.strip()) + "\n") if key != "end" else "\n")
        S["pos"] = len(S["buf"])


def save_run(code):
    try:
        os.makedirs(RUNS, exist_ok=True)
        now = datetime.now()
        meta = {k: S["A"].get(k) for k in META_KEYS}
        meta.update(time=now.isoformat(timespec="seconds"), code=code, secs=int(time.time() - S["t0"]))
        name = now.strftime("%Y%m%d_%H%M%S") + ".json"
        with open(os.path.join(RUNS, name), "w", encoding="utf-8") as f:
            json.dump({"meta": meta, "log": S["buf"]}, f, ensure_ascii=False)
    except Exception:
        pass


def finalize(p):
    """Mark the run finished exactly once (called by the reader and by the waiter)."""
    with S["lock"]:
        if S["done"] or S["p"] is not p: return
        p.poll()
        emit("\n[Process finished, exit code %s]\n" % p.returncode)
        S["code"] = p.returncode
        save_run(p.returncode)
        S["done"] = True


def reader(p):
    dec = codecs.getincrementaldecoder("utf-8")("replace")
    while True:
        b = p.stdout.read(4096)
        if not b: break
        with S["lock"]:
            S["last_out"] = time.time()
            emit(ANSI.sub("", dec.decode(b)).replace("\r\n", "\n").replace("\r", "\n"))
        respond()
    p.wait()
    finalize(p)


def waiter(p):
    """The importer may leave a child process that keeps the pipe open (no EOF).
    Finish the run as soon as the importer itself has exited."""
    p.wait()
    time.sleep(1.5)
    finalize(p)


def dismiss_popups():
    """The importer shows native Windows message boxes (e.g. 'Import khatam ho gaya...') that block it
    until OK is pressed. Read their text, click OK automatically and show the text in the dashboard."""
    if os.name != "nt": return
    import ctypes
    from ctypes import wintypes
    u = ctypes.windll.user32
    u.FindWindowExW.argtypes = [wintypes.HWND, wintypes.HWND, wintypes.LPCWSTR, wintypes.LPCWSTR]
    u.FindWindowExW.restype = wintypes.HWND
    u.PostMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
    u.SendMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
    ENUM = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

    def text_of(h):
        b = ctypes.create_unicode_buffer(1024); u.GetWindowTextW(h, b, 1024); return b.value.strip()

    while not S["done"]:
        found = []

        def cb(h, _):
            try:
                if u.IsWindowVisible(h):
                    c = ctypes.create_unicode_buffer(64); u.GetClassNameW(h, c, 64)
                    if c.value == "#32770" and text_of(h) == "Shopify Theme Data Importer": found.append(h)
            except Exception:
                pass
            return True
        try: u.EnumWindows(ENUM(cb), 0)
        except Exception: pass
        for h in found:
            msg, child = "", None
            while True:
                child = u.FindWindowExW(h, child, "Static", None)
                if not child: break
                tx = text_of(child)
                if tx: msg = tx
            btn = u.FindWindowExW(h, None, "Button", None)
            if btn: u.SendMessageW(btn, 0x00F5, 0, 0)       # BM_CLICK on OK
            else: u.PostMessageW(h, 0x0010, 0, 0)            # WM_CLOSE
            with S["lock"]:
                S["popups"].append(msg or "(message)")
                emit("\n[Importer message] %s\n" % msg)
        time.sleep(0.4)


def start(A):
    cmd, cwd = find_tool()
    if not cmd: return "Importer .exe not found. Save its full path in the box at the top of this page."
    with S["lock"]:
        if not S["done"]: return "A run is already in progress."
        S.update(buf="", pos=0, A=A, sent={}, done=False, code=None, t0=time.time(), last_out=time.time(), popups=[])
    env = dict(os.environ, PYTHONUNBUFFERED="1", PYTHONIOENCODING="utf-8")
    try:
        p = subprocess.Popen(cmd, cwd=cwd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             bufsize=0, env=env, creationflags=0x08000000 if os.name == "nt" else 0)
    except Exception as e:
        S["done"] = True
        return "Could not start the importer: %s" % e
    S["p"] = p
    threading.Thread(target=reader, args=(p,), daemon=True).start()
    threading.Thread(target=waiter, args=(p,), daemon=True).start()
    threading.Thread(target=dismiss_popups, daemon=True).start()
    return None


# ---------------------------------------------------------------- shopify api
def norm_domain(d):
    d = re.sub(r"^https?://", "", str(d or "").strip().lower())
    return d.split("/")[0]


def http_json(url, data=None, headers=None, timeout=20):
    h = {"Content-Type": "application/json", "Accept": "application/json"}
    h.update(headers or {})
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None,
                                 headers=h, method="POST" if data is not None else "GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(r.read().decode("utf-8", "replace") or "{}")
    except urllib.error.HTTPError as e:
        try: body = json.loads(e.read().decode("utf-8", "replace"))
        except Exception: body = {}
        return e.code, body


def get_token(p, d):
    dom = norm_domain(d.get(p + "_domain"))
    if not DOM.match(dom): raise ValueError("dom")
    if str(d.get(p + "_method")) == "2":
        body = urllib.parse.urlencode({"grant_type": "client_credentials", "client_id": d.get(p + "_id", ""),
                                       "client_secret": d.get(p + "_secret", "")}).encode()
        req = urllib.request.Request("https://%s/admin/oauth/access_token" % dom, data=body,
                                     headers={"Content-Type": "application/x-www-form-urlencoded", "Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                tok = json.loads(r.read().decode("utf-8", "replace")).get("access_token")
        except urllib.error.HTTPError:
            raise ValueError("auth")
    else:
        tok = d.get(p + "_token", "")
    if not tok: raise ValueError("auth")
    return dom, tok


def gql(dom, tok, query):
    return http_json("https://%s/admin/api/%s/graphql.json" % (dom, API_VER), {"query": query},
                     {"X-Shopify-Access-Token": tok})


def api_test(d):
    p = "src" if d.get("which") == "src" else "dst"
    try:
        dom, tok = get_token(p, d)
        st, b = gql(dom, tok, "{ shop { name } currentAppInstallation { accessScopes { handle } } }")
    except ValueError as e:
        return {"ok": False, "err": str(e)}
    except Exception:
        return {"ok": False, "err": "net"}
    if st in (401, 403): return {"ok": False, "err": "auth"}
    data = (b or {}).get("data") or {}
    if st != 200 or not data.get("shop"):
        msg = ""
        try: msg = (b.get("errors") or [{}])[0].get("message", "")
        except Exception: pass
        return {"ok": False, "err": "other", "msg": msg or "HTTP %s" % st}
    have = {x["handle"] for x in ((data.get("currentAppInstallation") or {}).get("accessScopes") or [])}
    miss = [s for s in NEED[p] if not (s in have or s.replace("read_", "write_") in have)]
    return {"ok": True, "shop": data["shop"]["name"], "missing": miss}


CQ = {"products": "{ productsCount { count } }", "collections": "{ collectionsCount { count } }",
      "blogs": "{ blogsCount { count } }", "articles": "{ articlesCount { count } }", "pages": "{ pagesCount { count } }"}


def count_side(p, d):
    try:
        dom, tok = get_token(p, d)
    except ValueError as e:
        return {"err": str(e)}
    except Exception:
        return {"err": "net"}

    def one(k):
        try:
            st, b = gql(dom, tok, CQ[k])
            return k, int(list(b["data"].values())[0]["count"])
        except Exception:
            return k, None
    with ThreadPoolExecutor(5) as ex:
        res = dict(ex.map(one, CQ))
    if all(v is None for v in res.values()): return {"err": "fail"}
    return {"counts": res}


# ---------------------------------------------------------------- profiles / history
def load_profiles():
    try:
        with open(PROFILES, encoding="utf-8") as f: return json.load(f)
    except Exception:
        return {}


def save_profile(name, data, delete=False):
    name = str(name or "").strip()[:40]
    if not name or (name.startswith("__") and name != "__last__"): return
    P = load_profiles()
    if delete: P.pop(name, None)
    else: P[name] = {k: str(data[k]) for k in PKEYS if data.get(k) not in (None, "")}
    try:
        with open(PROFILES, "w", encoding="utf-8") as f: json.dump(P, f, ensure_ascii=False, indent=1)
    except Exception:
        pass


def history():
    out = []
    try:
        for n in sorted(os.listdir(RUNS), reverse=True)[:40]:
            if not n.endswith(".json"): continue
            try:
                with open(os.path.join(RUNS, n), encoding="utf-8") as f: out.append({"name": n, "meta": json.load(f).get("meta", {})})
            except Exception:
                pass
    except Exception:
        pass
    return out


# ---------------------------------------------------------------- http
class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def send(self, code, body, ctype="application/json"):
        b = body if isinstance(body, bytes) else (body if isinstance(body, str) else json.dumps(body)).encode("utf-8")
        self.send_response(code); self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)

    def host_ok(self): return self.headers.get("Host", "").lower() in HOSTS
    def authed(self): return self.headers.get("X-Key") == KEY

    def do_GET(self):
        if not self.host_ok(): return self.send(403, "{}")
        u = urllib.parse.urlparse(self.path); q = urllib.parse.parse_qs(u.query); path = u.path
        if path == "/":
            with open(os.path.join(RES, "index.html"), encoding="utf-8") as f:
                return self.send(200, f.read().replace("__KEY__", KEY), "text/html")
        if path == "/ping": return self.send(200, {"app": APP})
        if not self.authed(): return self.send(403, "{}")
        if path == "/api/tool":
            c, _ = find_tool()
            return self.send(200, dict(found=bool(c), path=c[0] if c else ""))
        if path == "/api/out":
            try: n = max(0, int(q.get("from", ["0"])[0]))
            except ValueError: n = 0
            with S["lock"]:
                alive = S["p"] is not None and S["p"].poll() is None
                return self.send(200, dict(text=S["buf"][n:], n=len(S["buf"]), done=S["done"], code=S["code"],
                                           alive=alive, popups=list(S["popups"]), idle=int(time.time() - S["last_out"]) if S["last_out"] else 0))
        if path == "/api/profiles": return self.send(200, load_profiles())
        if path == "/api/history": return self.send(200, history())
        if path == "/api/run":
            name = q.get("name", [""])[0]
            if re.match(r"^[\w\-]+\.json$", name) and os.path.isfile(os.path.join(RUNS, name)):
                with open(os.path.join(RUNS, name), encoding="utf-8") as f: return self.send(200, f.read())
        self.send(404, "{}")

    def do_POST(self):
        if not self.host_ok() or not self.authed(): return self.send(403, "{}")
        try: d = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0) or 0)) or b"{}")
        except Exception: d = {}
        path = self.path
        if path == "/api/ping":
            S["ping"] = time.time(); return self.send(200, "{}")
        if path == "/api/tool":
            p = str(d.get("path", "")).strip().strip('"')
            if os.path.isfile(p):
                with open(os.path.join(HERE, "tool_path.txt"), "w", encoding="utf-8") as f: f.write(p)
            return self.send(200, "{}")
        if path == "/api/start": return self.send(200, dict(error=start(d)))
        if path == "/api/send" and S["p"] and not S["done"]:
            txt = str(d.get("text", ""))
            with S["lock"]:
                try: S["p"].stdin.write((txt + "\n").encode("utf-8")); S["p"].stdin.flush()
                except Exception: pass
                emit("\n» " + ("••••••" if d.get("secret") else txt) + "\n"); S["pos"] = len(S["buf"])
            return self.send(200, "{}")
        if path == "/api/stop" and S["p"] and not S["done"]:
            S["p"].kill(); return self.send(200, "{}")
        if path == "/api/test": return self.send(200, api_test(d))
        if path == "/api/counts":
            res = {}
            for p in [x for x in d.get("sides", []) if x in ("src", "dst")]:
                res[p] = count_side(p, d)
            return self.send(200, res)
        if path == "/api/profiles":
            save_profile(d.get("name"), d.get("data") or {}, bool(d.get("delete")))
            return self.send(200, load_profiles())
        if path == "/api/openurl":
            try:
                u = urllib.parse.urlparse(str(d.get("url", "")))
                if u.scheme == "https" and (u.hostname or "").endswith((".myshopify.com", "admin.shopify.com")):
                    webbrowser.open(u.geturl())
            except Exception:
                pass
            return self.send(200, "{}")
        self.send(200, "{}")


# ---------------------------------------------------------------- native window / lifecycle
def alive(port):
    try:
        with urllib.request.urlopen("http://127.0.0.1:%d/ping" % port, timeout=1.5) as r:
            return json.loads(r.read().decode()).get("app") == APP
    except Exception:
        return False


def msgbox(text):
    try:
        if os.name == "nt":
            import ctypes
            ctypes.windll.user32.MessageBoxW(0, text, "Shopify Importer", 0x40)
            return
    except Exception:
        pass
    print(text)


def quit_now():
    try:
        p = S.get("p")
        if p is not None and not S["done"]: p.kill()     # window closed during an import: stop the importer
    except Exception:
        pass
    try: os.remove(INSTANCE)
    except OSError: pass
    os._exit(0)


def main():
    global PORT, HOSTS
    try:
        with open(INSTANCE, encoding="utf-8") as f: old = json.load(f).get("port")
        if old and alive(int(old)):
            msgbox("Shopify Importer is already running (check your taskbar)."); return
    except Exception:
        pass
    srv = None
    for port in range(PORT0, PORT0 + 25):                # first free port
        try:
            srv = ThreadingHTTPServer(("127.0.0.1", port), H); PORT = port; break
        except OSError:
            continue
    if srv is None:
        raise SystemExit("No free port found.")
    HOSTS = {"127.0.0.1:%d" % PORT, "localhost:%d" % PORT}
    url = "http://127.0.0.1:%d/" % PORT
    with open(INSTANCE, "w", encoding="utf-8") as f: json.dump({"port": PORT}, f)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    if os.environ.get("NO_BROWSER"):                     # headless (tests only)
        while True: time.sleep(1)
    import webview                                       # installed by build_exe.bat
    try: webview.settings["ALLOW_DOWNLOADS"] = True      # report downloads
    except Exception: pass
    webview.create_window("Shopify Importer", url, width=960, height=860, min_size=(720, 600))
    webview.start()
    quit_now()


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        err = traceback.format_exc()
        with open(os.path.join(HERE, "dashboard_error.log"), "a", encoding="utf-8") as f:
            f.write(datetime.now().isoformat() + "\n" + err + "\n")
        msgbox("Shopify Importer could not start. Details: dashboard_error.log")
        raise
