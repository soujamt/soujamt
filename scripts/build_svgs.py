#!/usr/bin/env python3
"""Genera assets/banner.svg y assets/whoami.svg para el perfil de GitHub de soujamt.

Uso (desde la raíz del repo):  python3 scripts/build_svgs.py scripts/icons.json assets

Logos: Simple Icons (CC0, https://simpleicons.org) y Devicon para Java (MIT, https://devicon.dev).
Para cambiar los lenguajes del banner, edita LANGS en banner() y agrega el logo a icons.json.
"""
import html
import json
import pathlib
import random
import re
import sys

ICONS = json.load(open(sys.argv[1]))
OUT = pathlib.Path(sys.argv[2])

MONO = "'SFMono-Regular',Menlo,Consolas,'Liberation Mono',monospace"
SANS = "'Segoe UI','Helvetica Neue',Arial,sans-serif"


def n(x):
    s = f"{x:.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def esc(s):
    return html.escape(s, quote=False)


def logo_defs(keys, prefix):
    return "".join(f'<path id="{prefix}{k}" d="{" ".join(ICONS[k]["d"])}"/>' for k in keys)


def logo(k, size, prefix, attrs=""):
    """Logo centrado en el origen local."""
    vb = float(ICONS[k]["viewBox"].split()[2])
    return (f'<g transform="translate({n(-size / 2)} {n(-size / 2)}) scale({n(size / vb)})">'
            f'<use href="#{prefix}{k}" xlink:href="#{prefix}{k}" {attrs}/></g>')


def accent_keyframes(colors, P):
    kf = "".join(f"{n(i * P)}%{{color:{c}}}{n((i + 1) * P - 0.4)}%{{color:{c}}}" for i, c in enumerate(colors))
    return f"@keyframes accent{{{kf}100%{{color:{colors[0]}}}}}"


