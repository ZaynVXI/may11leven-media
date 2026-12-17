"""Ship gate: run on every post folder before showing Zayn or scheduling.
Fails on the mistakes we have already made once:
  - flat saturated colour fields (Same Day v4)
  - slop phrases and em dashes in captions and alt text
  - country hashtags (worldwide rule)
  - missing alt text or caption
Also writes mentor_side_by_side.jpg: our slides next to PXDX, Gärde and Axion frames, for the eye check.
Usage: python3 brand/code/shipgate.py <post_folder> [slide globs...]
"""
import sys, os, re, glob
import numpy as np
from PIL import Image, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SLOP = [r"—", r"it's not .{1,40}, it's", r"not just", r"game.?changer", r"seamless", r"elevate", r"delve",
        r"unleash", r"revolutioni[sz]e", r"journey", r"in today's", r"cutting.?edge", r"next.?level", r"\bvery\b", r"\breally\b",
        r"\bunlock", r"\bempower", r"\bcrafted\b", r"\bcurated\b", r"\bbespoke\b", r"\bleverage\b",
        r"\bstunning\b", r"\binnovative\b", r"\bpassionate\b", r"world.?class", r"\btransformative\b"]
HUMAN_KEYS = ["person_and_moment","human_trace","idea_from","rule_broken","delight","remember_one_thing","any_studio_test","directions_discarded"]
COUNTRIES = ["kenya","rwanda","nigeria","uganda","tanzania","ghana","africa","dubai","uae","lagos","nairobi","kigali"]
MENTORS = ["brand/refs/pxdx-noa/noa-living-card.jpg","brand/refs/garde-mios/mios-planned-vs-completed.jpg","brand/refs/axion/settle-forecast.jpg"]

def flat_fill(path):
    """share of the frame made of saturated blocks with almost no colour variation (paint, not photo)"""
    im = np.asarray(Image.open(path).convert('RGB').resize((540, 675)), dtype=float)
    hsv = np.asarray(Image.open(path).convert('RGB').resize((540, 675)).convert('HSV'), dtype=float)/255
    B = 15; flat = 0; n = 0
    for y in range(0, 675-B+1, B):
        for x in range(0, 540-B+1, B):
            blk = im[y:y+B, x:x+B]; h = hsv[y:y+B, x:x+B]
            n += 1
            if h[...,1].mean() > .35 and h[...,2].mean() > .25 and blk.std(axis=(0,1)).max() < 2.5: flat += 1
    return 100*flat/n

