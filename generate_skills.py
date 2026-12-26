"""Generates skills-dark.svg / skills-light.svg, the skill bars shown in README.md.

Each number is how many of the 11 projects in README.md use that skill, so
update it when a project is added. Then run `python generate_skills.py`.
Adapted from github.com/Aneeq-uz-Zaman/Aneeq-uz-Zaman.
"""

W = 1180
TOTAL = 11
SKILLS = [
    [("Python", 5), ("LLM apps (Groq, Llama 3.3)", 4), ("Streamlit / Gradio", 4), ("Retrieval (RAG)", 2),
     ("FastAPI", 1), ("scikit-learn", 1)],
    [("JavaScript", 7), ("React", 6), ("Tailwind CSS", 6), ("Vite", 6),
     ("Supabase / PostgreSQL", 1), ("Appwrite", 1)],
]
THEMES = {
    "dark": dict(panel="#121d4f", hair="rgba(255,255,255,0.08)", text="#eef2ff", muted="#b4c0ea",
                 track="rgba(255,255,255,0.08)", a=["#7da2ff", "#c3d3ff", "#ff5468"], head="#1b2a68"),
    "light": dict(panel="#ffffff", hair="rgba(20,35,109,0.10)", text="#0f1842", muted="#48538a",
                  track="rgba(20,35,109,0.08)", a=["#1b2f8f", "#4560cf", "#c91f33"], head="#dfe6f8"),
}
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "ui-sans-serif,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"
ROW, TOP = 52, 92
H = TOP + 6 * ROW + 30


def build(name):
    t = THEMES[name]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{t["a"][0]}"/>'
         f'<stop offset="1" stop-color="{t["a"][2]}"/></linearGradient></defs>',
         f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="{t["panel"]}" stroke="{t["hair"]}"/>',
         f'<rect x="1" y="1" width="{W-2}" height="46" rx="18" fill="{t["head"]}" fill-opacity="0.6"/>']
    for i, c in enumerate(t["a"][::-1]):
        o.append(f'<circle cx="{26+i*20}" cy="24" r="5.5" fill="{c}"/>')
    o.append(f'<text x="{W/2}" y="28" text-anchor="middle" font-family="{MONO}" font-size="13" '
             f'fill="{t["muted"]}">skills.sh — ./count --projects</text>')
    bw = 470
    for col, items in enumerate(SKILLS):
        x = 50 + col * 570
        for i, (label, lv) in enumerate(items):
            y = TOP + i * ROW
            d = round(0.2 + (col * 6 + i) * 0.12, 2)
            o.append(f'<text x="{x}" y="{y}" font-family="{SANS}" font-size="16" font-weight="600" fill="{t["text"]}">{label}</text>')
            o.append(f'<text x="{x+bw+30}" y="{y}" text-anchor="end" font-family="{MONO}" font-size="14" fill="{t["muted"]}">{lv} of {TOTAL} projects</text>')
            o.append(f'<rect x="{x}" y="{y+12}" width="{bw+30}" height="9" rx="4.5" fill="{t["track"]}"/>')
            o.append(f'<rect x="{x}" y="{y+12}" width="0" height="9" rx="4.5" fill="url(#g)">'
                     f'<animate attributeName="width" from="0" to="{(bw+30)*lv/TOTAL:.1f}" begin="{d}s" dur="1.4s" '
                     f'fill="freeze" calcMode="spline" keySplines="0.22 1 0.36 1" keyTimes="0;1"/></rect>')
    o.append("</svg>")
    open(f"skills-{name}.svg", "w", encoding="utf-8").write("\n".join(o))
    print("wrote", f"skills-{name}.svg")


for n in THEMES:
    build(n)