# ───────────────────────────── BANNER ─────────────────────────────
def banner():
    W, H = 1200, 400
    CX, CY = 990, 200
    LANGS = [
        ("laravel", "LARAVEL", "#FF2D20", "php artisan serve"),
        ("react", "REACT", "#61DAFB", "npm run dev"),
        ("php", "PHP", "#9AA2FF", "composer install"),
        ("python", "PYTHON", "#FFD43B", "python3 main.py"),
        ("typescript", "TYPESCRIPT", "#3B82F6", "npx tsc --noEmit"),
        ("java-devicon", "JAVA", "#F89820", "./mvnw spring-boot:run"),
        ("docker", "DOCKER", "#1D9BF0", "docker compose up -d"),
        ("angular", "ANGULAR", "#F43F8E", "ng serve --open"),
    ]
    N = len(LANGS)
    SLOT = 3.0
    T = N * SLOT
    P = 100 / N

    def dly(i):
        return f"-{n(T - i * SLOT)}s"

    css = f"""
.root{{color:{LANGS[0][2]};animation:accent {n(T)}s linear infinite}}
{accent_keyframes([c for _, _, c, _ in LANGS], P)}
.vis{{opacity:0;animation:vis {n(T)}s linear infinite;animation-delay:var(--d)}}
.vis.first{{opacity:1}}
@keyframes vis{{0%{{opacity:0}}0.5%{{opacity:1}}{n(P - 0.5)}%{{opacity:1}}{n(P)}%{{opacity:0}}100%{{opacity:0}}}}
.pop{{transform-origin:0 0;animation:pop {n(T)}s cubic-bezier(.2,.8,.2,1) infinite;animation-delay:var(--d)}}
@keyframes pop{{0%{{transform:scale(.15) rotate(-120deg)}}1.8%{{transform:scale(1.18) rotate(8deg)}}2.8%{{transform:scale(1) rotate(0deg)}}{n(P - 1.2)}%{{transform:scale(1) rotate(0deg)}}{n(P)}%{{transform:scale(1.7) rotate(25deg)}}100%{{transform:scale(1.7) rotate(25deg)}}}}
.ga,.gb{{opacity:0;animation:ga {n(T)}s steps(1) infinite;animation-delay:var(--d)}}
.gb{{animation-name:gb}}
@keyframes ga{{0%{{opacity:.9;transform:translate(-9px,3px)}}.6%{{transform:translate(7px,-2px)}}1.2%{{transform:translate(-4px,1px)}}1.8%{{opacity:0;transform:translate(0,0)}}{n(P - 1.4)}%{{opacity:.9;transform:translate(8px,-3px)}}{n(P - .8)}%{{transform:translate(-6px,2px)}}{n(P)}%{{opacity:0;transform:translate(0,0)}}100%{{opacity:0}}}}
@keyframes gb{{0%{{opacity:.9;transform:translate(8px,-2px)}}.6%{{transform:translate(-6px,3px)}}1.2%{{transform:translate(5px,-1px)}}1.8%{{opacity:0;transform:translate(0,0)}}{n(P - 1.4)}%{{opacity:.9;transform:translate(-7px,2px)}}{n(P - .8)}%{{transform:translate(6px,-3px)}}{n(P)}%{{opacity:0;transform:translate(0,0)}}100%{{opacity:0}}}}
.typ{{animation:typ {n(T)}s infinite;animation-delay:var(--d)}}
@keyframes typ{{0%,0.8%{{clip-path:inset(0 100% 0 0)}}5%,100%{{clip-path:inset(0 0 0 0)}}}}
.car{{transform:translateX(var(--w));animation:car {n(T)}s infinite;animation-delay:var(--d)}}
@keyframes car{{0%,0.8%{{transform:translateX(0)}}5%,100%{{transform:translateX(var(--w))}}}}
.blink{{animation:blink 1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
.prog{{transform-box:fill-box;transform-origin:left center;animation:prog {n(SLOT)}s linear infinite}}
@keyframes prog{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
.flash{{opacity:0;animation:flash {n(SLOT)}s linear infinite}}
@keyframes flash{{0%{{opacity:.18}}5%{{opacity:0}}95%{{opacity:0}}100%{{opacity:.18}}}}
.na,.nb{{opacity:0;animation:na {n(SLOT)}s steps(1) infinite}}
.nb{{animation-name:nb}}
@keyframes na{{0%{{opacity:.85;transform:translate(-7px,2px)}}2%{{transform:translate(6px,-2px)}}4%{{transform:translate(-3px,1px)}}6%{{opacity:0;transform:translate(0,0)}}48%{{opacity:.6;transform:translate(4px,0)}}49%{{opacity:0;transform:translate(0,0)}}95%{{opacity:.85;transform:translate(5px,-1px)}}97.5%{{transform:translate(-6px,2px)}}100%{{opacity:.85;transform:translate(-7px,2px)}}}}
@keyframes nb{{0%{{opacity:.85;transform:translate(7px,-2px)}}2%{{transform:translate(-5px,2px)}}4%{{transform:translate(4px,-1px)}}6%{{opacity:0;transform:translate(0,0)}}48%{{opacity:.6;transform:translate(-4px,0)}}49%{{opacity:0;transform:translate(0,0)}}95%{{opacity:.85;transform:translate(-5px,1px)}}97.5%{{transform:translate(6px,-2px)}}100%{{opacity:.85;transform:translate(7px,-2px)}}}}
.sl,.gbar{{opacity:0;animation:sl {n(SLOT)}s steps(1) infinite}}
@keyframes sl{{0%{{opacity:1;transform:translateX(var(--a))}}2%{{transform:translateX(var(--b))}}4.5%{{opacity:0;transform:translateX(0)}}96%{{opacity:1;transform:translateX(var(--b))}}98%{{transform:translateX(var(--a))}}100%{{opacity:1;transform:translateX(var(--a))}}}}
.spin{{transform-origin:{CX}px {CY}px;animation:spin 60s linear infinite}}
.spin.f{{animation-duration:4s}}
.spin.m{{animation-duration:9s}}
.spin.r{{animation-duration:18s;animation-direction:reverse}}
.spin.s{{animation-duration:30s}}
.spin.o{{animation-duration:6s;animation-direction:reverse}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.rain{{animation:rain 12s linear infinite}}
@keyframes rain{{from{{transform:translateY(-400px)}}to{{transform:translateY(0)}}}}
.scan{{animation:scan 5s linear infinite}}
@keyframes scan{{from{{transform:translateY(-140px)}}to{{transform:translateY(420px)}}}}
.run{{animation:run 7s linear infinite}}
@keyframes run{{to{{stroke-dashoffset:-1000}}}}
.tick{{animation:tick var(--t) linear infinite}}
@keyframes tick{{to{{transform:translateX(var(--l))}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
"""

    # ── lluvia de código ──
    rnd = random.Random(42)
    toks = ["<?php", "fn()", "=>", "def", "class", "import", "const", "let", "async", "await", "public",
            "static", "void", "return", "SELECT", "FROM", "WHERE", "npm i", "pip", "ng g", "{ }", "[ ]", "::",
            "->", "$this", "self", "new", "try", "catch", "yield", "lambda", "enum", "export", "useState",
            "true", "null", "None", "0x1F", "echo", "print()", "String", "List<>", "int", "@Override",
            "route()", "dd()", "map()", "<div>", "</>", "docker", "JOIN", "git", "artisan", "tsc", "mvn"]
    rain = []
    for x in range(22, W, 74):
        dur = rnd.uniform(9, 20)
        op = rnd.uniform(.07, .17)
        col = [rnd.choice(toks) for _ in range(20)]
        spans = "".join(f'<tspan x="{x}" y="{14 + j * 20}">{esc(t)}</tspan>' for j, t in enumerate(col + col))
        rain.append(f'<text class="rain" style="animation-duration:{n(dur)}s;animation-delay:-{n(rnd.uniform(0, dur))}s" '
                    f'opacity="{n(op)}">{spans}</text>')

    # ── slots sincronizados ──
    logos, cmds, labels, counters = [], [], [], []
    for i, (k, label, _c, cmd) in enumerate(LANGS):
        first = " first" if i == 0 else ""
        logos.append(
            f'<g class="vis{first}" style="--d:{dly(i)}"><g class="pop">'
            f'<g class="ga">{logo(k, 86, "lg-", "fill=\"#00F0FF\"")}</g>'
            f'<g class="gb">{logo(k, 86, "lg-", "fill=\"#FF0055\"")}</g>'
            f'{logo(k, 86, "lg-", "fill=\"currentColor\" filter=\"url(#glow)\"")}</g></g>')
        w = len(cmd) * 12
        cmds.append(
            f'<g class="vis{first}" style="--d:{dly(i)}">'
            f'<text class="typ" x="150" y="280" textLength="{w}" style="animation-timing-function:steps({len(cmd)})">{esc(cmd)}</text>'
            f'<g class="car" style="--w:{w}px;animation-timing-function:steps({len(cmd)})">'
            f'<rect class="blink" x="151" y="262" width="11" height="22" fill="currentColor"/></g></g>')
        lab = f"LANG://{label}"
        labels.append(f'<g class="vis{first}" style="--d:{dly(i)}"><text x="{CX}" y="{CY + 64}" text-anchor="middle" '
                      f'textLength="{len(lab) * 9.4:.0f}">{esc(lab)}</text></g>')
        counters.append(f'<g class="vis{first}" style="--d:{dly(i)}"><text x="610" y="311">{i + 1:02d}/{N:02d}</text></g>')

    # ── ticker ──
    items = ["LARAVEL", "PHP", "REACT", "TYPESCRIPT", "JAVASCRIPT", "PYTHON", "JAVA", "SPRING", "ANGULAR",
             "LIVEWIRE", "INERTIA", "TAILWIND", "MYSQL", "POSTGRESQL", "DOCKER", "GIT", "LINUX"]
    sep = '<tspan fill="currentColor">\u00a0◆\u00a0</tspan>'
    tick_txt = "".join(f"{esc(it)}{sep}" for it in items)
    chars = sum(len(it) + 3 for it in items)
    L = round(chars * 9.4)

    def tick_copy(x):
        return f'<text x="{x}" y="383" textLength="{L}" lengthAdjust="spacing">{tick_txt}</text>'

    # ── anillos del reactor ──
    def bracket(x, y, dx, dy):
        return f'<path d="M{x} {y + dy * 18}V{y}H{x + dx * 18}"/>'

    hexagon = " ".join(
        f"{'M' if j == 0 else 'L'}{n(CX + 90 * __import__('math').cos(__import__('math').radians(60 * j - 90)))} "
        f"{n(CY + 90 * __import__('math').sin(__import__('math').radians(60 * j - 90)))}" for j in range(6)) + "Z"

    name_attrs = f'x="52" y="224" textLength="690" lengthAdjust="spacingAndGlyphs"'

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" class="root" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Jamt Mendoza — Full-Stack Developer · Laravel, PHP, React, TypeScript, Python, Java, Angular, Docker">
<!-- Generado con scripts/build_svgs.py · Logos: Simple Icons (CC0) · Java: Devicon (MIT) -->\n<title>Jamt Mendoza — Full-Stack Developer</title>
<style>{css}</style>
<defs>
  {logo_defs([k for k, *_ in LANGS], "lg-")}
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  <clipPath id="s1"><rect x="0" y="162" width="{W}" height="16"/></clipPath>
  <clipPath id="s2"><rect x="0" y="198" width="{W}" height="11"/></clipPath>
  <radialGradient id="core" cx="{n(CX / W)}" cy="{n(CY / H)}" r=".42">
    <stop offset="0" stop-color="currentColor" stop-opacity=".34"/><stop offset="1" stop-color="currentColor" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="vig" cx=".5" cy=".5" r=".75">
    <stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".6"/>
  </radialGradient>
  <linearGradient id="scrim" x1="0" x2="1">
    <stop offset="0" stop-color="#07070a" stop-opacity=".9"/><stop offset=".6" stop-color="#07070a" stop-opacity=".6"/><stop offset="1" stop-color="#07070a" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="band" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="currentColor" stop-opacity="0"/><stop offset=".5" stop-color="currentColor" stop-opacity=".09"/><stop offset="1" stop-color="currentColor" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="shine" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="260" y2="0">
    <stop offset="0" stop-color="currentColor"/><stop offset=".42" stop-color="currentColor"/><stop offset=".5" stop-color="#ffffff"/><stop offset=".58" stop-color="currentColor"/><stop offset="1" stop-color="currentColor"/>
    <animateTransform attributeName="gradientTransform" type="translate" from="-400 0" to="1400 0" dur="4.5s" repeatCount="indefinite"/>
  </linearGradient>
  <linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="currentColor" stop-opacity="0"/><stop offset="1" stop-color="currentColor" stop-opacity=".45"/>
  </linearGradient>
  <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#fff" stroke-opacity=".045"/></pattern>
  <pattern id="lines" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" fill-opacity=".3"/></pattern>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <filter id="halo" x="-10%" y="-60%" width="120%" height="220%"><feGaussianBlur stdDeviation="14"/></filter>
  <filter id="soft" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="16"/></filter>
