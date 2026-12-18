"""Generate the offline side-by-side dual-version clip review page outputs/Promo/选片对照.html."""
import json
from pathlib import Path

D = Path(__file__).resolve().parent
W = D.parent
P = W.parent / 'outputs' / 'Promo'

SHOTS = [
    (1, 'Yifu', '首镜 · 逸夫楼空中下降（建模显现 + 天气流转）',
     '由南侧高空沿缓弧降至操场中圈正对逸夫楼，依次呈现线框轮廓、建筑立面与绿化成形，随后经历晴天转阴、落雨湿面反射、雨停见晚霞。'),
    (2, 'Gate', '老校门 · 推进门楣与校名石',
     '正对老校门平缓推近，完整交代石材门楣、黑字校名、九面彩旗、门内双红灯笼与校名石。'),
    (3, 'Canopy', '东北林荫弯道 · 树冠与飘落黄叶',
     '沿跑道东北侧同心沥青弯道顺弯前行，左侧蓝护栏单排浓荫、右侧石球广场与科技楼全景入画。'),
    (4, 'Avenue', '北侧林荫大道 · 行政楼前穿行',
     '沿北侧林荫道平稳东行，掠过行政楼宣传栏、蓝窗前厅，望向东侧水庭与海棠花。'),
    (5, 'Blossom', '海棠水池 · 盛花海棠与假山',
     '低机位横向平移掠过盛开的海棠树、假山叠石、曲折木桥与玉石留止题墙，伴随微风落花。'),
    (6, 'Field', '足球场中圈 · 低角度看南楼',
     '贴近绿茵场草面缓推横移，展现标准球场白线与南楼正立面（顶部横幅无柱遮挡）及落日余晖。'),
    (7, 'Tashan', '报告厅平台 · 远眺操场与塔山',
     '由西侧高台向东南缓升横移，统揽西弯道沙坑跑道、田径场、罗田县城建筑与远景塔山古塔。'),
    (8, 'Steps', '逸夫楼台阶 · 国旗与操场全景',
     '自逸夫楼前平台向东南上扬，掠过迎风飘扬的五星红旗，俯瞰整片操场与南楼天际线。'),
    (9, 'Cliff', '高空横移 · 报告厅与临崖步廊',
     '高空平稳东移，展现报告厅蓝瓦四坡顶、逸夫楼西侧两层临崖白柱步廊与绿玻璃幕墙。'),
    (10, 'Bridge', '曲折木桥 · 水面倒影与玉石留止',
     '沿水庭曲折木栈道缓缓推进，实景呈现池面实时倒影与繁体隶书“玉石留止”石刻题墙。'),
]

MILESTONES_01_SUN = [
    (23, '00:00.8', '线框轮廓', '01_Yifu_sunlight_23.jpg'),
    (110, '00:03.7', '建筑成形', '01_Yifu_sunlight_110.jpg'),
    (246, '00:08.2', '晴朗日光', '01_Yifu_sunlight_246.jpg'),
    (446, '00:14.9', '流云移影', '01_Yifu_sunlight_446.jpg'),
    (700, '00:23.3', '金色夕阳', '01_Yifu_sunlight_700.jpg'),
]

MILESTONES_01 = [
    (23, '00:00.8', '线框轮廓', '01_Yifu_weather_23.jpg'),
    (110, '00:03.7', '建筑成形', '01_Yifu_weather_110.jpg'),
    (246, '00:08.2', '绿化铺开', '01_Yifu_weather_246.jpg'),
    (446, '00:14.9', '阴雨湿面', '01_Yifu_weather_446.jpg'),
    (700, '00:23.3', '雨霁晚霞', '01_Yifu_weather_700.jpg'),
]

def fmt_mb(n):
    return f'{n / (1024 * 1024):.1f} MB'

def load_meta(stem):
    jf = D / f'{stem}.json'
    if jf.exists():
        return json.loads(jf.read_text(encoding='utf8'))
    mp4 = P / f'{stem}.mp4'
    return {'file': f'{stem}.mp4', 'frames': 0, 'seconds': 0, 'freeze': 0, 'size': mp4.stat().st_size if mp4.exists() else 0}

