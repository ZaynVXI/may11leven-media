#!/usr/bin/env python3
"""Project kickoff: run before ANY work (Zayn: never skip skills, tools, resources or research).

Usage: python3 brand/code/kickoff.py <job folder> <service> [service ...]
Services: branding uiux product web ai automation 3d social content

Writes two files into the job folder:
  kickoff_scan.txt  every skill, tool, reference image, video sheet, learning note and link we hold
  KICKOFF.md        the shortlist for this service, with blanks for what was picked, opened and found
The ship gate fails any job whose KICKOFF.md is missing or thin.
"""
import json, os, re, sys, glob

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
J = lambda *p: os.path.join(R, *p)

ALWAYS_SKILLS = ["unslop", "may11leven-design-workflow", "may11leven-human-touch", "may11leven-problem-first",
                 "may11leven-minimalism", "may11leven-color", "may11leven-typography", "may11leven-anti-slop",
                 "may11leven-preflight", "humanizer", "stop-slop", "design-challenge-framer", "desk-research-digest"]
ALWAYS_NOTES = ["thierry-rolin.md", "design-sweep.md", "openinghours.md", "colour-mentors.md", "photography-direction.md", "design-principles-human.md",
                "steal-like-an-artist.md", "pxdx.md", "axion.md", "garde-and-nels.md", "motto.md", "lebedev.md"]

SERVICES = {
    "branding": dict(kw=["brand", "logo", "identity", "typograph", "color", "colour", "font", "packag", "symbol"],
                     notes=["branding.md", "logo-identity.md", "brand-platform.md", "fonts.md", "luxury-minimal.md", "handi-skh.md", "kalypso.md", "betteroff.md"],
                     refs=["thierry-rolin", "motto", "handi", "skh", "lebedev-", "holographik-", "nuevo-", "kalypso", "betteroff", "logo-gallery"],
                     research=["Who the client's buyer is and the moment they meet the brand", "Three real competitors: what they look like and what they all repeat", "What the place, material or craft of the business looks like in real photos"]),
    "uiux": dict(kw=["ui", "ux", "interface", "unslop", "astryx", "hairline", "accessib", "mobbin", "better-", "usability", "journey", "cuj", "layout", "interaction"],
                 notes=["oripio-pulsemind.md", "design-engineering-guide.md", "ui-libraries-2.md", "uiux.md", "ui-details.md", "apps.md", "accessibility.md", "nngroup.md", "learnui.md", "design-systems.md", "memorisely.md"],
                 refs=["oripio-pulsemind", "x6sense", "ui-libraries", "garde-mios", "axion", "pxdx", "harvey", "darkproduct", "device-mockups"],
                 research=["Mobbin: 3+ shipped apps solving the same flow, and what they get wrong", "The user's worst day in this flow (errors, slow network, fraud, edge data)", "Accessibility needs of this audience (contrast, size, language, low-end phones)"]),
    "product": dict(kw=["product", "pmg-", "prototype", "assumption", "jtbd", "persona", "concept", "dfv", "hmw", "opportunity", "founder"],
                    notes=["product-research.md", "prototype-posts.md", "pxdx.md", "garde-and-nels.md", "founder-idea-test.md", "method.md"],
                    refs=["pxdx", "garde-mios", "axion", "harvey"],
                    research=["The real problem with sources (numbers, reports, news)", "Who already sells a fix, at what price, and the complaints in their reviews", "The riskiest assumption and how we would test it"]),
    "web": dict(kw=["web", "site", "awwwards", "hallmark", "unslop", "astryx", "hairline", "21st", "gsap", "threejs", "landing", "seo", "transition", "scroll", "jury"],
                notes=["design-engineering-guide.md", "ui-libraries-2.md", "edoardo-lunardi.md", "louis-raille.md", "web.md", "web-stack.md", "sites.md", "awwwards.md", "obys.md", "obys-cwdp.md", "raw-site.md", "motto-ivo-web.md", "betteroff.md", "refero-styles.md"],
                refs=["inspo-sites", "obys", "raw", "betteroff", "motto"],
                research=["Awwwards: 3 recent Sites of the Day in this category and why they won", "What visitors come to do on this site (top three tasks)", "Speed and accessibility targets for the audience's devices"]),
    "ai": dict(kw=["ai", "agent", "llm", "prompt", "spec-the-ai", "guardrail", "genai", "mcp"],
               notes=["agent-os-reel.md", "oripio-pulsemind.md", "ui-libraries-2.md", "ai-product-process.md", "ai-design-os.md", "genai.md", "qclay-ai.md", "harvey-redesign.md", "automation.md"],
               refs=["harvey", "axion", "pxdx"],
               research=["What the AI does when it is wrong, tricked or out of money (failure modes)", "Who checks its work and when a human takes over", "Real incidents of similar AI going wrong, with sources"]),
    "automation": dict(kw=["automat", "agent", "workflow", "mcp", "connector", "crm", "zapier", "ops"],
                       notes=["automation.md", "ai-product-process.md", "client-acquisition.md"],
                       refs=["harvey", "axion"],
                       research=["The manual process today, step by step, with time spent", "Which tools the client already pays for and what connects to them", "What breaks if the automation fails at 2:00 AM, and who hears about it"]),
    "3d": dict(kw=["blender", "3d", "render", "material", "lighting", "threejs", "packag", "merch", "mockup"],
               notes=["3d.md", "packaging-merch.md", "device-mockups.md", "motto.md"],
               refs=["device-mockups", "darkproduct", "motto", "documents"],
               research=["Real reference photos of the object and material", "How top studios light and frame this kind of object", "Print or production limits if it will be made for real"]),
    "social": dict(kw=["social", "reel", "caption", "hook", "carousel", "instagram", "linkedin", "motion", "story", "hashtag", "video"],
                   notes=["reels.md", "motion-learnings.md", "figma-motion.md", "pxdx-motion-skill-method.md", "motto-captions.md", "self-marketing.md", "marketing.md"],
                   refs=["holographik-reels", "cominvi-reel", "lebedev-reel", "obrazur-reel", "pxdx-skill-tutorial", "pxdx-noa", "axion"],
                   research=["What is trending on the design sites today and why", "What our audience is struggling with this week", "How the mentors posted a similar piece (format, length, caption)"]),
}
SERVICES["content"] = SERVICES["social"]