</defs>

<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="#07070a"/>
  <rect width="{W}" height="{H}" fill="url(#core)"/>
  <rect width="{W}" height="{H}" fill="url(#grid)"/>

  <!-- lluvia de código multi-lenguaje -->
  <g font-family="{MONO}" font-size="12" fill="currentColor">{"".join(rain)}</g>
  <rect width="860" height="{H}" fill="url(#scrim)"/>
  <rect class="scan" width="{W}" height="140" fill="url(#band)"/>

  <!-- barra superior -->
  <circle cx="28" cy="27" r="6" fill="#ff5f57"/><circle cx="50" cy="27" r="6" fill="#febc2e"/><circle cx="72" cy="27" r="6" fill="#28c840"/>
  <g font-family="{MONO}" font-size="13" font-weight="600">
    <text x="94" y="32" fill="#7d7d8c">~/soujamt — zsh — polyglot mode</text>
    <circle cx="1013" cy="27" r="4.5" fill="#ff3b30"><animate attributeName="opacity" values="1;.15;1" dur="1.2s" repeatCount="indefinite"/></circle>
    <text x="1170" y="32" text-anchor="end" fill="#a1a1ad" textLength="146" lengthAdjust="spacing">LIVE · PERÚ · UTC−5</text>
  </g>
  <rect y="52" width="{W}" height="1" fill="#fff" fill-opacity=".06"/>

  <!-- pills -->
  <g font-family="{MONO}" font-size="13" font-weight="700">
    <rect x="52" y="84" width="196" height="28" rx="14" fill="currentColor" fill-opacity=".14" stroke="currentColor" stroke-opacity=".7"/>
    <circle cx="72" cy="98" r="5" fill="#28c840"><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></circle>
    <text x="86" y="103" fill="#fff" textLength="146" lengthAdjust="spacing">OPEN TO WORK</text>
    <rect x="260" y="84" width="240" height="28" rx="14" fill="#fff" fill-opacity=".04" stroke="#fff" stroke-opacity=".22"/>
    <text x="278" y="103" fill="#e6e6ea" textLength="204" lengthAdjust="spacing">FULL-STACK DEVELOPER</text>
  </g>

  <!-- nombre con glitch RGB + slices -->
  <g font-family="{SANS}" font-weight="900" font-size="92">
    <text {name_attrs} fill="currentColor" opacity=".55" filter="url(#halo)">JAMT MENDOZA</text>
    <text class="na" {name_attrs} fill="#00F0FF">JAMT MENDOZA</text>
    <text class="nb" {name_attrs} fill="#FF0055">JAMT MENDOZA</text>
    <text {name_attrs}><tspan fill="#F5F5F7">JAMT </tspan><tspan fill="url(#shine)">MENDOZA</tspan></text>
    <g clip-path="url(#s1)"><text class="sl" style="--a:-24px;--b:16px" {name_attrs}><tspan fill="#F5F5F7">JAMT </tspan><tspan fill="currentColor">MENDOZA</tspan></text></g>
    <g clip-path="url(#s2)"><text class="sl" style="--a:20px;--b:-12px" {name_attrs}><tspan fill="#F5F5F7">JAMT </tspan><tspan fill="currentColor">MENDOZA</tspan></text></g>
  </g>

  <!-- terminal: el comando cambia con el lenguaje -->
  <g font-family="{MONO}" font-size="20" font-weight="600">
    <text x="56" y="280" fill="#6b6b7b" textLength="60">~/dev</text>
    <text x="126" y="280" fill="currentColor">❯</text>
    <g fill="#EDEDF2">{"".join(cmds)}</g>
  </g>

  <!-- progreso hasta el siguiente lenguaje -->
  <rect x="56" y="306" width="540" height="3" rx="1.5" fill="#fff" fill-opacity=".1"/>
  <rect class="prog" x="56" y="306" width="540" height="3" rx="1.5" fill="currentColor"/>
  <g font-family="{MONO}" font-size="13" font-weight="700" fill="currentColor">{"".join(counters)}</g>

  <!-- reactor políglota -->
  <g fill="none" stroke="currentColor">
    <g stroke-width="2" stroke-opacity=".8">
      {bracket(CX - 142, CY - 142, 1, 1)}{bracket(CX + 142, CY - 142, -1, 1)}{bracket(CX - 142, CY + 142, 1, -1)}{bracket(CX + 142, CY + 142, -1, -1)}
    </g>
    <line x1="{CX - 150}" y1="{CY}" x2="{CX + 150}" y2="{CY}" stroke-opacity=".12"/>
    <line x1="{CX}" y1="{CY - 150}" x2="{CX}" y2="{CY + 150}" stroke-opacity=".12"/>
    <g class="spin">
      <circle cx="{CX}" cy="{CY}" r="132" stroke-width="8" stroke-opacity=".35" pathLength="360" stroke-dasharray=".7 5.3"/>
      <circle cx="{CX}" cy="{CY}" r="132" stroke-width="16" stroke-opacity=".75" pathLength="360" stroke-dasharray="1.4 28.6"/>
    </g>
    <circle class="spin r" cx="{CX}" cy="{CY}" r="116" stroke-width="3" stroke-opacity=".85" pathLength="100" stroke-dasharray="18 6 3 6 9 8"/>
    <circle cx="{CX}" cy="{CY}" r="104" stroke-opacity=".25"/>
    <path class="spin s" d="{hexagon}" stroke-width="1.5" stroke-opacity=".5" stroke-dasharray="6 6"/>
  </g>
  <g class="spin f">
    <path d="M{CX} {CY}L{CX + 104} {CY}A104 104 0 0 0 {n(CX + 104 * 0.5)} {n(CY - 104 * 0.866)}Z" fill="url(#sweep)" opacity=".7"/>
    <line x1="{CX}" y1="{CY}" x2="{CX + 104}" y2="{CY}" stroke="currentColor" stroke-width="2"/>
  </g>
  <circle cx="{CX}" cy="{CY}" r="76" fill="#050507" fill-opacity=".75" stroke="currentColor" stroke-opacity=".35"/>
  <circle cx="{CX}" cy="{CY - 10}" r="52" fill="currentColor" opacity=".35" filter="url(#soft)"/>
  <g class="spin m"><circle cx="{CX + 116}" cy="{CY}" r="4.5" fill="#fff" filter="url(#glow)"/></g>
  <g class="spin o"><circle cx="{CX}" cy="{CY - 132}" r="3.5" fill="currentColor" filter="url(#glow)"/></g>
  <g transform="translate({CX} {CY - 10})">{"".join(logos)}</g>
  <g font-family="{MONO}" font-size="13" font-weight="700" fill="currentColor">{"".join(labels)}</g>

  <!-- barras glitch al cambiar de lenguaje -->
  <g>
    <rect class="gbar" style="--a:-30px;--b:24px" x="40" y="128" width="380" height="3" fill="currentColor"/>
    <rect class="gbar" style="--a:40px;--b:-18px" x="300" y="182" width="520" height="6" fill="#00F0FF" fill-opacity=".55"/>
    <rect class="gbar" style="--a:-60px;--b:30px" x="0" y="240" width="700" height="2" fill="#fff" fill-opacity=".6"/>
    <rect class="gbar" style="--a:20px;--b:-40px" x="820" y="296" width="300" height="4" fill="currentColor"/>
    <rect class="gbar" style="--a:-25px;--b:35px" x="600" y="70" width="500" height="2" fill="#FF0055"/>
  </g>

  <!-- ticker -->
  <rect y="352" width="{W}" height="48" fill="#000" fill-opacity=".55"/>
  <rect y="352" width="{W}" height="1.5" fill="currentColor" fill-opacity=".7"/>
  <g class="tick" style="--l:-{L}px;--t:{n(L / 55)}s" font-family="{MONO}" font-size="15" font-weight="700" fill="#E6E6EA" fill-opacity=".9">
    {tick_copy(0)}{tick_copy(L)}
  </g>

  <rect class="flash" width="{W}" height="{H}" fill="currentColor"/>
  <rect width="{W}" height="{H}" fill="url(#lines)"/>
  <rect width="{W}" height="{H}" fill="url(#vig)"/>
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="18" fill="none" stroke="currentColor" stroke-opacity=".45" stroke-width="1.5"/>
<rect class="run" x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="18" fill="none" stroke="currentColor" stroke-width="3" pathLength="1000" stroke-dasharray="70 430" filter="url(#glow)"/>
</svg>
"""
    return svg


# ───────────────────────────── WHOAMI ─────────────────────────────
PHP = """<?php

