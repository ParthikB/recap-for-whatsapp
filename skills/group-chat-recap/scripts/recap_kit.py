"""Drawing and page kit for the recap. Everything is flat SVG with thick outlines.
Import it from a build script:  sys.path.insert(0, "<skill folder>/scripts"); from recap_kit import *
See references/design.md for the page system and references/page-guide.md for what goes on each page.
"""
import glob, html, os, sys
PINK, YELLOW, GREEN, SKY, PALE, WHITE, DARK = '#D81E5B', '#FFC531', '#0E7C4A', '#9BD8F2', '#FFE1E8', '#FFFFFF', '#3A0A22'
HERE = os.path.dirname(os.path.abspath(__file__)); FONTS = os.path.join(HERE, '..', 'assets', 'fonts')
STROKE = f'stroke="{DARK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"'
# Body colours that stay readable on every page colour. No skin tones, so nobody is drawn by looks.
BODY_COLOURS = ['#FF9F45', '#7CCB6B', '#F6D27A', '#C7A6F2', '#5FCAD0', '#F48FB1', '#B8D94E', '#FF7E67', '#8FB4FF', '#D8C3A5']
# Placeholder body. Invent a shape from the group's name instead: a path in a 200 x 200 box that
# keeps clear space for a face around (102, 112) and has its base near y=184, where the legs start.
PLAIN_BODY = '<path d="M102 16 C160 14 184 58 182 104 C180 156 150 185 102 185 C54 185 24 156 22 104 C20 58 44 14 102 16Z" fill="{fill}"/>'
FACES = {
    'focused': '<circle cx="76" cy="98" r="15" fill="#fff"/><circle cx="128" cy="98" r="15" fill="#fff"/><circle cx="81" cy="103" r="7" fill="{D}" stroke="none"/><circle cx="133" cy="103" r="7" fill="{D}" stroke="none"/><path d="M58 73 Q74 62 92 72M114 80 L146 74" fill="none"/><path d="M88 139 Q104 146 122 134" fill="none"/>',
    'laughing': '<path d="M58 103 Q73 82 88 103M116 103 Q131 82 146 103" fill="none"/><path d="M72 122 Q102 128 134 122 Q130 162 102 162 Q76 162 72 122Z" fill="{D}"/><path d="M86 152 Q102 140 119 152 Q112 160 102 160 Q92 160 86 152Z" fill="#D81E5B" stroke="none"/>',
    'surprised': '<circle cx="74" cy="98" r="19" fill="#fff"/><circle cx="130" cy="98" r="19" fill="#fff"/><circle cx="82" cy="96" r="8" fill="{D}" stroke="none"/><circle cx="138" cy="96" r="8" fill="{D}" stroke="none"/><path d="M56 68 Q72 56 88 66M116 66 Q132 56 148 68" fill="none"/><ellipse cx="103" cy="143" rx="11" ry="13" fill="{D}"/>',
    'winking': '<circle cx="76" cy="98" r="9" fill="{D}" stroke="none"/><path d="M116 100 Q130 88 146 100" fill="none"/><path d="M64 122 Q102 164 142 122 Q102 134 64 122Z" fill="#fff"/><ellipse cx="50" cy="120" rx="11" ry="8" fill="#D81E5B" stroke="none"/><ellipse cx="156" cy="120" rx="11" ry="8" fill="#D81E5B" stroke="none"/>',
    'cool': '<path d="M58 96 H92 Q90 115 75 115 Q60 115 58 96Z" fill="#fff"/><path d="M114 96 H148 Q146 115 131 115 Q116 115 114 96Z" fill="#fff"/><path d="M70 98 h12 v7 a6 6 0 0 1 -12 0Z M126 98 h12 v7 a6 6 0 0 1 -12 0Z" fill="{D}" stroke="none"/><path d="M54 95 H96M110 95 H152" fill="none"/><path d="M84 141 Q108 148 129 131" fill="none"/>',
    'smiling': '<circle cx="76" cy="98" r="9" fill="{D}" stroke="none"/><circle cx="128" cy="98" r="9" fill="{D}" stroke="none"/><path d="M74 128 Q102 156 130 128" fill="none"/>',
    'sleepy': '<path d="M58 98 Q74 112 90 98M114 98 Q130 112 146 98" fill="none"/><ellipse cx="102" cy="140" rx="9" ry="7" fill="{D}"/><path d="M124 60 h14 l-14 16 h14" fill="none" stroke-width="5"/>',
    'glasses': '<circle cx="74" cy="100" r="21" fill="#fff"/><circle cx="130" cy="100" r="21" fill="#fff"/><path d="M95 98 Q102 92 109 98" fill="none"/><circle cx="76" cy="101" r="7" fill="{D}" stroke="none"/><circle cx="128" cy="101" r="7" fill="{D}" stroke="none"/><path d="M84 142 Q102 154 120 142" fill="none"/>',
    'cheeky': '<circle cx="76" cy="98" r="9" fill="{D}" stroke="none"/><circle cx="128" cy="98" r="9" fill="{D}" stroke="none"/><path d="M96 134 V146 Q108 162 120 146 V132Z" fill="#D81E5B"/><path d="M72 128 Q102 146 132 126" fill="none"/>',
    'proud': '<path d="M58 102 Q74 88 90 102M114 102 Q130 88 146 102M60 78 L88 74M116 74 L144 78" fill="none"/><path d="M80 134 Q102 150 126 134" fill="none"/>',
}
PROPS = {
    'clipboard': '<g transform="rotate(8 222 142)"><rect x="190" y="96" width="66" height="88" rx="7" fill="#fff"/><rect x="209" y="86" width="28" height="18" rx="5" fill="#D81E5B"/><path d="M204 122 v18 M213 122 v18 M222 122 v18 M231 122 v18 M200 137 L236 125 M204 154 v18 M213 154 v18" fill="none" stroke-width="5"/></g>',
    'trekking_pole': '<path d="M222 70 L238 238" fill="none" stroke-width="13"/><path d="M222 70 L238 238" fill="none" stroke="#FFC531" stroke-width="4"/><rect x="211" y="54" width="22" height="42" rx="9" fill="#D81E5B" transform="rotate(-5 222 75)"/><path d="M224 220 L249 217" fill="none"/>',
    'sandwich': '<path d="M186 162 L222 98 L262 156Z" fill="#fff"/><path d="M186 162 L262 156 L262 168 Q254 178 246 168 Q238 180 230 170 Q221 182 212 172 Q202 183 188 174Z" fill="#7CCB6B"/><path d="M187 178 L262 172 L262 188 L188 194Z" fill="#E9A15B"/>',
    'suitcase': '<path d="M206 150 v-18 q0 -8 8 -8 h22 q8 0 8 8 v18" fill="none"/><rect x="186" y="150" width="78" height="66" rx="9" fill="#FFC531"/><path d="M204 150 v66 M246 150 v66" fill="none"/><rect x="214" y="172" width="22" height="18" rx="3" fill="#D81E5B"/>',
    'poker_chips': '<g><path d="M192 160 v16 a34 12 0 0 0 68 0 v-16Z" fill="#D81E5B"/><ellipse cx="226" cy="160" rx="34" ry="12" fill="#D81E5B"/></g><g><path d="M192 143 v16 a34 12 0 0 0 68 0 v-16Z" fill="#fff"/><ellipse cx="226" cy="143" rx="34" ry="12" fill="#fff"/></g><g><path d="M192 126 v16 a34 12 0 0 0 68 0 v-16Z" fill="#FFC531"/><ellipse cx="226" cy="126" rx="34" ry="12" fill="#FFC531"/></g><g><path d="M192 109 v16 a34 12 0 0 0 68 0 v-16Z" fill="#D81E5B"/><ellipse cx="226" cy="109" rx="34" ry="12" fill="#D81E5B"/></g><ellipse cx="226" cy="109" rx="17" ry="5" fill="#fff" stroke-width="4"/>',
    'mug': '<path d="M238 126 q21 0 19 19 q-2 17 -21 15" fill="none"/><path d="M190 112 h50 v58 q0 10 -10 10 h-30 q-10 0 -10 -10Z" fill="#fff"/><path d="M204 100 q-6 -8 0 -16 M220 100 q-6 -8 0 -16" fill="none" stroke-width="5"/>',
    'camera': '<path d="M208 118 l7 -14 h22 l7 14Z" fill="#fff"/><rect x="188" y="118" width="74" height="54" rx="9" fill="#D81E5B"/><circle cx="225" cy="145" r="18" fill="#fff"/><circle cx="225" cy="145" r="7" fill="{D}" stroke="none"/>',
    'phone': '<rect x="198" y="92" width="48" height="86" rx="9" fill="{D}"/><rect x="205" y="102" width="34" height="58" rx="2" fill="#9BD8F2" stroke="none"/><circle cx="222" cy="170" r="3" fill="#fff" stroke="none"/>',
    'book': '<path d="M186 112 Q206 102 225 114 Q244 102 264 112 V172 Q244 162 225 174 Q206 162 186 172Z" fill="#fff"/><path d="M225 114 V174 M198 126 l15 1 M198 140 l15 1 M237 127 l15 -1 M237 141 l15 -1" fill="none" stroke-width="5"/>',
    'ball': '<circle cx="226" cy="150" r="33" fill="#FFC531"/><path d="M194 144 Q226 162 258 144 M226 117 Q212 150 226 183" fill="none" stroke-width="5"/>',
}
HANDS = {'clipboard': (196, 150), 'trekking_pole': (226, 112), 'sandwich': (196, 176), 'suitcase': (224, 126), 'poker_chips': (198, 176), 'mug': (196, 150), 'camera': (192, 160), 'phone': (202, 150), 'book': (190, 160), 'ball': (196, 164)}
ANIMALS = {
    'owl': '<path d="M20 196 H200" stroke-width="12"/><path d="M60 58 L52 22 L86 40 Q110 32 134 40 L168 22 L160 58 Q182 100 168 146 Q154 188 110 188 Q66 188 52 146 Q38 100 60 58Z" fill="#B9794A"/><path d="M80 116 Q110 100 140 116 Q150 176 110 180 Q70 176 80 116Z" fill="#F6D27A"/><path d="M96 134 q7 9 14 0 q7 9 14 0 M96 154 q7 9 14 0 q7 9 14 0" fill="none" stroke-width="5"/><path d="M52 100 Q30 130 56 168 Q70 140 62 108Z M168 100 Q190 130 164 168 Q150 140 158 108Z" fill="#8F5631"/><circle cx="84" cy="76" r="25" fill="#fff"/><circle cx="136" cy="76" r="25" fill="#fff"/><circle cx="84" cy="78" r="11" fill="{D}"/><circle cx="136" cy="78" r="11" fill="{D}"/><path d="M101 92 L119 92 L110 110Z" fill="#FFC531"/><path d="M90 188 v12 M100 188 v12 M120 188 v12 M130 188 v12" stroke="#FFC531" stroke-width="6"/>',
    'mountain_goat': '<path d="M8 212 L52 160 L80 176 L112 150 L150 180 L172 162 L212 212Z" fill="#8A8FA8"/><path d="M52 160 L38 177 L54 172 L64 180 L74 173Z" fill="#fff" stroke-width="5"/><path d="M72 150 Q64 112 82 94 H138 Q156 112 148 150 L144 176 H128 L124 156 H96 L92 176 H76Z" fill="#fff"/><path d="M88 52 Q66 4 26 22 Q14 34 24 50 Q50 34 70 68Z M132 52 Q154 4 194 22 Q206 34 196 50 Q170 34 150 68Z" fill="#C9A27A"/><path d="M58 31 L64 45 M41 22 L42 37 M162 31 L156 45 M179 22 L178 37" fill="none" stroke-width="5"/><path d="M76 72 Q50 66 42 80 Q56 94 78 86Z M144 72 Q170 66 178 80 Q164 94 142 86Z" fill="#FFE1E8"/><path d="M76 60 Q92 42 110 48 Q128 42 144 60 Q148 92 130 116 Q110 130 90 116 Q72 92 76 60Z" fill="#fff"/><path d="M98 122 Q110 154 122 122Z" fill="#fff"/><circle cx="93" cy="78" r="6" fill="{D}" stroke="none"/><circle cx="127" cy="78" r="6" fill="{D}" stroke="none"/><path d="M102 102 L118 102 L110 109Z" fill="{D}" stroke-width="4"/>',
    'meerkat': '<ellipse cx="110" cy="204" rx="86" ry="13" fill="#E9A15B"/><path d="M142 178 Q190 186 182 128" fill="none" stroke-width="17"/><path d="M142 178 Q190 186 182 128" fill="none" stroke="#D9A46A" stroke-width="6"/><path d="M80 92 Q62 140 70 198 H150 Q158 140 140 92Z" fill="#D9A46A"/><path d="M92 104 Q82 150 90 196 H130 Q138 150 128 104Z" fill="#FFF0D6"/><path d="M78 116 Q84 142 106 138 M142 116 Q136 142 114 138" fill="none"/><path d="M72 56 a11 13 0 1 0 -2 20Z M148 56 a11 13 0 1 1 2 20Z" fill="{D}"/><path d="M68 62 Q72 18 110 18 Q148 18 152 62 Q150 92 128 100 L110 112 L92 100 Q70 92 68 62Z" fill="#D9A46A"/><ellipse cx="90" cy="60" rx="15" ry="18" fill="{D}" stroke="none" transform="rotate(18 90 60)"/><ellipse cx="130" cy="60" rx="15" ry="18" fill="{D}" stroke="none" transform="rotate(-18 130 60)"/><circle cx="92" cy="58" r="8" fill="#fff" stroke="none"/><circle cx="132" cy="58" r="8" fill="#fff" stroke="none"/><circle cx="95" cy="57" r="4" fill="{D}" stroke="none"/><circle cx="135" cy="57" r="4" fill="{D}" stroke="none"/><path d="M101 86 L119 86 L110 95Z" fill="{D}" stroke-width="4"/><path d="M84 196 v8 M100 196 v8 M120 196 v8 M136 196 v8" stroke-width="6"/>',
    'homing_pigeon': '<path d="M150 128 L212 112 L206 134 L214 150 L150 158Z" fill="#6C7A9C"/><path d="M58 74 Q56 34 90 34 Q122 36 122 76 Q170 84 172 132 Q160 176 112 176 Q62 172 58 118Z" fill="#A9B7D6"/><path d="M60 92 Q90 108 122 80" fill="none" stroke="#0E7C4A" stroke-width="9"/><path d="M92 112 Q140 94 168 128 Q154 160 118 156 Q92 146 92 112Z" fill="#6C7A9C"/><path d="M112 132 Q130 138 146 126 M118 146 Q130 148 142 142" fill="none" stroke-width="5"/><circle cx="86" cy="62" r="11" fill="#fff"/><circle cx="83" cy="62" r="5" fill="{D}" stroke="none"/><path d="M59 62 L30 74 L60 82Z" fill="#FFC531"/><path d="M34 78 L34 104" fill="none" stroke-width="5"/><rect x="6" y="104" width="58" height="40" rx="4" fill="#fff"/><path d="M8 108 L35 128 L62 108" fill="none" stroke-width="5"/><path d="M102 176 v24 h-14 M126 174 v26 h-14" fill="none" stroke="#D81E5B" stroke-width="7"/>',
    'crocodile': '<path d="M216 92 Q206 132 176 134 L160 100 L150 116 L138 92 L126 112 L114 86 Q104 64 84 72 Q74 76 74 92 L24 104 Q8 110 10 124 L12 132 H78 Q90 172 140 170 Q204 166 216 92Z" fill="#4FA46A"/><path d="M12 132 H78 L74 146 Q40 156 18 146 Q10 142 12 132Z" fill="#8FD1A0"/><path d="M24 132 l6 11 l6 -11Z M42 132 l6 11 l6 -11Z M60 132 l6 11 l6 -11Z" fill="#fff" stroke-width="4"/><path d="M80 90 H108 Q106 106 94 106 Q82 106 80 90Z" fill="#fff" stroke-width="5"/><path d="M91 92 h7 v7 h-7Z" fill="{D}" stroke="none"/><circle cx="22" cy="113" r="3.5" fill="{D}" stroke="none"/><path d="M4 158 Q22 146 40 158 T76 158 T112 158 T148 158 T184 158 T216 158 V200 H4Z" fill="#9BD8F2"/>',
}

