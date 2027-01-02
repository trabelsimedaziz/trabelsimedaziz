"""Draws info-card.svg. Change the text below, then run from the repo folder:
python scripts/make_info_card.py"""
import os
import textwrap
from pathlib import Path

NOW = "Final-year CS student (IIT Sfax), IT administrator & developer"
PUBLISHER = "Glyphscape on the Microsoft Store"
STACK = (
    "Java, Python, JavaScript, Dart, C#, PHP, SQL, Spring Boot, Node.js, "
    "React, Flutter, JavaFX, Dash, OpenGL, Unity, MySQL, PostgreSQL, "
    "Firebase, Docker, AWS, Linux, Git"
)
SECTIONS = [
    ("Can do", [
        "Full-stack web apps, REST APIs and microservices",
        "Desktop (JavaFX), mobile (Flutter) and real-time graphics",
        "AI agents, data dashboards, Linux and AWS deployment",
    ]),
    ("Already built", [
        "Glyphscape: live wallpaper for Windows (Python, OpenGL)",
        "Telecom signal dashboard (Dash, PostgreSQL)",
        "AEGIS smart door access control (Node.js, MQTT)",
        "Event booking microservices (Spring Boot, Docker)",
        "StudyBuddy AI study app (Flutter, Firebase, Gemini)",
        "NAU Convention Manager (Node.js, Express, MySQL)",
    ]),
    ("In progress", [
        "Clapkin: AI agent for YouTube Shorts (Node.js, Python)",
        "Stock & POS for two retail companies (JavaFX, MySQL)",
    ]),
]

WIDTH = 640
LINE_HEIGHT = 20
FONT_SIZE = 13
TITLE_BAR_H = 34
WRAP_CHARS = 72

BG = "#0d1117"
TITLE_BG = "#161b22"
LABEL_COLOR = "#58a6ff"
VALUE_COLOR = "#c9d1d9"
BORDER = "#30363d"


def escape(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def labelled(label, text):
    """Wraps a text, leaving room for the label on its first line."""
    parts = textwrap.wrap(text, width=WRAP_CHARS, initial_indent=" " * (len(label) + 2))
    return [(label if i == 0 else "", part.strip()) for i, part in enumerate(parts)]


def build_lines():
    lines = labelled("Now", NOW) + labelled("Publisher", PUBLISHER) + labelled("Stack", STACK)
    for title, items in SECTIONS:
        lines.append((title, ""))
        for item in items:
            lines += [("", part) for part in textwrap.wrap("- " + item, width=WRAP_CHARS)]
    return lines


def build_svg(out_path="info-card.svg"):
    static = os.environ.get("STATIC") == "1"
    lines = build_lines()
    height = TITLE_BAR_H + len(lines) * LINE_HEIGHT + 20

    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}">')
    parts.append(f'<rect width="100%" height="100%" fill="{BG}" stroke="{BORDER}" stroke-width="1" rx="6"/>')
    parts.append(f'<rect width="100%" height="{TITLE_BAR_H}" fill="{TITLE_BG}" rx="6"/>')
    for cx, colour in ((18, "#ff5f56"), (38, "#ffbd2e"), (58, "#27c93f")):
        parts.append(f'<circle cx="{cx}" cy="{TITLE_BAR_H // 2}" r="6" fill="{colour}"/>')
    parts.append(f'<text x="{WIDTH // 2}" y="{TITLE_BAR_H // 2 + 4}" text-anchor="middle" font-family="monospace" font-size="12" fill="{VALUE_COLOR}">neofetch</text>')
    parts.append(f'<style>.label {{ font-family: monospace; font-size: {FONT_SIZE}px; fill: {LABEL_COLOR}; font-weight: bold; }} .value {{ font-family: monospace; font-size: {FONT_SIZE}px; fill: {VALUE_COLOR}; }}</style>')

    y = TITLE_BAR_H + 22
    for i, (label, value) in enumerate(lines):
        delay = round(i * 0.06, 2)
        opacity = "1" if static else "0"
        anim = "" if static else f'<animate attributeName="opacity" from="0" to="1" begin="{delay}s" dur="0.25s" fill="freeze"/>'
        content = f'<tspan class="label">{escape(label)}:</tspan> ' if label else ""
        content += f'<tspan class="value">{escape(value)}</tspan>'
        parts.append(f'<text x="20" y="{y}" opacity="{opacity}">{content}{anim}</text>')
        y += LINE_HEIGHT

    parts.append('</svg>')
    Path(out_path).write_text("\n".join(parts), encoding="utf-8")
    print(f"Saved {out_path}")


if __name__ == "__main__":
    build_svg()