final class Jamt extends Developer
{
    public string $location = 'Perú 🇵🇪';
    public array $stack = ['Laravel', 'React', 'TypeScript', 'Python', 'Java'];
    public array $focus = ['Sistemas académicos', 'Gestión documental', 'Dashboards'];

    public function motto(): string
    {
        return 'Si existe en papel, se puede automatizar.';
    }
}"""

TS = """type Stack = readonly string[];

export const jamt = {
  location: 'Perú 🇵🇪',
  stack: ['Laravel', 'React', 'TypeScript', 'Python', 'Java'] as Stack,
  focus: ['Sistemas académicos', 'Gestión documental', 'Dashboards'] as Stack,

  motto(): string {
    return 'Si existe en papel, se puede automatizar.';
  },
} satisfies Developer;"""

PY = """from dataclasses import dataclass


@dataclass(frozen=True)
class Jamt(Developer):
    location: str = "Perú 🇵🇪"
    stack: tuple[str, ...] = ("Laravel", "React", "TypeScript", "Python", "Java")
    focus: tuple[str, ...] = ("Sistemas académicos", "Gestión documental", "Dashboards")

    def motto(self) -> str:
        return "Si existe en papel, se puede automatizar.\""""

JAVA = """import java.util.List;

public record Jamt(String location, List<String> stack, List<String> focus) implements Developer {

    public static final Jamt ME = new Jamt(
        "Perú 🇵🇪",
        List.of("Laravel", "React", "TypeScript", "Python", "Java"),
        List.of("Sistemas académicos", "Gestión documental", "Dashboards")
    );

    @Override
    public String motto() { return "Si existe en papel, se puede automatizar."; }
}"""

