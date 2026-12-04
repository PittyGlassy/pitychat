import base64

LT, GT = chr(60), chr(62)

def el(t, body="", attr=""):
    a = f" {attr}" if attr else ""
    return f"{LT}{t}{a}{GT}" if body is None else f"{LT}{t}{a}{GT}{body}{LT}/{t}{GT}"

CDN = base64.b64decode("aHR0cHM6Ly9jZG4uc29ja2V0LmlvLzQuNy4yL3NvY2tldC5pby5taW4uanM=").decode()

CSS = (
    ":root,[data-theme=graphite]{--bg:#111214;--side:#16171a;--card:#1e2024;--inp:#26282d;--b:#2b2d33;--t:#f2f3f5;--m:#949ba4;--acc:#5865f2}"
    "[data-theme=midnight]{--bg:#0b0e14;--side:#0f131c;--card:#161b26;--inp:#1d2433;--b:#232b3d;--t:#e6edf3;--m:#7d8590;--acc:#2f81f7}"
    "[data-theme=light]{--bg:#fff;--side:#f6f7f9;--card:#eef0f4;--inp:#e5e7eb;--b:#dcdfe4;--t:#111827;--m:#6b7280;--acc:#2563eb}"
    "[data-theme=mono]{--bg:#0a0a0a;--side:#121212;--card:#1a1a1a;--inp:#242424;--b:#2e2e2e;--t:#ededed;--m:#888;--acc:#ededed}"
    "*{box-sizing:border-box;border-radius:0!important;font-family:-apple-system,BlinkMacSystemFont,sans-serif}"
    "body{background:var(--bg);color:var(--t);margin:0;min-height:100dvh;display:flex;justify-content:center;align-items:center;padding:16px}"
    ".box{background:var(--side);border:1px solid var(--b);padding:28px;width:100%;max-width:360px}"
    "h2{margin:0 0 6px;font-size:20px}.sub{color:var(--m);font-size:13px;margin-bottom:20px;line-height:1.4}"
    "input{width:100%;padding:12px;margin-bottom:12px;border:1px solid var(--b);background:var(--inp);color:var(--t);font-size:15px;outline:none}"
    "button{width:100%;padding:12px;border:none;font-size:14px;font-weight:500;cursor:pointer}"
    ".btn-acc{background:var(--acc);color:var(--fg,#fff);margin-bottom:8px}.btn-sec{background:transparent;border:1px solid var(--b);color:var(--t)}"
    ".code{background:var(--inp);border:1px solid var(--b);padding:12px;font-family:monospace;font-size:16px;text-align:center;margin:14px 0;user-select:all}"
    ".err{background:rgba(239,68,68,.12);border:1px solid rgba(239,68,68,.3);color:#f87171;padding:10px;font-size:13px;margin-bottom:14px}"
)

JS = (
    'document.documentElement.dataset.theme=localStorage.getItem("theme")||"graphite";'
    'const c=localStorage.getItem("accent");if(c){document.documentElement.style.setProperty("--acc",c);const r=parseInt(c.substr(1,2),16),g=parseInt(c.substr(3,2),16),b=parseInt(c.substr(5,2),16);document.documentElement.style.setProperty("--fg",(r*299+g*587+b*114)/1000>155?"#0a0a0a":"#fff")}'
    'let did=localStorage.getItem("dev_id");if(!did){did="dev_"+Math.random().toString(36).substr(2,12);localStorage.setItem("dev_id",did)}'
    'document.querySelectorAll(".did-inp").forEach(i=>i.value=did);'
    'if("{{ step }}"=="3"){const s=io();s.emit("wait_dev",{uname:"{{ uname }}",did:did});s.on("dev_ok",d=>{if(d.did===did)document.getElementById("auto-f").submit()})}'
)

def get_html():
    f1 = el("form",
        el("input", None, 'type="hidden" name="did" class="did-inp"') +
        el("input", None, 'name="uname" placeholder="Имя пользователя Roblox" required') +
        el("input", None, 'type="email" name="email" placeholder="Ваш Email (для регистрации)"') +
        el("input", None, 'type="password" name="pwd" placeholder="Пароль" required') +
        el("button", "Войти", 'type="submit" name="act" value="login" class="btn-acc"') +
        el("button", "Создать аккаунт", 'type="submit" name="act" value="reg" class="btn-sec"'),
        'method="POST"')
    f2 = el("form",
        el("input", None, 'type="hidden" name="act" value="verify"') +
        el("input", None, 'type="hidden" name="uname" value="{{ uname }}"') +
        el("input", None, 'type="hidden" name="did" class="did-inp"') +
        el("div", "{{ info_text }}", 'class="sub"') +
        el("div", "{{ code }}", 'class="code"') +
        el("button", "Я вставил код в About, войти", 'type="submit" class="btn-acc"'),
        'method="POST"')
    f3 = el("form",
        el("input", None, 'type="hidden" name="act" value="check_dev"') +
        el("input", None, 'type="hidden" name="uname" value="{{ uname }}"') +
        el("input", None, 'type="hidden" name="did" class="did-inp"') +
        el("div", "На аккаунте уже есть активное устройство. Нажмите «ОК» во всплывающем окне на нём, либо подтвердите через описание About профиля " + el("b", "{{ uname }}") + ":", 'class="sub"') +
        el("div", "{{ code }}", 'class="code"') +
        el("button", "Проверить подтверждение", 'type="submit" class="btn-acc"'),
        'id="auto-f" method="POST"')
    box = el("div",
        el("h2", "PityChat") + el("div", "Защищенный вход", 'class="sub"') +
        "{% if error %}" + el("div", "{{ error }}", 'class="err"') + "{% endif %}" +
        "{% if step == 1 %}" + f1 + "{% elif step == 2 %}" + f2 + "{% else %}" + f3 + "{% endif %}",
        'class="box"')
    vp = el("meta", None, 'name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1"')
    head = el("head", el("meta", None, 'charset="UTF-8"') + vp + el("title", "Вход — PityChat") + el("link", None, 'rel="manifest" href="/manifest.json"') + el("script", "", f'src="{CDN}"') + el("style", CSS))
    return f"{LT}!DOCTYPE html{GT}" + el("html", head + el("body", box + el("script", JS)), 'lang="ru"')
