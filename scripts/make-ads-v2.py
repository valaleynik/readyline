# Readyline ads v2: two "native" posts and two bold single-message ads, feed (1080x1350) and story (1080x1920).
import html
LOGO = "/_blob/630b9788ac72bf7098c687dd3cae87c7"; LOGO_DARK = "/_blob/1ede35959d0ba6d962096d3995b9b062"
INK="#12402C"; PAPER="#F5F8F3"; GREEN="#1E7A4C"; GRAPHITE="#262B28"
SYS = "Inter, -apple-system, 'Helvetica Neue', Arial, sans-serif"
AV = f'<div style="width: 96px; height: 96px; border-radius: 50%; background: {INK}; display: flex; align-items: center; justify-content: center; gap: 7px; flex: none"><i style="width: 11px; height: 36px; background: {PAPER}; display: block"></i><i style="width: 11px; height: 36px; background: {PAPER}; display: block"></i><i style="width: 11px; height: 36px; background: {PAPER}; display: block"></i></div>'

def circle(size, x, y, fill="none", ring=None):
    border = f"border: {ring};" if ring else ""
    return f'<div style="position: absolute; left: {x}px; top: {y}px; width: {size}px; height: {size}px; border-radius: 50%; background: {fill}; {border} box-sizing: border-box; z-index: -1"></div>'

def wrap(title, h, inner):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,800&amp;family=Atkinson+Hyperlegible:wght@400;700&amp;family=Inter:wght@400;600;700&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0}}
.ad > :not(.s){{position:relative}}
</style>
</helmet>
{inner}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1080,"height":{h}}}}}'>
class Component extends DCLogic {{
  renderVals() {{
    return {{}};
  }}
}}
</script>
</body>
</html>
'''

def native_post(h):
    pad_top = 72 if h == 1350 else 260
    pad_bot = 72 if h == 1350 else 360
    opts = ["The original policy provision", "Whichever favors the insurer", "The application", "The rider"]
    lines = "".join(f'<p style="margin: 0; font-size: 46px; line-height: 1.35">{"ABCD"[i]})  {html.escape(o)}</p>' for i, o in enumerate(opts))
    return f'''<div style="width: 1080px; height: {h}px; box-sizing: border-box; padding: {pad_top}px 72px {pad_bot}px; background: linear-gradient(165deg, #FFFFFF 35%, #E6F2E9 100%); color: #0F1419; font-family: {SYS}; display: flex; flex-direction: column; justify-content: center; gap: 44px; position: relative; overflow: hidden; isolation: isolate">
  {circle(620, 640, h - 380, "#D5EBDC")}{circle(300, 860, h - 640, "none", "6px solid #C4E0CC")}
  <div style="display: flex; align-items: center; gap: 24px">{AV}<div style="display: flex; flex-direction: column; gap: 2px"><span style="font-weight: 700; font-size: 40px">Readyline</span><span style="font-size: 34px; color: #536471">@readylineprep</span></div></div>
  <p style="margin: 0; font-size: 50px; line-height: 1.32">NJ Life exam question a lot of people get wrong:</p>
  <p style="margin: 0; font-size: 50px; line-height: 1.32; font-weight: 600">If a rider attached to a life policy conflicts with one of the policy's original provisions, which controls?</p>
  <div style="display: flex; flex-direction: column; gap: 10px">{lines}</div>
  <p style="margin: 0; font-size: 46px; line-height: 1.35; color: #536471">Answer and a free 10-question quiz at readylineprep.com</p>
</div>'''

def notes(h):
    pad_top = 80 if h == 1350 else 280
    items = ["83 scored questions, 3.5 hours", "You need 70% to pass", "Biggest section: NJ law, 25 questions", "Up to 19 extra questions don't count, and you won't know which ones", "Free 10-question practice quiz: readylineprep.com"]
    lis = "".join(f'<li style="margin: 0 0 22px; padding-left: 8px">{html.escape(t)}</li>' for t in items)
    return f'''<div style="width: 1080px; height: {h}px; box-sizing: border-box; padding: {pad_top}px 80px 80px; background: radial-gradient(circle at 92% 8%, #F6EDCB 0, #FFFDF5 42%); color: #1C1C1E; font-family: {SYS}; display: flex; flex-direction: column; position: relative; overflow: hidden; isolation: isolate">
  {circle(520, 700, h - 360, "#F3F0E2")}
  <p style="margin: 0 0 18px; font-size: 32px; color: #9A8F6A">Notes</p>
  <p style="margin: 0 0 44px; font-size: 64px; line-height: 1.15; font-weight: 700">NJ Life exam: the numbers to know</p>
  <ul style="margin: 0; padding-left: 52px; font-size: 50px; line-height: 1.32">{lis}</ul>
  <div style="margin-top: auto; display: flex; align-items: center; gap: 18px; {'padding-bottom: 300px' if h == 1920 else ''}"><img src="{LOGO}" alt="Readyline" style="width: 220px; height: auto; display: block"></div>