def _ink(s): return s.replace('{D}', DARK)

class Cast:
    """body: SVG string with {fill} where the member's colour goes. members: name -> dict(face=, prop=, colour=)."""
    def __init__(self, members, body=PLAIN_BODY):
        self.body, self.m = body, {}
        for i, (n, d) in enumerate(members.items()):
            self.m[n] = dict(face=d['face'], prop=d['prop'], colour=d.get('colour') or BODY_COLOURS[i % len(BODY_COLOURS)])
        for key in ('face', 'prop'):
            used = [d[key] for d in self.m.values()]
            if len(set(used)) < len(used): print(f'warning: two members share a {key}', file=sys.stderr)
    def colour(self, n): return self.m[n]['colour']
    def _head(self, n):
        f = self.m[n]['face']; return self.body.replace('{fill}', self.colour(n)) + _ink(FACES.get(f, f))
    def head(self, n, size): return f'<svg class="hd" width="{size}" height="{size}" viewBox="6 0 192 194"><g {STROKE}>{self._head(n)}</g></svg>'
    def full(self, n, height):
        p = self.m[n]['prop']; hx, hy = HANDS.get(p, (198, 156))
        limbs = '<path d="M78 180 v44 h-16 M126 180 v44 h16 M28 134 Q4 150 14 172" fill="none"/>'
        arm = f'<path d="M172 132 Q{(172 + hx) // 2} {max(hy, 132) + 14} {hx} {hy}" fill="none"/><circle cx="{hx}" cy="{hy}" r="6" fill="{self.colour(n)}"/>'
        return f'<svg class="fu" height="{height}" width="{height * 272 / 246:.0f}" viewBox="-4 -2 272 246"><g {STROKE}>{limbs}{self._head(n)}{_ink(PROPS.get(p, p))}{arm}</g></svg>'