def main():
    d = sys.argv[1]; globs = sys.argv[2:] or ['s*.jpg','p*.jpg']
    files = sorted({f for g in globs for f in glob.glob(os.path.join(d, g)) if re.search(r'/(s|p)\d+[^/]*\.jpg$', f)})
    fails = []
    for f in files:
        ff = flat_fill(f)
        if ff > 12: fails.append(f'{os.path.basename(f)}: {ff:.0f}% flat saturated fill (limit 12). Bring colour in through photo or material.')
    texts = [p for p in glob.glob(os.path.join(d, '*.txt')) if 'caption' in p or 'alt' in p]
    if not texts: fails.append('no caption or alt text file')
    for p in texts:
        t = open(p).read()
        for pat in SLOP:
            for m in re.finditer(pat, t, re.I): fails.append(f'{os.path.basename(p)}: slop "{m.group(0)}"')
        for c in COUNTRIES:
            if re.search(r'#'+c+r'\b', t, re.I): fails.append(f'{os.path.basename(p)}: country hashtag #{c}')
    if files:
        ims = [Image.open(f).convert('RGB').resize((270, 338)) for f in files[:6]]
        ms = [Image.open(os.path.join(R, m)).convert('RGB').resize((270, 338)) for m in MENTORS if os.path.exists(os.path.join(R, m))]
        W = 280*max(len(ims), len(ms)); C = Image.new('RGB', (W, 700), '#222')
        for i, im in enumerate(ims): C.paste(im, (i*280+5, 5))
        for i, im in enumerate(ms): C.paste(im, (i*280+5, 355))
        C.save(os.path.join(d, 'mentor_side_by_side.jpg'), quality=85)
    job = os.path.join(d, 'JOB.md')
    if not os.path.exists(job): fails.append('no JOB.md (copy brand/code/JOB_TEMPLATE.md and fill every line)')
    else:
        for line in open(job):
            m = re.match(r'- (\w+): (.*)', line.strip())
            if not m or m.group(1) == 'shipgate': continue
            k, v = m.group(1), m.group(2).strip()
            if not v or v.startswith('<') or 'TODO' in v: fails.append(f'JOB.md: {k} is empty'); continue
            if v.lower().startswith('skipped:'):
                if len(v) < 20: fails.append(f'JOB.md: {k} skipped without a real reason')
                if k in ('humanizer','stop_slop','design_sweep','moodboard','mentor_refs','preflight','skills_scan','design_workflow','human_touch','kickoff'): fails.append(f'JOB.md: {k} can never be skipped')
                continue
            for pth in re.findall(r'`([^`]+)`', v):
                if not pth.startswith('http') and not os.path.exists(os.path.join(R, pth)) and not os.path.exists(os.path.join(d, pth)):
                    fails.append(f'JOB.md: {k} points to missing file {pth}')
    kick = os.path.join(d, 'KICKOFF.md')
    if not os.path.exists(kick): fails.append('no KICKOFF.md: run python3 brand/code/kickoff.py <folder> <service> before any work')
    else:
        got = {}
        for line in open(kick):
            m = re.match(r'- (\w+): (.*)', line.strip())
            if m: got[m.group(1)] = m.group(2).strip()
        for k in ['problem','skills_picked','skills_left_out','tools_picked','refs_opened','notes_read','links_opened','research_findings','sweep_today']:
            v = got.get(k, '')
            if not v or v.startswith('<'): fails.append(f'KICKOFF.md: {k} is empty'); continue
            if len(v) < 40: fails.append(f'KICKOFF.md: {k} is too thin')
        paths = lambda k: [x for x in re.findall(r'`([^`]+)`', got.get(k,'')) if os.path.exists(os.path.join(R, x))]
        urls = lambda k: re.findall(r'https?://\S+', got.get(k,''))
        if len(paths('refs_opened')) < 3: fails.append('KICKOFF.md: refs_opened needs 3+ real reference files')
        if len(paths('notes_read')) < 3: fails.append('KICKOFF.md: notes_read needs 3+ real learning notes')
        if len(urls('links_opened')) < 2: fails.append('KICKOFF.md: links_opened needs 2+ URLs')
        if len(urls('research_findings')) < 3: fails.append('KICKOFF.md: research_findings needs 3+ source URLs')
        if len([x for x in re.split(r'[;,]', got.get('skills_picked','')) if x.strip()]) < 6: fails.append('KICKOFF.md: skills_picked needs 6+ skills')
    hum = os.path.join(d, 'HUMAN.md')
    if not os.path.exists(hum): fails.append('no HUMAN.md (copy brand/code/HUMAN_TEMPLATE.md): who it is for, the human trace, where the idea came from')
    else:
        got = {}
        for line in open(hum):
            m = re.match(r'- (\w+): (.*)', line.strip())
            if m: got[m.group(1)] = m.group(2).strip()
        for k in HUMAN_KEYS:
            v = got.get(k, '')
            if not v or v.startswith('<'): fails.append(f'HUMAN.md: {k} is empty')
            elif len(v) < 30: fails.append(f'HUMAN.md: {k} is too thin to be specific ("{v}")')
        if got.get('any_studio_test','').lower().startswith('yes'): fails.append('HUMAN.md: any_studio_test says another studio could have made it; redo it')
    print('SHIP GATE:', 'PASS' if not fails else 'FAIL')
    for x in fails: print(' -', x)
    print('Now open mentor_side_by_side.jpg and look: does ours sit next to theirs without looking louder, flatter or more generic?')
    sys.exit(1 if fails else 0)
main()
