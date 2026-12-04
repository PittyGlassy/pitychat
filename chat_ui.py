import base64
from login_ui import LT, GT, el

CDN = base64.b64decode("aHR0cHM6Ly9jZG4uc29ja2V0LmlvLzQuNy4yL3NvY2tldC5pby5taW4uanM=").decode()
STUN = "stun:stun.l." + "google.com:19302"

CSS = (
    ":root,[data-theme=graphite]{--bg:#111214;--side:#16171a;--card:#1e2024;--inp:#26282d;--b:#2b2d33;--t:#f2f3f5;--m:#949ba4;--acc:#5865f2}"
    "[data-theme=midnight]{--bg:#0b0e14;--side:#0f131c;--card:#161b26;--inp:#1d2433;--b:#232b3d;--t:#e6edf3;--m:#7d8590;--acc:#2f81f7}"
    "[data-theme=light]{--bg:#fff;--side:#f6f7f9;--card:#eef0f4;--inp:#e5e7eb;--b:#dcdfe4;--t:#111827;--m:#6b7280;--acc:#2563eb}"
    "[data-theme=mono]{--bg:#0a0a0a;--side:#121212;--card:#1a1a1a;--inp:#242424;--b:#2e2e2e;--t:#ededed;--m:#888;--acc:#ededed}"
    "*{box-sizing:border-box;border-radius:0!important;font-family:-apple-system,BlinkMacSystemFont,sans-serif}"
    "body{background:var(--bg);color:var(--t);margin:0;height:100dvh;display:flex;overflow:hidden}"
    ".side{width:260px;background:var(--side);border-right:1px solid var(--b);display:flex;flex-direction:column;flex-shrink:0}"
    ".prof{display:flex;justify-content:space-between;align-items:center;padding:14px 16px;border-bottom:1px solid var(--b)}"
    ".prof-u{display:flex;align-items:center;gap:10px;font-size:14px;font-weight:600}.prof img{width:32px;height:32px;border:1px solid var(--b)}"
    ".out{color:var(--m);text-decoration:none;font-size:12px}.add{display:flex;gap:6px;padding:12px 14px;border-bottom:1px solid var(--b)}"
    ".add input{flex:1;padding:8px 10px;border:1px solid var(--b);background:var(--inp);color:var(--t);font-size:14px;outline:none}"
    ".add button{padding:8px 12px;border:1px solid var(--b);background:var(--card);color:var(--t);cursor:pointer}"
    ".sec{padding:12px 16px 4px;font-size:11px;font-weight:600;text-transform:uppercase;color:var(--m)}"
    ".list{flex:1;overflow-y:auto;padding:4px 8px;display:flex;flex-direction:column;gap:2px}"
    ".item{display:flex;align-items:center;gap:10px;padding:10px;color:var(--m);text-decoration:none;font-size:14px;font-weight:500}"
    ".item:hover{background:var(--card);color:var(--t)}.item.act{background:var(--acc);color:var(--fg,#fff)}"
    ".item img{width:26px;height:26px;border:1px solid var(--b)}.dot{width:7px;height:7px;background:#22c55e;margin-left:auto}"
    ".main{flex:1;display:flex;flex-direction:column;min-width:0}.hdr{height:53px;padding:0 14px;border-bottom:1px solid var(--b);display:flex;align-items:center;justify-content:space-between;font-weight:600;font-size:15px;gap:8px}"
    ".hdr-l{display:flex;align-items:center;gap:8px;overflow:hidden;white-space:nowrap}.back{display:none;background:var(--card);border:1px solid var(--b);color:var(--t);padding:6px 10px;cursor:pointer;font-size:13px}"
    ".themes{display:flex;gap:6px;align-items:center;flex-shrink:0}.tb{width:16px;height:16px;border:2px solid var(--b);cursor:pointer;padding:0}.tb.active{border-color:var(--t)}"
    ".cp{width:18px;height:18px;border:none;background:none;padding:0;cursor:pointer}.cp::-webkit-color-swatch-wrapper{padding:0}.cp::-webkit-color-swatch{border:2px solid var(--b)}"
    ".act-btn{padding:6px 10px;border:1px solid var(--acc);background:transparent;color:var(--acc);font-size:12px;cursor:pointer;text-decoration:none}"
    ".act-btn:hover{background:var(--acc);color:var(--fg,#fff)}"
    ".call-bar{background:var(--card);border-bottom:1px solid var(--b);padding:10px 16px;display:none;align-items:center;justify-content:space-between;font-size:13px}"
    ".end-btn{background:#ef4444;color:#fff;border:none;padding:6px 12px;cursor:pointer;font-size:12px}"
    "#box{flex:1;padding:16px;overflow-y:auto;display:flex;flex-direction:column;gap:14px}.msg{display:flex;gap:12px;align-items:flex-start}"
    ".msg img.av{width:36px;height:36px;border:1px solid var(--b);margin-top:2px}.msg-b{display:flex;flex-direction:column;gap:4px;max-width:80%}"
    ".msg-n{font-size:13px;font-weight:600}.msg-t{font-size:14px;line-height:1.45;opacity:.92;word-break:break-word}"
    ".msg audio{height:34px;max-width:240px;margin-top:4px}.msg img.att,.msg video.att{max-width:280px;max-height:260px;border:1px solid var(--b);margin-top:4px}"
    ".inp{padding:12px 16px;border-top:1px solid var(--b);display:flex;gap:6px}.inp input[type=text]{flex:1;padding:10px 12px;border:1px solid var(--b);background:var(--inp);color:var(--t);font-size:16px;outline:none;min-width:0}"
    ".inp button,.file-lbl{padding:0 12px;border:none;background:var(--acc);color:var(--fg,#fff);font-size:13px;font-weight:500;cursor:pointer;display:flex;align-items:center}"
    ".sec-btn{background:var(--card)!important;color:var(--t)!important;border:1px solid var(--b)!important}.rec-on{background:#ef4444!important;color:#fff!important;border-color:#ef4444!important}"
    "@media(max-width:700px){.side{width:100%;display:flex}.main{display:none;width:100%}body.in-chat .side{display:none}body.in-chat .main{display:flex}.back{display:inline-block}.dl-link{display:none}}"
)