KW = {
    "php": {"final", "class", "extends", "public", "function", "return", "string", "array", "new", "static", "self"},
    "typescript": {"type", "export", "const", "readonly", "as", "satisfies", "string", "return"},
    "python": {"from", "import", "class", "def", "return", "self", "str", "tuple", "True"},
    "java-devicon": {"import", "public", "record", "implements", "static", "final", "new", "return"},
}
COL = dict(kw="#FF7B72", ty="#FFA657", fn="#D2A8FF", st="#A5D6FF", nu="#79C0FF", va="#79C0FF",
           de="#D2A8FF", op="#8B949E", tx="#E6EDF3", pr="#79C0FF")
TOKRE = re.compile(r"""(?P<st>"[^"]*"|'[^']*')|(?P<va>\$\w+)|(?P<de>@\w+)|(?P<id>[A-Za-z_]\w*)|(?P<nu>\d+)|(?P<ws>\s+)|(?P<op>.)""")


def highlight(line, lang):
    if line.strip() == "<?php":
        return f'<tspan fill="{COL["kw"]}">{esc(line.strip())}</tspan>'
    out = []
    for m in TOKRE.finditer(line):
        kind, s = m.lastgroup, m.group()
        if kind == "ws":
            out.append(s)
            continue
        if kind == "id":
            rest = line[m.end():].lstrip()
            if s in KW[lang]:
                kind = "kw"
            elif s[0].isupper():
                kind = "ty"
            elif rest.startswith("("):
                kind = "fn"
            elif rest.startswith(":") and lang in ("typescript", "python"):
                kind = "pr"
            else:
                kind = "tx"
        out.append(f'<tspan fill="{COL[kind]}">{esc(s)}</tspan>')
    return "".join(out)