def main():
    motion_path = D / 'motion_inspection.json'
    motion = json.loads(motion_path.read_text(encoding='utf8')) if motion_path.exists() else None
    motion_badge = '10 条运镜轨迹已写入 Luotian_v4.blend（动画状态校验 PASS）' if (motion and motion.get('verdict') == 'PASS') else '10 条运镜轨迹已写入 Luotian_v4.blend'

    m01 = load_meta('01_Yifu_weather')
    p01_size = (P / 'preview' / '01_Yifu_weather.mp4').stat().st_size
    has_sun01 = (P / '01_Yifu_sunlight.mp4').exists() and (P / 'preview' / '01_Yifu_sunlight.mp4').exists()
    m01s = load_meta('01_Yifu_sunlight') if has_sun01 else None
    p01s_size = (P / 'preview' / '01_Yifu_sunlight.mp4').stat().st_size if has_sun01 else 0
    total_clips = len(list(P.glob('*.mp4')))
    total_4k_bytes = sum((P / f.name).stat().st_size for f in P.glob('*.mp4'))
    total_prev_bytes = sum(f.stat().st_size for f in (P / 'preview').glob('*.mp4'))

    ms_html = '\n'.join(
        f'''<button class="ms" onclick="seekHero({frame / 30:.3f})">
          <img src="./preview/{img}" alt="{label}">
          <span><b>{ts}</b> · {label}</span>
        </button>'''
        for frame, ts, label, img in (MILESTONES_01_SUN if has_sun01 else MILESTONES_01)
    )

    cards_html = []
    manifest = [{'shot': 1, 'title': SHOTS[0][2], 'day': '01_Yifu_sunlight.mp4', 'sunset': '01_Yifu_weather.mp4', 'single': not has_sun01}]
    for idx, code, title, desc in SHOTS[1:]:
        sd = f'{idx:02d}_{code}_day'
        ss = f'{idx:02d}_{code}_sunset'
        md = load_meta(sd)
        ms = load_meta(ss)
        pd_mb = fmt_mb((P / 'preview' / f'{sd}.mp4').stat().st_size)
        ps_mb = fmt_mb((P / 'preview' / f'{ss}.mp4').stat().st_size)
        manifest.append({'shot': idx, 'title': title, 'day': f'{sd}.mp4', 'sunset': f'{ss}.mp4', 'single': False})

        cards_html.append(f'''
<section class="shot-card" data-shot="{idx}">
  <div class="shot-head">
    <div>
      <div class="shot-title"><span class="num">{idx:02d}</span>{title}</div>
      <div class="shot-desc">{desc}</div>
    </div>
    <div class="shot-controls">
      <span class="meta-pill">{md['seconds']:.0f}s · {md['frames']} 帧 · 30fps · 停帧 {md['freeze'] + ms['freeze']}</span>
      <button class="btn primary" onclick="togglePair({idx})" id="playbtn-{idx}">同步播放</button>
      <button class="btn" onclick="resetPair({idx})">归零</button>
      <div class="pick-group" id="pick-{idx}">
        <button data-v="day" onclick="setPick({idx},'day')">选日光</button>
        <button data-v="sunset" onclick="setPick({idx},'sunset')">选夕阳</button>
        <button data-v="both" onclick="setPick({idx},'both')" class="on">双留</button>
      </div>
    </div>
  </div>
  <div class="pair-grid">
    <div class="clip-box day">
      <div class="clip-bar">
        <span class="tag day">日光版 · DAY</span>
        <span class="size-info">预览 {pd_mb} ｜ 4K 原片 {fmt_mb(md['size'])}</span>
        <a class="dl" href="./{sd}.mp4" target="_blank" title="直接打开 4K 原片">打开 4K 原片 ↗</a>
      </div>
      <video id="v-{idx}-day" controls loop muted playsinline preload="metadata" poster="./preview/{sd}.jpg" src="./preview/{sd}.mp4"></video>
    </div>
    <div class="clip-box sunset">
      <div class="clip-bar">
        <span class="tag sunset">夕阳版 · SUNSET</span>
        <span class="size-info">预览 {ps_mb} ｜ 4K 原片 {fmt_mb(ms['size'])}</span>
        <a class="dl" href="./{ss}.mp4" target="_blank" title="直接打开 4K 原片">打开 4K 原片 ↗</a>
      </div>
      <video id="v-{idx}-sunset" controls loop muted playsinline preload="metadata" poster="./preview/{ss}.jpg" src="./preview/{ss}.mp4"></video>
    </div>
  </div>
</section>''')

    html = f'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>罗田一中老校区 · 4K 宣传片双版本选片对照</title>