def all_links():
    links = set()
    for f in glob.glob(J("brand", "learning", "**", "*.md"), recursive=True) + glob.glob(J("brand", "refs", "**", "*.md"), recursive=True):
        for u in re.findall(r"https?://[^\s)\]>`\"']+", open(f, errors="ignore").read()):
            links.add(u.rstrip(".,"))
    return sorted(links)


def main():
    if len(sys.argv) < 3 or any(s not in SERVICES for s in sys.argv[2:]):
        sys.exit(__doc__)
    job, services = sys.argv[1], sys.argv[2:]
    os.makedirs(job, exist_ok=True)
    m = json.load(open(J("brand", "skills", "manifest.json")))
    names = {s["skill_name"] for s in m["skills"]}
    home = os.path.expanduser("~/.claude")
    for f in glob.glob(os.path.join(home, "skills", "**", "SKILL.md"), recursive=True) + glob.glob(os.path.join(home, "plugins", "**", "SKILL.md"), recursive=True):
        mm = re.search(r'^name:\s*"?([^"\n]+)"?', open(f, errors="ignore").read(), re.M)
        names.add((mm.group(1) if mm else os.path.basename(os.path.dirname(f))).strip())
    skills = sorted(names)
    refs = sorted(os.path.relpath(p, R) for p in glob.glob(J("brand", "refs", "**", "*"), recursive=True) if os.path.isfile(p))
    notes = sorted(os.path.relpath(p, R) for p in glob.glob(J("brand", "learning", "**", "*.md"), recursive=True))
    tools = re.findall(r"^\| ([^|]+?) \|", open(J("software", "README.md")).read(), re.M)
    tools = [t for t in tools if t not in ("Tool", "App") and not t.startswith("-")]
    links = all_links()
    videos = [r for r in refs if "reel" in r or "frames" in r or r.endswith((".mp4", ".mov"))]

    with open(os.path.join(job, "kickoff_scan.txt"), "w") as f:
        f.write(f"SKILLS ({len(skills)})\n" + "\n".join(skills))
        f.write(f"\n\nTOOLS AND APPS ({len(tools)})\n" + "\n".join(tools))
        f.write(f"\n\nREFERENCE FILES ({len(refs)}, of which {len(videos)} video frame sheets)\n" + "\n".join(refs))
        f.write(f"\n\nLEARNING NOTES ({len(notes)})\n" + "\n".join(notes))
        f.write(f"\n\nLINKS ZAYN AND WE SAVED ({len(links)})\n" + "\n".join(links))

    kw = sorted({k for s in services for k in SERVICES[s]["kw"]})
    def hit(name):
        toks = re.split(r"[-_:./]", name.lower())
        return any(name.lower().startswith(k) if k.endswith("-") else any(t.startswith(k) for t in toks) for k in kw)
    short = [s for s in skills if hit(s)]
    snotes = sorted({n for s in services for n in SERVICES[s]["notes"]} | set(ALWAYS_NOTES))
    snotes = [n for n in snotes if os.path.exists(J("brand", "learning", n))]
    srefs = sorted({r for r in refs for s in services for p in SERVICES[s]["refs"] if p in r})
    slinks = [u for u in links if any(k in u.lower() for k in ("pxdx", "axion", "garde", "awwwards", "mobbin", "behance", "savee", "cosmos", "pinterest", "motto", "lebedev", "betteroff", "kalyp", "openinghours", "edoardolunardi", "thierryrolin", "louisraille", "conradhouse", "are.na", "x6sense", "reactbits", "animate-ui", "skiper", "affectui", "21st.dev", "boardui", "bencho", "untitledui", "reui", "intentui", "kibo-ui", "craftwork", "unstill", "unsection", "a1.gallery", "thefwa", "maxibestof", "collectui", "coolest.design", "ui-feed", "delights.design", "waviboy", "reactbits", "aceternity", "magicui", "fancycomponents", "horizonx", "shadcn"))]
    research = [q for s in services for q in SERVICES[s]["research"]]

    out = [f"# Kickoff: {os.path.basename(os.path.abspath(job))}", "",
           f"Services: {', '.join(services)}. Full scan: `kickoff_scan.txt` ({len(skills)} skills, {len(tools)} tools and apps, {len(refs)} reference files incl. {len(videos)} video sheets, {len(notes)} notes, {len(links)} links).",
           "Fill every line before any layout, render, copy or code. The ship gate checks this file.", "",
           "## Shortlist from the scan (pick from these and the full scan)",
           "Always: " + ", ".join(ALWAYS_SKILLS),
           f"For this service ({len(short)}): " + ", ".join(short), "",
           "Notes to read: " + ", ".join(f"`brand/learning/{n}`" for n in snotes), "",
           f"References for this service ({len(srefs)}): " + ", ".join(srefs[:80]) + (" ..." if len(srefs) > 80 else ""), "",
           "Mentor and design-site links: " + " ".join(slinks[:90]), "",
           "Research questions for this service:", *[f"  - {q}" for q in research], "",
           "## Picks (one line each; paths in backticks, links as full URLs)",
           "- problem: <the real problem and the gap, in one or two sentences>",
           "- skills_picked: <at least 6 skills, each with why>",
           "- skills_left_out: <obvious ones not used, and why>",
           "- tools_picked: <Figma, Blender, GIMP, Playwright, ffmpeg and the rest: which and why, or why not>",
           "- refs_opened: <at least 3 reference images or video sheets actually opened, in backticks, with what each teaches>",
           "- notes_read: <at least 3 learning notes read, in backticks>",
           "- links_opened: <at least 2 mentor or design-site URLs opened today, with what was found>",
           "- research_findings: <answers to the research questions, with at least 3 source URLs>",
           "- sweep_today: <what is trending on the design sites today, why, and what problem people are solving>",
           ""]
    open(os.path.join(job, "KICKOFF.md"), "w").write("\n".join(out))
    print(f"Wrote {job}/KICKOFF.md and kickoff_scan.txt: {len(skills)} skills, {len(tools)} tools, {len(refs)} refs, {len(notes)} notes, {len(links)} links scanned; {len(short)} service skills shortlisted.")


main()