def whoami():
    W = 1200
    FILES = [
        ("php", "Jamt.php", "#9AA2FF", "php Jamt.php", PHP, "PHP"),
        ("typescript", "jamt.ts", "#3B82F6", "npx tsx jamt.ts", TS, "TypeScript"),
        ("python", "jamt.py", "#FFD43B", "python3 jamt.py", PY, "Python"),
        ("java-devicon", "Jamt.java", "#F89820", "java Jamt.java", JAVA, "Java"),
    ]
    N = len(FILES)
    SLOT = 6.0
    T = N * SLOT
    P = 100 / N
    LH, CW = 26, 9.6
    Y0 = 124
    CODE_X = 78
    maxl = max(len(f[4].splitlines()) for f in FILES)
    H = Y0 + (maxl - 1) * LH + 26 + 34

    def dly(i, extra=0.0):
        return f"-{n(T - i * SLOT - extra)}s"

    css = f"""
.root{{color:{FILES[0][2]};animation:accent {n(T)}s linear infinite}}
{accent_keyframes([f[2] for f in FILES], P)}
.vis{{opacity:0;animation:vis {n(T)}s linear infinite;animation-delay:var(--d)}}
.vis.first{{opacity:1}}
@keyframes vis{{0%{{opacity:0}}0.5%{{opacity:1}}{n(P - 0.5)}%{{opacity:1}}{n(P)}%{{opacity:0}}100%{{opacity:0}}}}
.ln{{animation:ln {n(T)}s infinite}}
@keyframes ln{{0%{{clip-path:inset(0 100% 0 0)}}1.6%{{clip-path:inset(0 0 0 0)}}{n(P - .5)}%{{clip-path:inset(0 0 0 0)}}{n(P - .4)}%{{clip-path:inset(0 100% 0 0)}}100%{{clip-path:inset(0 100% 0 0)}}}}
.num{{animation:num {n(T)}s steps(1) infinite}}
@keyframes num{{0%{{opacity:1}}{n(P - .4)}%{{opacity:0}}100%{{opacity:0}}}}
.pop{{transform-origin:0 0;animation:pop {n(T)}s cubic-bezier(.2,.8,.2,1) infinite;animation-delay:var(--d)}}
@keyframes pop{{0%{{transform:scale(.4) rotate(-40deg)}}2%{{transform:scale(1.06) rotate(3deg)}}3%{{transform:scale(1) rotate(0deg)}}100%{{transform:scale(1) rotate(0deg)}}}}
.blink{{animation:blink 1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
"""

    tabs, overlays, slots, runs, status = [], [], [], [], []
    TW = 158
    for i, (k, fname, color, run, code, lang_name) in enumerate(FILES):
        first = " first" if i == 0 else ""
        tx = 14 + i * (TW + 4)
        tabs.append(f'<rect x="{tx}" y="50" width="{TW}" height="36" rx="8" fill="#12161d"/>'
                    f'<circle cx="{tx + 18}" cy="68" r="4.5" fill="{color}"/>'
                    f'<text x="{tx + 32}" y="73" fill="#7d8590">{esc(fname)}</text>')
        overlays.append(f'<g class="vis{first}" style="--d:{dly(i)}">'
                        f'<rect x="{tx}" y="50" width="{TW}" height="36" rx="8" fill="#1b2130"/>'
                        f'<rect x="{tx + 8}" y="50" width="{TW - 16}" height="2.5" rx="1.25" fill="currentColor"/>'
                        f'<circle cx="{tx + 18}" cy="68" r="4.5" fill="{color}"/>'
                        f'<text x="{tx + 32}" y="73" fill="#ffffff">{esc(fname)}</text>'
                        f'<text x="{tx + TW - 16}" y="73" fill="#7d8590" text-anchor="middle">×</text></g>')
        runs.append(f'<g class="vis{first}" style="--d:{dly(i)}"><text x="{W - 20}" y="28" text-anchor="end">'
                    f'<tspan fill="currentColor">❯</tspan> {esc(run)}</text></g>')
        status.append(f'<g class="vis{first}" style="--d:{dly(i)}"><text x="{W - 16}" y="{H - 11}" text-anchor="end">'
                      f'UTF-8   LF   {esc(lang_name)}</text></g>')

        lines = code.splitlines()
        body = []
        for j, line in enumerate(lines):
            y = Y0 + j * LH
            d = dly(i, 0.35 + j * 0.11)
            body.append(f'<text class="num" style="animation-delay:{d}" x="54" y="{y}" text-anchor="end" fill="#3d444d">{j + 1}</text>')
            if not line.strip():
                continue
            indent = len(line) - len(line.lstrip(" "))
            stripped = line.strip()
            tl = "" if any(ord(ch) > 0xFFFF for ch in stripped) else f' textLength="{n(len(stripped) * CW)}"'
            body.append(f'<text class="ln" style="animation-delay:{d};animation-timing-function:steps({len(stripped)})" '
                        f'x="{n(CODE_X + indent * CW)}" y="{y}"{tl}>{highlight(stripped, k)}</text>')
        last = lines[-1]
        cx = CODE_X + len(last) * CW + 3
        cy = Y0 + (len(lines) - 1) * LH
        body.append(f'<g class="num" style="animation-delay:{dly(i, 0.35 + len(lines) * 0.11)}">'
                    f'<rect class="blink" x="{n(cx)}" y="{cy - 17}" width="10" height="21" fill="currentColor"/></g>')
        slots.append(
            f'<g class="vis{first}" style="--d:{dly(i)}">'
            f'<g transform="translate(1048 {Y0 + 150})" opacity=".09"><g class="pop">{logo(k, 210, "wl-", "fill=\"currentColor\"")}</g></g>'
            f'{"".join(body)}</g>')

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" class="root" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="whoami de Jamt Mendoza escrito en PHP, TypeScript, Python y Java">
<!-- Generado con scripts/build_svgs.py · Logos: Simple Icons (CC0) · Java: Devicon (MIT) -->\n<title>whoami — PHP · TypeScript · Python · Java</title>
<style>{css}</style>
<defs>
  {logo_defs([f[0] for f in FILES], "wl-")}
  <clipPath id="win"><rect width="{W}" height="{H}" rx="14"/></clipPath>
  <radialGradient id="g1" cx=".88" cy=".55" r=".45"><stop offset="0" stop-color="currentColor" stop-opacity=".16"/><stop offset="1" stop-color="currentColor" stop-opacity="0"/></radialGradient>
