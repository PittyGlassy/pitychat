import os, base64, random, string, sqlite3, threading, time, requests
from flask import Flask, render_template, request, session, redirect, jsonify, Response
from flask_socketio import SocketIO, emit, join_room
from werkzeug.security import generate_password_hash, check_password_hash
import login_ui, chat_ui

def d(s): return base64.b64decode(s).decode("utf-8")

U_API = d("aHR0cHM6Ly91c2Vycy5yb2Jsb3guY29tL3YxL3VzZXJuYW1lcy91c2Vycw==")
P_API = d("aHR0cHM6Ly91c2Vycy5yb2Jsb3guY29tL3YxL3VzZXJzLw==")
A_API = d("aHR0cHM6Ly90aHVtYm5haWxzLnJvYmxveC5jb20vdjEvdXNlcnMvYXZhdGFyLWhlYWRzaG90P3VzZXJJZHM9")
PRES_API = d("aHR0cHM6Ly9wcmVzZW5jZS5yb2Jsb3guY29tL3YxL3ByZXNlbmNlL3VzZXJz")
SVG_NS = "http://www.w3." + "org/2000/svg"

os.makedirs("templates", exist_ok=True)
open("templates/login.html", "w", encoding="utf-8").write(login_ui.get_html())
open("templates/chat.html", "w", encoding="utf-8").write(chat_ui.get_html())

db = sqlite3.connect("messenger.db")
db.execute("CREATE TABLE IF NOT EXISTS users (id INT PRIMARY KEY, name TEXT, av TEXT, pwd TEXT, email TEXT)")
for col in ("pwd", "email"):
    try: db.execute(f"ALTER TABLE users ADD COLUMN {col} TEXT")
    except: pass
db.execute("CREATE TABLE IF NOT EXISTS devices (uid INT, did TEXT, UNIQUE(uid, did))")
db.execute("CREATE TABLE IF NOT EXISTS friends (u1 INT, u2 INT, UNIQUE(u1, u2))")
db.execute("CREATE TABLE IF NOT EXISTS msgs (id INTEGER PRIMARY KEY AUTOINCREMENT, s INT, r TEXT, txt TEXT)")
db.commit()
db.close()

app = Flask(__name__)
app.secret_key = "rblx_secret_key"
sio = SocketIO(app, cors_allowed_origins="*", max_http_buffer_size=20000000)
pending, login_check, in_game, online_sids = {}, {}, set(), {}

def track():
    while True:
        try:
            c = sqlite3.connect("messenger.db")
            uids = [uid for (uid,) in c.execute("SELECT id FROM users").fetchall()]
            c.close()
            if uids:
                res = requests.post(PRES_API, json={"userIds": uids}, timeout=5)
                if res.status_code == 200:
                    for p in res.json().get("userPresences", []):
                        uid = p.get("userId")
                        in_game.add(uid) if p.get("userPresenceType") == 2 else in_game.discard(uid)
        except Exception: pass
        time.sleep(4)

threading.Thread(target=track, daemon=True).start()

@app.route("/icon.svg")
def icon():
    svg = login_ui.el("svg", login_ui.el("rect", None, 'width="128" height="128" fill="#16171a"') + login_ui.el("rect", None, 'x="16" y="16" width="96" height="96" fill="none" stroke="#5865f2" stroke-width="12"') + login_ui.el("polygon", None, 'points="48,48 80,48 80,80 48,80" fill="#f2f3f5"'), f'xmlns="{SVG_NS}" viewBox="0 0 128 128"')
    return Response(svg, mimetype="image/svg+xml")

@app.route("/manifest.json")
def manifest():
    return jsonify({"name": "PityChat", "short_name": "PityChat", "start_url": "/chat", "display": "standalone", "background_color": "#111214", "theme_color": "#111214", "icons": [{"src": "/icon.svg", "sizes": "512x512", "type": "image/svg+xml", "purpose": "any"}]})

@app.route("/download")
def download_app():
    url = request.host_url.rstrip("/")
    vbs = f'Set s = CreateObject("WScript.Shell")\r\nSet d = s.CreateShortcut(s.SpecialFolders("Desktop") & "\\PityChat.lnk")\r\nd.TargetPath = "{url}"\r\nd.Save\r\nMsgBox "Ярлык PityChat добавлен на Рабочий стол!", 64, "PityChat"\r\n'
    return Response(vbs.encode("cp1251"), mimetype="application/octet-stream", headers={"Content-Disposition": "attachment; filename=Install_PityChat.vbs"})

@app.route("/status")
def status():
    u = session.get("user")
    return jsonify({"in_game": bool(u and u["id"] in in_game)})