def animal(name, size): return f'<svg width="{size}" height="{size}" viewBox="0 0 220 220"><g {STROKE}>{_ink(ANIMALS.get(name, name))}</g></svg>'

def month_chart(values, highlight=(), height=250):
    """12 monthly counts; highlight holds month numbers (1-12) to colour."""
    top = max(values) or 1; out = ''
    for i, v in enumerate(values):
        h = height * v / top; x = 8 + i * 40
        out += (f'<rect x="{x}" y="{28 + height - h:.1f}" width="32" height="{h:.1f}" fill="{PINK if i + 1 in highlight else WHITE}" stroke="{DARK}" stroke-width="3.5"/>'
                f'<text x="{x + 16}" y="{20 + height - h:.1f}" text-anchor="middle" font-size="15" font-weight="700" fill="{DARK}">{v:,}</text>'
                f'<text x="{x + 16}" y="{height + 50}" text-anchor="middle" font-size="16" font-weight="600" fill="{DARK}">{"Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()[i]}</text>')
    return f'<svg width="484" height="{height + 58}" viewBox="0 0 484 {height + 58}">{out}</svg>'

def reply_map(cast, pairs, star=None, height=484):
    """pairs: [[a, b, count], ...] from stats.json. Lines touching `star` are pink and labelled."""
    import math
    names = list(cast.m); k = len(names)
    if k > 7:   # keep big groups readable: the strongest pairs, plus everyone's own strongest. Say so on the page.
        ranked = sorted(pairs, key=lambda q: -q[2])
        keep = ranked[:2 * k] + [next((q for q in ranked if n in q[:2]), None) for n in names]
        pairs = [q for i, q in enumerate(keep) if q and q not in keep[:i]]
    if star in names: names.remove(star); names.insert(0, star)
    size = 104 if k <= 6 else 84 if k <= 8 else 68; f = 18 if k <= 8 else 15
    cx, cy, rx, ry = 242, height / 2 - 12, 242 - max(size / 2, 46) - 2, height / 2 - size / 2 - 22
    order = [names[0]] + [names[i] for i in range(1, k, 2)] + [names[i] for i in range(2, k, 2)][::-1]
    pos = {n: (cx + rx * math.sin(2 * math.pi * i / k), cy - ry * math.cos(2 * math.pi * i / k)) for i, n in enumerate(order)}
    counts = [c for *_, c in pairs]; lo, hi = min(counts), max(counts); lines = labels = people = ''
    for a, b, c in sorted(pairs, key=lambda p: star in p[:2]):
        (x1, y1), (x2, y2) = pos[a], pos[b]; w = 4 + 20 * (c - lo) / ((hi - lo) or 1); mine = star in (a, b)
        lines += f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}" stroke="{PINK if mine else DARK}" stroke-width="{w:.1f}" stroke-linecap="round"/>'
        if mine and k <= 6:
            o = b if a == star else a; x, y = [pos[star][j] + (pos[o][j] - pos[star][j]) * .47 for j in (0, 1)]
            labels += f'<rect x="{x - 29:.0f}" y="{y - 15:.0f}" width="58" height="29" rx="14" fill="#fff" stroke="{DARK}" stroke-width="3.5"/><text x="{x:.0f}" y="{y + 6:.0f}" text-anchor="middle" font-size="17" font-weight="700" fill="{DARK}">{c:,}</text>'
    for n, (x, y) in pos.items():
        s = size / 190; w = max(64, 11 * len(n) + 22) * f / 18
        people += f'<g transform="translate({x - 102 * s:.1f},{y - 98 * s:.1f}) scale({s:.3f})"><g {STROKE}>{cast._head(n)}</g></g>'
        people += f'<rect x="{x - w / 2:.0f}" y="{y + size * .43:.0f}" width="{w:.0f}" height="{f + 11}" rx="8" fill="{DARK}"/><text x="{x:.0f}" y="{y + size * .43 + f + 3:.0f}" text-anchor="middle" font-size="{f}" font-weight="700" fill="#fff">{html.escape(n)}</text>'
    return f'<svg width="484" height="{height}" viewBox="0 0 484 {height}"><g fill="none">{lines}</g>{labels}{people}</svg>'