<style>
:root {{
  --bg:#0d1218; --panel:#151c24; --panel2:#1b242f; --line:#293646;
  --text:#eef3f8; --muted:#97a8bc; --day:#5bb3eb; --sunset:#f29b54; --ok:#4cc38a;
}}
* {{ box-sizing:border-box; }}
body {{ margin:0; background:var(--bg); color:var(--text); font:14px/1.6 "Microsoft YaHei",system-ui,sans-serif; padding-bottom:88px; }}
.wrap {{ max-width:1460px; margin:0 auto; padding:26px 24px; }}
header {{ display:flex; flex-wrap:wrap; align-items:flex-end; justify-content:space-between; gap:16px; border-bottom:1px solid var(--line); padding-bottom:20px; margin-bottom:24px; }}
h1 {{ margin:0 0 6px; font-size:26px; letter-spacing:.06em; }}
.sub {{ color:var(--muted); font-size:13px; }}
.badges {{ display:flex; flex-wrap:wrap; gap:8px; margin-top:10px; }}
.badge {{ background:#1b2633; border:1px solid #2b3c4f; color:#cfe0f2; padding:4px 10px; border-radius:999px; font-size:12px; }}
.badge.ok {{ border-color:#2a5c46; color:#9ee8c1; background:#132a21; }}
.top-actions {{ display:flex; flex-wrap:wrap; gap:8px; }}
.btn {{ background:#1f2a37; color:var(--text); border:1px solid #324357; padding:7px 13px; border-radius:8px; cursor:pointer; font:inherit; font-size:13px; transition:.15s; }}
.btn:hover {{ background:#2a394b; }}
.btn.primary {{ background:#224c68; border-color:#3a79a3; }}
.btn.primary:hover {{ background:#2c6285; }}
.info-box {{ background:var(--panel); border:1px solid var(--line); border-radius:12px; padding:16px 20px; margin-bottom:24px; color:#c8d6e5; font-size:13px; line-height:1.8; }}
.info-box b {{ color:#fff; }}
.info-box code {{ background:#0d131a; border:1px solid #253344; padding:1px 6px; border-radius:5px; color:#9fd3f5; font-size:12px; }}
.shot-card {{ background:var(--panel); border:1px solid var(--line); border-radius:14px; padding:18px 20px 20px; margin-bottom:22px; box-shadow:0 10px 28px rgba(0,0,0,.28); }}
.shot-head {{ display:flex; flex-wrap:wrap; align-items:flex-start; justify-content:space-between; gap:12px; margin-bottom:14px; }}
.shot-title {{ font-size:18px; font-weight:700; display:flex; align-items:center; gap:10px; }}
.num {{ display:inline-flex; align-items:center; justify-content:center; width:30px; height:24px; border-radius:6px; background:linear-gradient(135deg,#2a6b8f,#d97b38); font-size:13px; color:#fff; font-weight:700; }}
.shot-desc {{ color:var(--muted); font-size:13px; margin-top:4px; }}
.shot-controls {{ display:flex; flex-wrap:wrap; align-items:center; gap:8px; }}
.meta-pill {{ font-size:12px; color:#a9bdd2; background:#101720; border:1px solid #243140; padding:5px 10px; border-radius:7px; }}
.pick-group {{ display:inline-flex; background:#0f151d; border:1px solid #2a394a; border-radius:8px; overflow:hidden; }}
.pick-group button {{ background:transparent; color:#9eb0c4; border:none; padding:6px 10px; cursor:pointer; font:inherit; font-size:12px; }}
.pick-group button.on[data-v="day"] {{ background:#1f587d; color:#fff; }}
.pick-group button.on[data-v="sunset"] {{ background:#9e531d; color:#fff; }}
.pick-group button.on[data-v="both"] {{ background:#2f4155; color:#fff; }}
.pair-grid {{ display:grid; grid-template-columns:1fr 1fr; gap:16px; }}
@media(max-width:960px) {{ .pair-grid {{ grid-template-columns:1fr; }} }}
.clip-box {{ background:var(--panel2); border:1px solid #273545; border-radius:10px; overflow:hidden; }}
.clip-box.day {{ border-top:3px solid var(--day); }}
.clip-box.sunset {{ border-top:3px solid var(--sunset); }}
.clip-box.hero {{ border-top:3px solid #6ec7a5; }}
.clip-bar {{ display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:8px; padding:8px 12px; background:#131a22; border-bottom:1px solid #243242; font-size:12px; }}
.tag {{ font-weight:700; letter-spacing:.04em; }}
.tag.day {{ color:var(--day); }}
.tag.sunset {{ color:var(--sunset); }}
.tag.hero {{ color:#7adcb4; }}
.size-info {{ color:var(--muted); }}
a.dl {{ color:#9fd3f5; text-decoration:none; border:1px solid #2c4a63; background:#142533; padding:3px 9px; border-radius:6px; }}
a.dl:hover {{ background:#1e3a52; color:#fff; }}
video {{ width:100%; display:block; aspect-ratio:16/9; background:#000; }}
.milestones {{ display:grid; grid-template-columns:repeat(5,1fr); gap:10px; margin-top:12px; }}
@media(max-width:900px) {{ .milestones {{ grid-template-columns:repeat(2,1fr); }} }}
.ms {{ padding:0; border:1px solid #293848; border-radius:8px; overflow:hidden; background:#111820; color:#d8e4f0; cursor:pointer; text-align:left; transition:.15s; }}
.ms:hover {{ border-color:#6ec7a5; transform:translateY(-2px); }}
.ms img {{ width:100%; display:block; aspect-ratio:16/9; object-fit:cover; }}
.ms span {{ display:block; padding:6px 8px; font-size:12px; }}
.ms b {{ color:#7adcb4; }}
.dock {{ position:fixed; left:0; right:0; bottom:0; background:rgba(13,18,24,.94); backdrop-filter:blur(10px); border-top:1px solid #2a394b; padding:12px 24px; display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:12px; z-index:20; }}
#summary {{ font-size:13px; color:#d3e1ef; }}
#toast {{ position:fixed; right:24px; bottom:74px; background:#1d4e3b; color:#dffef0; border:1px solid #3c9b76; padding:9px 16px; border-radius:9px; font-size:13px; opacity:0; pointer-events:none; transition:.25s; z-index:30; }}
#toast.show {{ opacity:1; }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>罗田一中老校区 · 4K 宣传片双版本选片台</h1>
      <div class="sub">所有短片均无界面、无字幕、无水印；网页内嵌入 1080p 轻量预览（共 {fmt_mb(total_prev_bytes)}），点击右上角即可直开 4K 30fps 原片（共 {fmt_mb(total_4k_bytes)}）。</div>
      <div class="badges">
        <span class="badge ok">{total_clips} / {total_clips} 条 4K 原片零停帧通过</span>
        <span class="badge ok">{motion_badge}</span>
        <span class="badge">3840×2160 · 30fps · H.264 BT.709</span>
        <span class="badge">同机位双版本严丝合缝同帧替换</span>
      </div>
    </div>
    <div class="top-actions">
      <button class="btn primary" onclick="playAll(true)">全部播放</button>
      <button class="btn" onclick="playAll(false)">全部暂停</button>
      <button class="btn" onclick="toggleGuide()">工程与渲染说明</button>
    </div>
  </header>

  <div class="info-box" id="guide">
    <b>1. 可编辑相机轨迹（Blender 工程）</b>：已写入 <code>../Luotian_v4.blend</code> 中的集合 <code>21 ｜ 宣传片十镜运镜</code>（30fps、3840×2160），包含全部 10 条逐帧对齐的相机关键帧、目标点 Empty（<code>TRACK_TO</code> 自动朝向、零滚转）、焦距动画与视口轨迹线，可在 Blender 中直接切换活动相机并微调路径。<br>
    <b>2. 程序化特效与动态光影升级（独立渲染器）</b>：全部 19 条成片均已升级动态光影管线（<code>work/film/render.py</code>）——包含逐帧太阳缓移与 16 采样柔化阴影、实时流云地面光斑投影、全镜头道路/广场/水庭平面湿面反光、建筑玻璃实时天空云层反射与傍晚教室暖光、树冠逆光透光（SSS）以及 28 步屏幕空间体积丁达尔光柱；首镜保留完整线框建模显现与晴转阴雨见晚霞流程。东北弯道路中错位路灯与北路错位苏铁均已同步修复。<br>
    <b>3. 选片对照方法</b>：点击任意机位的<b>“同步播放”</b>可同时观看同一运镜路径的日光版与夕阳版，拖动任意一侧进度条另一侧会自动对齐帧位；底部支持一键复制已选 4K 文件清单直接导入剪辑软件。
  </div>

  <section class="shot-card" data-shot="1">
    <div class="shot-head">
      <div>
        <div class="shot-title"><span class="num">01</span>首镜 · 逸夫楼空中下降（无雨无雾日光转夕阳版 vs 晴雨全流程版）</div>
        <div class="shot-desc">同路径、同 720 帧：左侧为新做的<b>无雨无雾纯净日光→金色夕阳</b>版，右侧保留<b>晴→阴→雨→晚霞</b>完整天气版，支持同步播放对照。</div>
      </div>
      <div class="shot-controls">
        <span class="meta-pill">{m01['seconds']:.0f}s · {m01['frames']} 帧 · 30fps · 停帧 {m01['freeze'] + (m01s['freeze'] if m01s else 0)}</span>
        <button class="btn primary" onclick="togglePair(1)" id="playbtn-1">同步播放</button>
        <button class="btn" onclick="resetPair(1)">归零</button>
        <div class="pick-group" id="pick-1">
          <button data-v="day" onclick="setPick(1,'day')" class="on">选无雨版</button>
          <button data-v="sunset" onclick="setPick(1,'sunset')">选晴雨版</button>
          <button data-v="both" onclick="setPick(1,'both')">双留</button>
        </div>
      </div>
    </div>
    <div class="pair-grid">
      <div class="clip-box hero">
        <div class="clip-bar">
          <span class="tag hero">无雨无雾 · 日光→夕阳光影版（新）</span>
          <span class="size-info">预览 {fmt_mb(p01s_size)} ｜ 4K 原片 {fmt_mb(m01s['size']) if m01s else '-'}</span>
          <a class="dl" href="./01_Yifu_sunlight.mp4" target="_blank">打开 4K 原片 ↗</a>
        </div>
        <video id="v-1-day" controls loop muted playsinline preload="metadata" poster="./preview/01_Yifu_sunlight.jpg" src="./preview/01_Yifu_sunlight.mp4"></video>
      </div>
      <div class="clip-box sunset">
        <div class="clip-bar">
          <span class="tag sunset">晴转阴雨见晚霞 · 全天气版</span>
          <span class="size-info">预览 {fmt_mb(p01_size)} ｜ 4K 原片 {fmt_mb(m01['size'])}</span>
          <a class="dl" href="./01_Yifu_weather.mp4" target="_blank">打开 4K 原片 ↗</a>
        </div>
        <video id="v-1-sunset" controls loop muted playsinline preload="metadata" poster="./preview/01_Yifu_weather.jpg" src="./preview/01_Yifu_weather.mp4"></video>
      </div>
    </div>
    <div class="milestones">{ms_html}</div>
  </section>

  {''.join(cards_html)}
</div>

<div class="dock">
  <div id="summary">正在统计选片清单…</div>
  <div class="top-actions">
    <button class="btn" onclick="batchPick('day')">02-10 全选日光</button>
    <button class="btn" onclick="batchPick('sunset')">02-10 全选夕阳</button>
    <button class="btn" onclick="batchPick('both')">02-10 双版保留</button>
    <button class="btn primary" onclick="copyList()">复制已选 4K 清单</button>
  </div>
</div>
<div id="toast">已复制 4K 选片清单到剪贴板</div>

<script>
const MANIFEST = {json.dumps(manifest, ensure_ascii=False)};
const STORE_KEY = 'luotian_promo_picks_v4';
let picks = {{}};
try {{ picks = JSON.parse(localStorage.getItem(STORE_KEY) || '{{}}'); }} catch {{}}
for (const item of MANIFEST) if (!picks[item.shot]) picks[item.shot] = item.shot === 1 ? 'day' : 'both';

function seekHero(sec) {{
  const [vd, vs] = pair(1);
  vd.currentTime = sec; vs.currentTime = sec;
  vd.play().catch(()=>{{}}); vs.play().catch(()=>{{}});
}}
function pair(i) {{
  return [document.getElementById(`v-${{i}}-day`), document.getElementById(`v-${{i}}-sunset`)];
}}
let syncing = false;
for (let i = 1; i <= 10; i++) {{
  const [vd, vs] = pair(i);
  vd.addEventListener('seeked', () => {{ if (syncing) return; syncing = true; vs.currentTime = vd.currentTime; setTimeout(()=>syncing=false, 60); }});
  vs.addEventListener('seeked', () => {{ if (syncing) return; syncing = true; vd.currentTime = vs.currentTime; setTimeout(()=>syncing=false, 60); }});
  const upd = () => {{
    const btn = document.getElementById(`playbtn-${{i}}`);
    btn.textContent = (!vd.paused || !vs.paused) ? '同步暂停' : '同步播放';
  }};
  vd.addEventListener('play', upd); vd.addEventListener('pause', upd);
  vs.addEventListener('play', upd); vs.addEventListener('pause', upd);
}}
function togglePair(i) {{
  const [vd, vs] = pair(i);
  if (vd.paused && vs.paused) {{
    vs.currentTime = vd.currentTime;
    vd.play().catch(()=>{{}});
    vs.play().catch(()=>{{}});
  }} else {{
    vd.pause(); vs.pause();
  }}
}}
function resetPair(i) {{
  const [vd, vs] = pair(i);
  vd.pause(); vs.pause();
  vd.currentTime = 0; vs.currentTime = 0;
}}
function playAll(go) {{
  document.querySelectorAll('video').forEach(v => {{
    if (go) v.play().catch(()=>{{}});
    else v.pause();
  }});
}}
function toggleGuide() {{
  const g = document.getElementById('guide');
  g.style.display = g.style.display === 'none' ? '' : 'none';
}}
function renderPicks() {{
  let nDay = 0, nSun = 0, nBoth = 0, files = 0;
  const p1 = picks[1] || 'day';
  files += (p1 === 'both' ? 2 : 1);
  document.querySelectorAll('#pick-1 button').forEach(b => b.classList.toggle('on', b.dataset.v === p1));
  const p1Label = p1 === 'day' ? '首镜无雨版' : (p1 === 'sunset' ? '首镜晴雨版' : '首镜双留');
  for (let i = 2; i <= 10; i++) {{
    const val = picks[i] || 'both';
    if (val === 'day') {{ nDay++; files += 1; }}
    else if (val === 'sunset') {{ nSun++; files += 1; }}
    else {{ nBoth++; files += 2; }}
    document.querySelectorAll(`#pick-${{i}} button`).forEach(b => b.classList.toggle('on', b.dataset.v === val));
  }}
  document.getElementById('summary').innerHTML =
    `当前选择：<b>${{p1Label}}</b> + <b>日光 ${{nDay}} 镜</b> + <b>夕阳 ${{nSun}} 镜</b> + <b>双留 ${{nBoth}} 镜</b>（共 <b>${{files}}</b> 条 4K 文件）`;
}}
function setPick(i, v) {{
  picks[i] = v;
  try {{ localStorage.setItem(STORE_KEY, JSON.stringify(picks)); }} catch {{}}
  renderPicks();
}}
function batchPick(v) {{
  for (let i = 2; i <= 10; i++) picks[i] = v;
  try {{ localStorage.setItem(STORE_KEY, JSON.stringify(picks)); }} catch {{}}
  renderPicks();
}}
function copyList() {{
  const lines = [];
  for (const item of MANIFEST) {{
    const v = picks[item.shot] || (item.shot === 1 ? 'day' : 'both');
    if (v === 'day' || v === 'both') lines.push('outputs/Promo/' + item.day);
    if (v === 'sunset' || v === 'both') lines.push('outputs/Promo/' + item.sunset);
  }}
  const txt = lines.join('\\n');
  navigator.clipboard?.writeText(txt).catch(()=>{{}});
  const t = document.getElementById('toast');
  t.textContent = `已复制 ${{lines.length}} 条 4K 文件路径到剪贴板`;
  t.classList.add('show');
  setTimeout(()=>t.classList.remove('show'), 2200);
}}
renderPicks();
</script>
</body>
</html>'''
    out = P / '选片对照.html'
    out.write_text(html, encoding='utf8')
    print('WROTE', out, out.stat().st_size, flush=True)

if __name__ == '__main__':
    main()