@app.route("/", methods=["GET", "POST"])
def login():
    if "user" in session: return redirect("/chat")
    err, step, uname, code, info_t = None, 1, "", "", ""
    if request.method == "POST":
        act = request.form.get("act")
        uname = request.form.get("uname", "").strip()
        email = request.form.get("email", "").strip()
        pwd = request.form.get("pwd", "")
        did = request.form.get("did", "unknown")
        c = sqlite3.connect("messenger.db")
        if act == "reg":
            if len(pwd) < 4: err = "Пароль от 4 символов!"
            elif "@" not in email: err = "Укажите корректный Email!"
            elif c.execute("SELECT id FROM users WHERE LOWER(name)=LOWER(?) AND pwd IS NOT NULL", (uname,)).fetchone(): err = "Аккаунт уже создан! Нажмите «Войти»."
            else:
                r = requests.post(U_API, json={"usernames": [uname], "excludeBannedUsers": True}).json()
                ulist = r.get("data", [])
                if not ulist: err = "Аккаунт не найден в Roblox!"
                else:
                    u = next(iter(ulist))
                    code = "RBLX-" + "".join(random.choices(string.ascii_uppercase + string.digits, k=6))
                    pending[uname.lower()] = {"c": code, "id": u["id"], "n": u["name"], "p": generate_password_hash(pwd), "e": email, "did": did}
                    info_t = f"Чтобы создать аккаунт, вставьте код в описание About профиля {u['name']}:"
                    step = 2
        elif act == "verify":
            rec = pending.get(uname.lower())
            if not rec: err = "Сессия истекла."
            elif rec["c"] in requests.get(f"{P_API}{rec['id']}").json().get("description", ""):
                av_r = requests.get(f"{A_API}{rec['id']}&size=150x150&format=Png&isCircular=false").json()
                av_list = av_r.get("data", [])
                av = next(iter(av_list)).get("imageUrl", "") if av_list else ""
                c.execute("INSERT OR REPLACE INTO users (id, name, av, pwd, email) VALUES (?,?,?,?,?)", (rec["id"], rec["n"], av, rec["p"], rec["e"]))
                c.execute("INSERT OR IGNORE INTO devices VALUES (?,?)", (rec["id"], did))
                c.commit()
                session["user"] = {"id": rec["id"], "name": rec["n"], "avatar": av}
                del pending[uname.lower()]
                c.close()
                return redirect("/chat")
            else:
                err, step, code = "Код не найден в About!", 2, rec["c"]
                info_t = f"Вставьте код в описание About профиля {rec['n']}:"
        elif act == "login":
            row = c.execute("SELECT id, name, av, pwd, email FROM users WHERE LOWER(name)=LOWER(?)", (uname,)).fetchone()
            if not row: err = "Неверный ник или пароль!"
            else:
                uid, rname, rav, rpwd, remail = row
                if not rpwd or not check_password_hash(rpwd, pwd): err = "Неверный ник или пароль!"
                else:
                    is_known = c.execute("SELECT 1 FROM devices WHERE uid=? AND did=?", (uid, did)).fetchone()
                    someone_online = bool(online_sids.get(uid))
                    if is_known and not someone_online:
                        session["user"] = {"id": uid, "name": rname, "avatar": rav}
                        c.close()
                        return redirect("/chat")
                    code = "RBLX-" + "".join(random.choices(string.ascii_uppercase + string.digits, k=6))
                    if someone_online:
                        login_check[rname.lower()] = {"uid": uid, "name": rname, "av": rav, "code": code, "did": did, "approved": False}
                        ua = request.headers.get("User-Agent", "Устройство")[:45]
                        sio.emit("ask_dev", {"did": did, "ua": ua}, room=f"u_{uid}")
                        step, uname = 3, rname
                    else:
                        pending[rname.lower()] = {"c": code, "id": uid, "n": rname, "p": rpwd, "e": remail, "did": did}
                        info_t = f"На аккаунте сейчас никого нет. Подтвердите вход с нового устройства, вставив код в About профиля {rname}:"
                        step, uname = 2, rname
        elif act == "check_dev":
            rec = login_check.get(uname.lower())
            if not rec: err = "Сессия входа истекла."
            elif rec["approved"] or rec["code"] in requests.get(f"{P_API}{rec['uid']}").json().get("description", ""):
                c.execute("INSERT OR IGNORE INTO devices VALUES (?,?)", (rec["uid"], rec["did"]))
                c.commit()
                session["user"] = {"id": rec["uid"], "name": rec["name"], "avatar": rec["av"]}
                del login_check[uname.lower()]
                c.close()
                return redirect("/chat")
            else:
                err, step, code = "Вход еще не разрешен и код не найден в About!", 3, rec["code"]
        c.close()
    return render_template("login.html", error=err, step=step, uname=uname, code=code, info_text=info_t)