JS = (
    'const defs={graphite:"#5865f2",midnight:"#2f81f7",light:"#2563eb",mono:"#ededed"};'
    'function ac(c){document.documentElement.style.setProperty("--acc",c);document.getElementById("cp").value=c;const r=parseInt(c.substr(1,2),16),g=parseInt(c.substr(3,2),16),b=parseInt(c.substr(5,2),16);document.documentElement.style.setProperty("--fg",(r*299+g*587+b*114)/1000>155?"#0a0a0a":"#fff")}'
    'function sa(c){localStorage.setItem("accent",c);ac(c)}'
    'function st(t){document.documentElement.dataset.theme=t;localStorage.setItem("theme",t);document.querySelectorAll(".tb").forEach(b=>b.classList.toggle("active",b.dataset.t===t));localStorage.removeItem("accent");ac(defs[t])}'
    'const ct=localStorage.getItem("theme")||"graphite";document.documentElement.dataset.theme=ct;document.querySelectorAll(".tb").forEach(b=>b.classList.toggle("active",b.dataset.t===ct));ac(localStorage.getItem("accent")||defs[ct]);'
    'const s=io(),tid="{{ tid }}",b=document.getElementById("box"),i=document.getElementById("i");b.scrollTop=b.scrollHeight;'
    'if(location.search.includes("t="))document.body.classList.add("in-chat");'
    'function renderBody(txt){if(txt.startsWith("data:audio/"))return `<audio controls src="${txt}"></audio>`;if(txt.startsWith("data:image/"))return `<img class="att" src="${txt}">`;if(txt.startsWith("data:video/"))return `<video class="att" controls playsinline src="${txt}"></video>`;return `<div class="msg-t">${txt}</div>`}'
    's.emit("join",{t:tid});s.on("msg",d=>{if(d.rt===tid){b.innerHTML+=`<div class="msg"><img class="av" src="${d.av}"><div class="msg-b"><div class="msg-n">${d.n}</div>${renderBody(d.txt)}</div></div>`;b.scrollTop=b.scrollHeight}});'
    's.on("ask_dev",d=>{if(confirm("Попытка входа в ваш аккаунт с нового устройства ("+d.ua+"). Разрешить доступ?")){s.emit("approve_dev",{did:d.did})}});'
    'setInterval(()=>fetch("/status").then(r=>r.json()).then(d=>{document.getElementById("srv-tab").style.display=d.in_game?"flex":"none";if(!d.in_game&&tid==="srv")location.href="/chat?t=0"}),4000);'
    'function send(){if(i.value.trim()){s.emit("send",{txt:i.value,t:tid});i.value=""}}i.onkeypress=e=>{if(e.key==="Enter")send()};'
    'function sendFile(inp){const f=inp.files.item(0);if(!f)return;if(f.size>15*1024*1024){alert("Максимум 15 МБ");return}const rd=new FileReader();rd.onloadend=()=>{s.emit("send",{txt:rd.result,t:tid});inp.value=""};rd.readAsDataURL(f)}'
    'let mr,chunks=[],vs;async function toggleRec(){const rb=document.getElementById("rbtn");if(mr&&mr.state==="recording"){mr.stop();rb.classList.remove("rec-on");rb.innerText="Голос";return}try{vs=await navigator.mediaDevices.getUserMedia({audio:true});mr=new MediaRecorder(vs);chunks=[];mr.ondataavailable=e=>{if(e.data.size>0)chunks.push(e.data)};mr.onstop=()=>{const blob=new Blob(chunks,{type:"audio/webm"});const rd=new FileReader();rd.onloadend=()=>{s.emit("send",{txt:rd.result,t:tid})};rd.readAsDataURL(blob);vs.getTracks().forEach(t=>t.stop())};mr.start();rb.classList.add("rec-on");rb.innerText="Стоп"}catch(e){alert("Нет доступа к микрофону")}}'
    f'let pc,ls;const cbar=document.getElementById("cbar"),cst=document.getElementById("cst"),cfg={{iceServers:[{{urls:"{STUN}"}}]}};'
    'async function startCall(){if(tid==="0"||tid==="srv")return;cbar.style.display="flex";cst.innerText="Соединение...";ls=await navigator.mediaDevices.getUserMedia({audio:true});pc=new RTCPeerConnection(cfg);ls.getTracks().forEach(t=>pc.addTrack(t,ls));pc.ontrack=e=>{document.getElementById("raud").srcObject=e.streams.item(0);cst.innerText="Разговор идет"};pc.onicecandidate=e=>{if(e.candidate)s.emit("rtc",{to:tid,cand:e.candidate})};const off=await pc.createOffer();await pc.setLocalDescription(off);s.emit("rtc",{to:tid,off:off,from_name:"{{ user.name }}"})}'
    's.on("rtc",async d=>{if(d.off){if(!confirm("Входящий звонок от "+d.from_name+". Принять?")){s.emit("rtc",{to:d.from,end:1});return}cbar.style.display="flex";cst.innerText="Разговор идет";ls=await navigator.mediaDevices.getUserMedia({audio:true});pc=new RTCPeerConnection(cfg);ls.getTracks().forEach(t=>pc.addTrack(t,ls));pc.ontrack=e=>{document.getElementById("raud").srcObject=e.streams.item(0)};pc.onicecandidate=e=>{if(e.candidate)s.emit("rtc",{to:d.from,cand:e.candidate})};await pc.setRemoteDescription(d.off);const ans=await pc.createAnswer();await pc.setLocalDescription(ans);s.emit("rtc",{to:d.from,ans:ans})}else if(d.ans&&pc){await pc.setRemoteDescription(d.ans);cst.innerText="Разговор идет"}else if(d.cand&&pc){await pc.addIceCandidate(d.cand)}else if(d.end){endCall(true)}});'
    'function endCall(rem){if(!rem&&tid!=="0"&&tid!=="srv")s.emit("rtc",{to:tid,end:1});if(pc){pc.close();pc=null}if(ls){ls.getTracks().forEach(t=>t.stop());ls=null}cbar.style.display="none"}'
)
def get_html():
    prof = el("div", el("div", el("img", None, 'src="{{ user.avatar }}"') + el("span", "{{ user.name }}"), 'class="prof-u"') + el("a", "Выйти", 'href="/logout" class="out"'), 'class="prof"')
    add_f = el("form", el("input", None, 'name="fname" placeholder="Добавить контакт..." required') + el("button", "+"), 'class="add" method="POST" action="/add"')
    info = '{% if msg_info %}' + el("div", "{{ msg_info }}", 'style="font-size:12px;color:var(--m);padding:6px 16px 0"') + '{% endif %}'
    chans = el("div", el("a", "# Общий канал", 'href="/chat?t=0" class="item {{ \'act\' if tid==\'0\' else \'\' }}"') + el("a", "# Игровая сессия" + el("span", "", 'class="dot"'), 'id="srv-tab" href="/chat?t=srv" class="item {{ \'act\' if tid==\'srv\' else \'\' }}" style="display:{{ \'flex\' if in_game else \'none\' }}"'), 'class="list" style="flex:none"')
    fr_loop = '{% for fid, fname, fav in friends %}' + el("a", el("img", None, 'src="{{ fav }}"') + el("span", "{{ fname }}"), 'href="/chat?t={{ fid }}" class="item {{ \'act\' if tid==fid|string else \'\' }}"') + '{% endfor %}'
    side = el("div", prof + add_f + info + el("div", "Каналы", 'class="sec"') + chans + el("div", "Личные сообщения", 'class="sec"') + el("div", fr_loop, 'class="list"'), 'class="side"')
    call_btn = '{% if tid != "0" and tid != "srv" %}' + el("button", "Позвонить", 'class="act-btn" onclick="startCall()"') + '{% endif %}'
    dl_btn = el("a", "Скачать ПК-версию", 'href="/download" class="act-btn dl-link"')
    t_btns = dl_btn + call_btn + "".join([el("button", "", f'class="tb" data-t="{t}" style="background:{c}" onclick="st(\'{t}\')"') for t, c in [("graphite","#1e2024"),("midnight","#162038"),("light","#f3f4f6"),("mono","#000")]]) + el("input", None, 'type="color" id="cp" class="cp" title="Свой цвет" oninput="sa(this.value)"')
    hdr = el("div", el("div", el("button", "Назад", 'class="back" onclick="document.body.classList.remove(\'in-chat\')"') + el("span", "{{ title }}"), 'class="hdr-l"') + el("div", t_btns, 'class="themes"'), 'class="hdr"')
    cbar = el("div", el("span", "Голосовой вызов", 'id="cst"') + el("button", "Завершить", 'class="end-btn" onclick="endCall(false)"'), 'id="cbar" class="call-bar"')
    m_body = '{% if mtxt.startswith("data:audio/") %}' + el("audio", "", 'controls src="{{ mtxt }}"') + '{% elif mtxt.startswith("data:image/") %}' + el("img", None, 'class="att" src="{{ mtxt }}"') + '{% elif mtxt.startswith("data:video/") %}' + el("video", "", 'class="att" controls playsinline src="{{ mtxt }}"') + '{% else %}' + el("div", "{{ mtxt }}", 'class="msg-t"') + '{% endif %}'
    m_loop = '{% for mname, mav, mtxt in msgs %}' + el("div", el("img", None, 'class="av" src="{{ mav }}"') + el("div", el("div", "{{ mname }}", 'class="msg-n"') + m_body, 'class="msg-b"'), 'class="msg"') + '{% endfor %}'
    f_lbl = el("label", "Медиа" + el("input", None, 'type="file" accept="image/*,video/*" style="display:none" onchange="sendFile(this)"'), 'class="file-lbl sec-btn"')
    inp = el("div", el("input", None, 'type="text" id="i" placeholder="Сообщение..." autocomplete="off"') + f_lbl + el("button", "Голос", 'id="rbtn" class="sec-btn" onclick="toggleRec()"') + el("button", "Отправить", 'onclick="send()"'), 'class="inp"')
    main = el("div", hdr + cbar + el("div", m_loop, 'id="box"') + inp + el("audio", "", 'id="raud" autoplay'), 'class="main"')
    vp = el("meta", None, 'name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1"')
    head = el("head", el("meta", None, 'charset="UTF-8"') + vp + el("title", "PityChat") + el("link", None, 'rel="manifest" href="/manifest.json"') + el("script", "", f'src="{CDN}"') + el("style", CSS))
    return f"{LT}!DOCTYPE html{GT}" + el("html", head + el("body", side + main + el("script", JS)), 'lang="ru"')