def flag(colour): return f'<svg class="flag" width="20" height="22" viewBox="0 0 20 22"><path d="M3 2V21M3 3H18L13 8L18 13H3" fill="{colour}" stroke="{DARK}" stroke-width="2.6" stroke-linejoin="round"/></svg>'

class Recap:
    def __init__(self, title): self.title, self.pages = title, []
    def page(self, background, body, cls=''):
        ink = WHITE if background in (PINK, GREEN, DARK) else DARK
        self.pages.append(f'<section class="pg {cls} {"dark" if background == DARK else ""}" style="background:{background};color:{ink}">{body}</section>')
    def member_page(self, cast, name, role, animal_name, animal_art, why, stats, fact, quote, when, background):
        """stats: three (number, label) pairs. animal_art: a key of ANIMALS or your own SVG in a 220 x 220 box."""
        st = ''.join(f'<div><span class="sk">{a}</span><p>{b}</p></div>' for a, b in stats)
        size = 72 if len(name) < 10 else 72 * 9 / len(name)
        self.page(background, f'''<div><div class="sk" style="font-size:{size:.0f}px;line-height:.95">{name}</div><div class="role">{role}</div></div>
<div class="mrow">{cast.full(name, 236)}<div class="ani">{animal(animal_art, 142)}</div></div>
<p style="font-size:19px"><b>Soul animal: {animal_name}.</b> {why}</p><div class="st">{st}</div>
<div class="box ink"><b class="lb">Bet you didn’t know</b><p>{fact}</p></div>
<div class="mq"><div class="qt">“{quote}”</div><p>{when}</p></div>''', 'mem')
    def html(self):
        css = open(os.path.join(HERE, '..', 'assets', 'recap.css'), encoding='utf-8').read(); face = ''
        ranges = {'latin': 'U+0000-00FF,U+2000-206F,U+20B9,U+2122', 'latin-ext': 'U+0100-02BA,U+1E00-1E9F,U+20A0-20C0', 'devanagari': 'U+0900-097F,U+200C-200D,U+A8E0-A8FF'}
        for f in sorted(glob.glob(os.path.join(FONTS, '*.woff2'))):
            family, rest = os.path.basename(f).split('-', 1); sub, weight, _ = rest.rsplit('-', 2)
            face += f"@font-face{{font-family:{family.title()};font-weight:{weight};src:url('file://{os.path.abspath(f)}') format('woff2');unicode-range:{ranges[sub]}}}"
        return f'<!doctype html><meta charset="utf-8"><title>{html.escape(self.title)}</title><style>{face}{css}</style>' + ''.join(self.pages)
    def save(self, folder, name):
        """Writes NAME.html, NAME.pdf and one PNG per page into folder; prints layout problems."""
        from playwright.sync_api import sync_playwright
        os.makedirs(folder, exist_ok=True); base = os.path.abspath(os.path.join(folder, name))
        open(base + '.html', 'w', encoding='utf-8').write(self.html())
        local = next((c for c in ('/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser') if os.path.exists(c)), None)
        with sync_playwright() as p:
            # The page is a local file and needs no network, so the browser is kept offline.
            # Without these, Chrome itself contacts Google when it starts.
            flags = ['--disable-background-networking', '--disable-component-update', '--disable-sync',
                     '--no-proxy-server', '--host-resolver-rules=MAP * ~NOTFOUND']
            # Chromium cannot start its sandbox as root, which is how cloud workspaces and containers run.
            if hasattr(os, 'geteuid') and os.geteuid() == 0: flags.append('--no-sandbox')
            b = p.chromium.launch(**({'executable_path': local} if local else {}), args=flags)
            g = b.new_page(viewport={'width': 540, 'height': 900}, device_scale_factor=2, offline=True); g.goto('file://' + base + '.html')
            g.evaluate('document.fonts.ready'); g.wait_for_timeout(400)
            print(g.evaluate(CHECK) or 'layout: nothing cut off, overlapping or below 15 px')
            for i, s in enumerate(g.query_selector_all('.pg'), 1): s.screenshot(path=f'{base}-{i:02d}.png')
            g.pdf(path=base + '.pdf', prefer_css_page_size=True, print_background=True); b.close()
        print(base + '.pdf')