@app.route("/add", methods=["POST"])
def add():
    if "user" not in session: return redirect("/")
    fn, mid = request.form.get("fname", "").strip(), session["user"]["id"]
    c = sqlite3.connect("messenger.db")
    fr = c.execute("SELECT id, name FROM users WHERE LOWER(name)=LOWER(?)", (fn,)).fetchone()
    if not fr: session["info"] = "Не найден"
    else:
        fid, fname = fr
        if fid == mid: session["info"] = "Это вы"
        else:
            c.execute("INSERT OR IGNORE INTO friends VALUES (?,?)", (mid, fid))
            c.execute("INSERT OR IGNORE INTO friends VALUES (?,?)", (fid, mid))
            c.commit()
            session["info"] = f"Добавлен: {fname}"
    c.close()
    return redirect("/chat")

@app.route("/chat")
def chat():
    if "user" not in session: return redirect("/")
    mid, tid = session["user"]["id"], request.args.get("t", "0")
    ig = mid in in_game
    if tid == "srv" and not ig: return redirect("/chat?t=0")
    info = session.pop("info", None)
    c = sqlite3.connect("messenger.db")
    frs = c.execute("SELECT u.id, u.name, u.av FROM users u JOIN friends f ON u.id=f.u2 WHERE f.u1=?", (mid,)).fetchall()
    if tid == "0":
        title = "# Общий канал"
        msgs = c.execute("SELECT u.name, u.av, m.txt FROM msgs m JOIN users u ON m.s=u.id WHERE m.r='0' ORDER BY m.id ASC LIMIT 50").fetchall()
    elif tid == "srv":
        title = "# Игровая сессия"
        msgs = c.execute("SELECT u.name, u.av, m.txt FROM msgs m JOIN users u ON m.s=u.id WHERE m.r='srv' ORDER BY m.id ASC LIMIT 50").fetchall()
    else:
        tu = c.execute("SELECT name FROM users WHERE id=?", (int(tid),)).fetchone()
        tname = next(iter(tu)) if tu else "Чат"
        title = f"ЛС: {tname}"
        msgs = c.execute("SELECT u.name, u.av, m.txt FROM msgs m JOIN users u ON m.s=u.id WHERE (m.s=? AND m.r=?) OR (m.s=? AND m.r=?) ORDER BY m.id ASC LIMIT 50", (mid, tid, int(tid), str(mid))).fetchall()
    c.close()
    return render_template("chat.html", user=session["user"], friends=frs, tid=tid, in_game=ig, title=title, msgs=msgs, msg_info=info)

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")

@sio.on("wait_dev")
def on_wait(d):
    join_room(f"wait_{d.get('did')}")

@sio.on("approve_dev")
def on_approve(d):
    u = session.get("user")
    did = d.get("did")
    if u and did:
        rec = login_check.get(u["name"].lower())
        if rec and rec["uid"] == u["id"] and rec["did"] == did:
            rec["approved"] = True
            emit("dev_ok", {"did": did}, room=f"wait_{did}")

@sio.on("join")
def on_join(d):
    u = session.get("user")
    if not u: return
    uid = u["id"]
    online_sids.setdefault(uid, set()).add(request.sid)
    join_room(f"u_{uid}")
    t = str(d.get("t", "0"))
    join_room("g" if t == "0" else ("srv_global" if t == "srv" else f"dm_{min(uid,int(t))}_{max(uid,int(t))}"))

@sio.on("disconnect")
def on_disc():
    u = session.get("user")
    if u and u["id"] in online_sids:
        online_sids[u["id"]].discard(request.sid)

@sio.on("rtc")
def on_rtc(d):
    u = session.get("user")
    if u and d.get("to"):
        d["from"] = str(u["id"])
        emit("rtc", d, room=f"u_{d['to']}")

@sio.on("send")
def on_send(d):
    u, txt, t = session.get("user"), d.get("txt", "").strip(), str(d.get("t", "0"))
    if not (u and txt): return
    c = sqlite3.connect("messenger.db")
    if t == "0":
        c.execute("INSERT INTO msgs (s, r, txt) VALUES (?,?,?)", (u["id"], "0", txt))
        emit("msg", {"n": u["name"], "av": u["avatar"], "txt": txt, "rt": "0"}, room="g")
    elif t == "srv":
        c.execute("INSERT INTO msgs (s, r, txt) VALUES (?,?,?)", (u["id"], "srv", txt))
        emit("msg", {"n": u["name"], "av": u["avatar"], "txt": txt, "rt": "srv"}, room="srv_global")
    else:
        tid = int(t)
        c.execute("INSERT INTO msgs (s, r, txt) VALUES (?,?,?)", (u["id"], str(tid), txt))
        rm = f"dm_{min(u['id'],tid)}_{max(u['id'],tid)}"
        emit("msg", {"n": u["name"], "av": u["avatar"], "txt": txt, "rt": str(tid)}, room=rm)
        if u["id"] != tid: emit("msg", {"n": u["name"], "av": u["avatar"], "txt": txt, "rt": str(u["id"])}, room=rm)
    c.commit()
    c.close()

port = int(os.environ.get("PORT", 5000))
sio.run(app, host="0.0.0.0", port=port)