</defs>
<g clip-path="url(#win)">
  <rect width="{W}" height="{H}" fill="#0b0d12"/>
  <rect width="{W}" height="{H}" fill="url(#g1)"/>
  <rect width="{W}" height="46" fill="#0f1218"/>
  <circle cx="24" cy="23" r="6" fill="#ff5f57"/><circle cx="46" cy="23" r="6" fill="#febc2e"/><circle cx="68" cy="23" r="6" fill="#28c840"/>
  <g font-family="{MONO}" font-size="13" font-weight="600" fill="#7d8590">
    <text x="92" y="28">jamt@peru: ~/whoami</text>
    {"".join(runs)}
  </g>
  <rect y="46" width="{W}" height="44" fill="#0d1016"/>
  <g font-family="{MONO}" font-size="13" font-weight="600">{"".join(tabs)}{"".join(overlays)}</g>
  <rect y="90" width="{W}" height="1" fill="#fff" fill-opacity=".06"/>
  <rect x="64" y="91" width="1" height="{H - 91 - 30}" fill="#fff" fill-opacity=".05"/>
  <g font-family="{MONO}" font-size="16" style="white-space:pre" xml:space="preserve">{"".join(slots)}</g>
  <rect y="{H - 30}" width="{W}" height="30" fill="currentColor"/>
  <g font-family="{MONO}" font-size="12" font-weight="800" fill="#0b0d12" style="white-space:pre" xml:space="preserve">
    <text x="16" y="{H - 11}">● NORMAL   git:main   ✓ 0 errores   ✓ 0 warnings</text>
    {"".join(status)}
  </g>
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="14" fill="none" stroke="currentColor" stroke-opacity=".5" stroke-width="1.5"/>
</svg>
"""
    return svg


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "banner.svg").write_text(banner())
    (OUT / "whoami.svg").write_text(whoami())
    for f in ("banner.svg", "whoami.svg"):
        print(f, (OUT / f).stat().st_size, "bytes")