CHECK = """() => { const out = [];
document.querySelectorAll('.pg').forEach((s, i) => { const r = s.getBoundingClientRect(), n = 'page ' + (i + 1) + ': ';
  if (s.scrollHeight > 901) out.push(n + 'content is ' + (s.scrollHeight - 900) + ' px too tall');
  s.querySelectorAll('h1,h2,h3,p,li,b,span,.box,.sk,.qt,.ani,.pln').forEach(e => { const q = e.getBoundingClientRect();
    if (q.right > r.right - 12 || q.left < r.left + 8 || q.bottom > r.bottom - 12) out.push(n + 'runs off the page: ' + e.textContent.slice(0, 40));
    if (e.childNodes.length && [...e.childNodes].some(c => c.nodeType == 3 && c.textContent.trim()) && parseFloat(getComputedStyle(e).fontSize) < 15) out.push(n + 'text too small: ' + e.textContent.slice(0, 40)); });
  const k = [...s.children].filter(e => getComputedStyle(e).position != 'absolute').map(e => e.getBoundingClientRect());
  for (let j = 1; j < k.length; j++) { const gap = k[j].top - k[j - 1].bottom; if (gap < -1) out.push(n + 'blocks ' + j + ' and ' + (j + 1) + ' overlap'); if (gap > 110) out.push(n + 'empty gap of ' + Math.round(gap) + ' px after block ' + j); } });
return [...new Set(out)].join('\\n'); }"""