</div>'''

def bold70(h):
    top = 90 if h == 1350 else 300
    return f'''<div style="width: 1080px; height: {h}px; box-sizing: border-box; padding: {top}px 84px {90 if h == 1350 else 380}px; background: radial-gradient(circle at 18% 12%, #1F5A3E 0, {INK} 58%); color: {PAPER}; font-family: 'Atkinson Hyperlegible', sans-serif; display: flex; flex-direction: column; position: relative; overflow: hidden; isolation: isolate">
  {circle(900, 520, h - 620, "none", "90px solid rgba(255,255,255,0.05)")}
  <p style="margin: 0; font-family: Archivo, sans-serif; font-stretch: 62%; font-weight: 800; font-size: {560 if h == 1350 else 620}px; line-height: 0.8; letter-spacing: -0.02em">70%</p>
  <p style="margin: 40px 0 0; font-family: Archivo, sans-serif; font-stretch: 68%; font-weight: 800; font-size: 92px; line-height: 0.98">is what it takes to pass the NJ Life exam.</p>
  <p style="margin: auto 0 0; font-size: 40px; line-height: 1.35; color: #CFE3D5">Know if you're there before you book. Free 10-question quiz.</p>
  <div style="margin-top: 36px; display: flex; justify-content: space-between; align-items: center"><img src="{LOGO_DARK}" alt="Readyline" style="width: 230px; height: auto; display: block"><span style="font-size: 34px; font-weight: 700">readylineprep.com</span></div>
</div>'''

def agency(h):
    top = 90 if h == 1350 else 300
    return f'''<div style="width: 1080px; height: {h}px; box-sizing: border-box; padding: {top}px 84px {90 if h == 1350 else 380}px; background: linear-gradient(170deg, {PAPER} 30%, #DDEDE1 100%); color: {INK}; font-family: 'Atkinson Hyperlegible', sans-serif; display: flex; flex-direction: column; position: relative; overflow: hidden; isolation: isolate">
  {circle(760, 560, 140 if h == 1350 else 380, "#E1EFE4")}{circle(240, 880, (140 if h == 1350 else 380) + 620, "#CFE5D6")}
  <p style="margin: 0; font-family: Archivo, sans-serif; font-stretch: 62%; font-weight: 800; font-size: {250 if h == 1350 else 280}px; line-height: 0.84; letter-spacing: -0.015em">Who's ready to book?</p>
  <p style="margin: auto 0 0; font-size: 44px; line-height: 1.35; color: #2E5A44">One dashboard for every agent you're training for the NJ Life exam. Free during the beta.</p>
  <div style="margin-top: 40px; display: flex; justify-content: space-between; align-items: center"><img src="{LOGO}" alt="Readyline" style="width: 230px; height: auto; display: block"><span style="font-size: 34px; font-weight: 700">readylineprep.com/for-agencies</span></div>
</div>'''

files = {
  "Main.dc.html": ("Native question post. Feed", 1350, native_post), "Question-story.dc.html": ("Native question post. Story", 1920, native_post),
  "Ready-feed.dc.html": ("70 percent. Feed", 1350, bold70), "Ready-story.dc.html": ("70 percent. Story", 1920, bold70),
  "Law-feed.dc.html": ("Exam numbers note. Feed", 1350, notes), "Law-story.dc.html": ("Exam numbers note. Story", 1920, notes),
  "Agency-feed.dc.html": ("Who's ready to book. Feed", 1350, agency), "Agency-story.dc.html": ("Who's ready to book. Story", 1920, agency),
}
for f, (t, h, fn) in files.items():
    open(f"/home/claude/ads/v2/{f}", "w").write(wrap(t, h, fn(h)))
print("ok")
