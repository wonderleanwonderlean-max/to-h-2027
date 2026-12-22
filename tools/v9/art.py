"""V9 插画：花瓣狮子、花束、签卡小图。全部是手写 SVG，没有外部素材。"""
import math

PETAL = 'M0 0C-12-9-14-26-4-33Q0-36 4-33C14-26 12-9 0 0Z'

def ring(n, r0, scale, fill, off=0.0, extra=''):
    return ''.join(f'<path d="{PETAL}" transform="rotate({off + k * 360 / n:.1f}) translate(0 {-r0}) scale({scale})" fill="{fill}"{extra}/>' for k in range(n))

DEFS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<linearGradient id="lpA" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#e0708f"/><stop offset=".6" stop-color="#f7a5b6"/><stop offset="1" stop-color="#ffd9dc"/></linearGradient>
<linearGradient id="lpB" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#f08ca3"/><stop offset="1" stop-color="#ffe9e4"/></linearGradient>
<linearGradient id="lpC" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#e3a04f"/><stop offset="1" stop-color="#ffe6b4"/></linearGradient>
<radialGradient id="lFur" cx=".42" cy=".3" r=".8"><stop offset="0" stop-color="#fffaf0"/><stop offset=".7" stop-color="#ffe6c4"/><stop offset="1" stop-color="#f6c795"/></radialGradient>
<linearGradient id="lBody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4bd86"/><stop offset=".45" stop-color="#ffdcae"/><stop offset="1" stop-color="#ffe9cb"/></linearGradient>
</defs></svg>'''

def lion_front():
    return f'''<svg class="lion" viewBox="0 0 120 132" aria-hidden="true">
<g class="lion-tail"><path d="M80 116C100 118 108 104 99 93" fill="none" stroke="#f8cb95" stroke-width="5.5" stroke-linecap="round"/><g transform="translate(99 95) rotate(-14)"><path d="{PETAL}" transform="scale(.5)" fill="url(#lpA)"/><path d="{PETAL}" transform="rotate(38) scale(.42)" fill="url(#lpB)"/><path d="{PETAL}" transform="rotate(-38) scale(.42)" fill="url(#lpB)"/></g></g>
<path d="M44 74C33 90 30 121 45 124H75C90 121 87 90 76 74Z" fill="url(#lBody)"/><path d="M52 90C48 102 49 118 60 118S72 102 68 90Z" fill="#fff6e6" opacity=".75"/>
<ellipse cx="49" cy="122" rx="9.5" ry="6" fill="#fff0d8"/><ellipse cx="71" cy="122" rx="9.5" ry="6" fill="#fff0d8"/><path d="M46.500 121v4M51 121v4M69 121v4M73.500 121v4" stroke="#e9b27c" stroke-width="1" stroke-linecap="round"/>
<g class="lion-head"><g class="lion-mane" transform="translate(60 48)">{ring(11, 13, .98, 'url(#lpA)')}{ring(11, 11, .8, 'url(#lpB)', 16.4)}</g>
<circle cx="42.500" cy="31.500" r="7" fill="#ffdfb6"/><circle cx="42.500" cy="32" r="3.600" fill="#f7a5b6"/><circle cx="77.500" cy="31.500" r="7" fill="#ffdfb6"/><circle cx="77.500" cy="32" r="3.600" fill="#f7a5b6"/>
<ellipse cx="60" cy="49" rx="23" ry="21" fill="url(#lFur)"/>
<g class="lion-eyes" fill="#4b2f45"><ellipse cx="51" cy="48.500" rx="2.900" ry="3.700"/><ellipse cx="69" cy="48.500" rx="2.900" ry="3.700"/><g fill="#fff"><circle cx="52.100" cy="47" r="1.150"/><circle cx="70.100" cy="47" r="1.150"/></g></g>
<g class="lion-happy" fill="none" stroke="#4b2f45" stroke-width="1.800" stroke-linecap="round"><path d="M47.500 50q3.500-4.500 7 0M65.500 50q3.500-4.500 7 0"/></g>
<ellipse cx="45" cy="55.500" rx="4.200" ry="2.600" fill="#ff9fb0" opacity=".65"/><ellipse cx="75" cy="55.500" rx="4.200" ry="2.600" fill="#ff9fb0" opacity=".65"/>
<path d="M57.600 53.200q2.400-1.300 4.800 0q-.5 2.700-2.400 3.200q-1.900-.5-2.400-3.200Z" fill="#c9667f"/><path d="M60 56.400q-.4 3.500-4.200 3M60 56.400q.4 3.500 4.200 3" fill="none" stroke="#8c4a5e" stroke-width="1.300" stroke-linecap="round"/></g></svg>'''

def lion_back(half=False):
    if half:  # “半只狮子”：鬃毛只长了一圈稀疏的小花瓣
        mane = ring(8, 13, .62, 'url(#lpC)')
        cls = 'lion-b half'
    else:
        mane = ring(11, 13, .98, 'url(#lpA)') + ring(11, 9, .8, 'url(#lpB)', 16.4) + ring(9, 3, .56, 'url(#lpA)', 6) + ring(6, 0, .34, 'url(#lpB)', 12)
        cls = 'lion-b'
    tuft = 'url(#lpC)' if half else 'url(#lpA)'
    return f'''<svg class="{cls}" viewBox="0 0 120 132" aria-hidden="true"><g class="lion-tail"><path d="M78 119C98 122 110 110 102 97" fill="none" stroke="#e9b27c" stroke-width="5.500" stroke-linecap="round"/><path d="{PETAL}" transform="translate(102 99) rotate(-12) scale(.5)" fill="{tuft}"/></g>
<path d="M44 74C30 92 28 122 45 125H75C92 122 90 92 76 74Z" fill="url(#lBody)"/><ellipse cx="60" cy="125" rx="20" ry="4" fill="#e9b27c" opacity=".5"/>
<g class="lion-head"><g transform="translate(60 48)">{mane}</g>{'<circle cx="60" cy="48" r="21" fill="#f7cf9c"/><path d="M60 29v9M54 30.500l1 7M66 30.500l-1 7" stroke="#e3a96f" stroke-width="1.600" stroke-linecap="round"/>' if half else ''}<circle cx="43" cy="31" r="6.500" fill="#ffdfb6"/><circle cx="77" cy="31" r="6.500" fill="#ffdfb6"/></g></svg>'''

# ---------------------------------------------------------------- bouquet
def rose(x, y, s):
    big = 'M0 2C-15-1-20-16-11-23Q-5-27 0-23Q5-27 11-23C20-16 15-1 0 2Z'
    out = []
    for n, r, sc, fill, off in ((5, 5, 1.05, 'bqR1', 0), (5, 3, .82, 'bqR2', 36), (4, 1.5, .6, 'bqR3', 12), (3, 0, .42, 'bqR4', 40)):
        out += [f'<path d="{big}" transform="rotate({off + k * 360 / n:.0f}) translate(0 {-r}) scale({sc})" fill="url(#{fill})" stroke="#ffe3e6" stroke-opacity=".55" stroke-width=".7"/>' for k in range(n)]
    out.append('<circle r="4.600" fill="#8f2342"/><path d="M-2.800 0a2.800 2.800 0 1 1 5.600 0a4.300 4.300 0 1 1-8.600 0" fill="none" stroke="#f4a3b4" stroke-width="1" stroke-linecap="round"/>')
    return f'<g transform="translate({x} {y}) scale({s})">' + ''.join(out) + '</g>'

def ranunculus(x, y, s, a, b, c):
    out = []
    for n, r, sc, off in ((9, 15, .62, 0), (8, 11, .52, 20), (7, 7, .42, 5), (5, 3, .32, 30)):
        out += [f'<path d="M0 4C-11 3-14-10-7-15Q0-19 7-15C14-10 11 3 0 4Z" transform="rotate({off + k * 360 / n:.0f}) translate(0 {-r}) scale({sc})" fill="url(#{a})" stroke="{b}" stroke-width=".9"/>' for k in range(n)]
    out.append(f'<circle r="3.200" fill="{c}"/>')
    return f'<g transform="translate({x} {y}) scale({s})">' + ''.join(out) + '</g>'

def tulip(x, y, rot, s):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-11-2C-15-16-11-26-7-31C-3-27 0-22 0-18C0-22 3-27 7-31C11-26 15-16 11-2C7 5-7 5-11-2Z" fill="url(#bqT)"/><path d="M0 4C-8 1-9-18 0-33C9-18 8 1 0 4Z" fill="url(#bqT2)"/></g>'

def daisy(x, y, s):
    return f'<g transform="translate({x} {y}) scale({s})">' + ''.join(f'<ellipse cx="0" cy="-6" rx="2.300" ry="5" transform="rotate({k * 36})" fill="#fffdf8"/>' for k in range(10)) + '<circle r="2.900" fill="#f7c566"/></g>'

def euca(flip):
    leaves = ''.join(f'<ellipse cx="{(-1) ** k * 6.5}" cy="{-k * 9.5}" rx="6" ry="5" transform="rotate({(-1) ** k * 24} 0 {-k * 9.5})" fill="{"#a8c3b1" if k % 2 else "#8fb0a0"}"/>' for k in range(1, 7))
    t = 'translate(66 132) rotate(-30)' if not flip else 'translate(154 132) rotate(30)'
    return f'<g transform="{t}"><path d="M0 4Q2-30 0-66" stroke="#7f9f8f" stroke-width="1.300" fill="none"/>{leaves}</g>'

def grad(i, stops, radial=True):
    s = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<radialGradient id="{i}" cx=".5" cy="1" r="1">{s}</radialGradient>' if radial else f'<linearGradient id="{i}" x1="0" y1="0" x2="1" y2="1">{s}</linearGradient>'

def bouquet():
    d = ''.join([
        grad('bqR1', [(0, '#b92f55'), (.55, '#e0657f'), (1, '#f9b0b8')]), grad('bqR2', [(0, '#a92a4e'), (.6, '#d9546f'), (1, '#f49aa6')]),
        grad('bqR3', [(0, '#97244a'), (.7, '#cc4263'), (1, '#ea7f90')]), grad('bqR4', [(0, '#851d40'), (1, '#d2506c')]),
        grad('bqC', [(0, '#f0bd93'), (1, '#fff4e6')]), grad('bqL', [(0, '#b094dc'), (1, '#f3eaff')]),
        grad('bqT', [(0, '#f3a184'), (1, '#ffe0cc')]), grad('bqT2', [(0, '#f7b195'), (1, '#fff0e2')]),
        grad('bqP1', [(0, '#fff6f0'), (.5, '#f8dde0'), (1, '#dcb9d6')], False), grad('bqP2', [(0, '#fffaf5'), (.6, '#f6d9dd'), (1, '#e3bccb')], False),
        grad('bqP3', [(0, '#f3cfd6'), (1, '#cfa3c4')], False), grad('bqRib', [(0, '#ffe9bd'), (.5, '#f0c27c'), (1, '#c98d45')], False)])
    f = lambda delay, body: f'<g class="bq-f" style="animation-delay:{delay}s">{body}</g>'
    return f'''<svg class="bq-svg" viewBox="0 0 220 240" aria-hidden="true"><defs>{d}</defs>
<g class="bq-wrap"><path d="M24 92C22 66 46 58 58 44C76 46 88 26 110 26C132 26 144 46 162 44C174 58 198 66 196 92L128 184H92Z" fill="url(#bqP3)" opacity=".55"/><path d="M36 98C34 74 56 70 66 54C84 56 94 38 110 38C126 38 136 56 154 54C164 70 186 74 184 98L126 184H94Z" fill="url(#bqP1)" opacity=".9"/></g>
<g class="bq-leaf">{euca(0)}{euca(1)}</g>
<g class="bq-stem" stroke="#8fae92" stroke-width="1.600" fill="none" stroke-linecap="round"><path d="M110 184L76 100"/><path d="M110 184L144 100"/><path d="M110 184L100 72"/><path d="M110 184L122 72"/><path d="M110 184L88 130"/><path d="M110 184L134 130"/></g>
<g class="bq-gyp" id="bqGyp" fill="#fffaf2"></g>
{f(1.95, tulip(72, 98, -20, .92))}{f(1.85, tulip(150, 98, 20, .92))}
{f(1.8, ranunculus(94, 74, .6, 'bqC', '#e9bb92', '#d99a63'))}{f(1.7, ranunculus(130, 72, .62, 'bqL', '#b9a0e0', '#8a6cc0'))}
{f(2.05, daisy(112, 58, .95))}{f(2.1, daisy(60, 116, .85))}{f(2.15, daisy(161, 117, .85))}
{f(1.35, ranunculus(80, 124, .86, 'bqL', '#b9a0e0', '#8a6cc0'))}{f(1.5, ranunculus(141, 124, .86, 'bqC', '#e9bb92', '#d99a63'))}
{f(2.0, daisy(100, 146, .8))}{f(2.1, daisy(124, 147, .72))}
{f(1.05, rose(111, 108, 1.02))}
<g class="bq-wrap"><path d="M92 180C88 200 78 214 66 226C80 236 96 229 110 235C124 229 140 236 154 226C142 214 132 200 128 180Z" fill="url(#bqP2)"/><path d="M110 184V233M101 186L88 229M119 186L132 229" stroke="#d9adbd" stroke-width=".8" opacity=".6" fill="none"/>
<path d="M192 96C166 112 128 136 97 182L128 185C152 164 182 132 192 96Z" fill="url(#bqP1)"/><path d="M28 96C54 112 92 136 123 182L92 185C68 164 38 132 28 96Z" fill="url(#bqP2)"/><path d="M28 96C54 112 92 136 123 182" fill="none" stroke="#fff" stroke-width="1.200" opacity=".8"/><path d="M192 96C166 112 141 128 119 154" fill="none" stroke="#fff" stroke-width="1" opacity=".6"/></g>
<g class="bq-knot"><path d="M106 186C98 204 92 212 86 224L93 222L96 228C102 214 108 202 111 188ZM114 186C120 202 126 210 134 222L127 221L125 228C118 214 112 202 109 188Z" fill="url(#bqRib)"/><path d="M110 183C94 166 76 168 78 180C80 192 98 192 110 183ZM110 183C126 166 144 168 142 180C140 192 122 192 110 183Z" fill="url(#bqRib)"/><path d="M110 183C98 175 88 173 84 178M110 183C122 175 132 173 136 178" fill="none" stroke="#a86f30" stroke-width=".8" opacity=".6"/><rect x="104" y="177" width="12" height="12" rx="4" fill="#f6d293"/></g></svg>'''

# ---------------------------------------------------------------- fortune card art (gold foil line work)
S = 'fill="none" stroke="url(#foil)" stroke-width="1.600" stroke-linecap="round" stroke-linejoin="round"'
def rays(n=24, r1=52, r2=57):
    return ''.join(f'<path d="M{60 + math.cos(a) * r1:.1f} {60 + math.sin(a) * r1:.1f}L{60 + math.cos(a) * (r2 if k % 2 else r2 + 4):.1f} {60 + math.sin(a) * (r2 if k % 2 else r2 + 4):.1f}"/>' for k in range(n) for a in [k / n * math.tau])
LOTS = {
 '胃安': '<path d="M30 62H90C90 84 77 94 60 94S30 84 30 62Z" fill="#ff9fb022"/><path d="M48 96H72"/><path d="M26 62H94"/><path d="M60 88C50 81 48 74 53 71C57 69 60 73 60 75C60 73 63 69 67 71C72 74 70 81 60 88Z" fill="#ff8fa8" stroke="none"/><path d="M46 52q-6-7 0-13t0-13M60 52q-6-7 0-13t0-13M74 52q-6-7 0-13t0-13"/>',
 '猪猪': '<path d="M36 44C30 30 36 24 48 32M84 44C90 30 84 24 72 32"/><path d="M60 30C82 30 92 46 90 64C88 84 76 92 60 92S32 84 30 64C28 46 38 30 60 30Z" fill="#ff9fb022"/><ellipse cx="60" cy="67" rx="13" ry="9.500" fill="#ff9fb044"/><path d="M55 64v6M65 64v6"/><path d="M42 52q4-5 8 0M70 52q4-5 8 0"/><ellipse cx="41" cy="66" rx="4.500" ry="2.800" fill="#ff8fa8" stroke="none" opacity=".8"/><ellipse cx="79" cy="66" rx="4.500" ry="2.800" fill="#ff8fa8" stroke="none" opacity=".8"/><path d="M55 82q5 4 10 0"/>',
 '狮子': '<g transform="translate(60 60)">' + ''.join(f'<path d="{PETAL}" transform="rotate({k * 30}) translate(0 -14) scale(.84)" fill="#ff9fb01f"/>' for k in range(12)) + '</g><circle cx="60" cy="60" r="20" fill="#2c1d38"/><path d="M49 58q3.500-4.500 7 0M64 58q3.500-4.500 7 0"/><path d="M57.500 63.500h5L60 66.500ZM60 66.500q-.5 4-5 3.500M60 66.500q.5 4 5 3.500"/>',
 '安康': '<path d="M60 16v12M50 28H70"/><path d="M60 30C86 30 94 42 94 56S86 82 60 82S26 70 26 56S34 30 60 30Z" fill="#ff8f8f2b"/><path d="M60 30V82M60 30C40 36 40 76 60 82M60 30C80 36 80 76 60 82"/><path d="M50 84H70M60 84v6M55 90h10M56 90v13M60 90v15M64 90v13"/>',
 '缘分': '<path d="M31 78C44 78 52 84 60 90C76 79 84 66 75 57C68 51 61 56 60 63C59 56 52 51 45 57C36 66 44 79 60 90C68 84 76 78 89 78" stroke="#ff8fae" stroke-width="2"/><g fill="#fff4dc" stroke="none"><circle cx="24" cy="78" r="3.500"/><circle cx="96" cy="78" r="3.500"/></g><circle cx="24" cy="78" r="7.500"/><circle cx="96" cy="78" r="7.500"/><path d="M60 20l2.500 7.500L70 30l-7.500 2.500L60 40l-2.500-7.500L50 30l7.500-2.500ZM38 34l1.200 3.800L43 39l-3.800 1.200L38 44l-1.200-3.800L33 39l3.800-1.200ZM82 34l1.200 3.800L87 39l-3.800 1.200L82 44l-1.200-3.800L77 39l3.800-1.200Z" fill="#ffe6b0" stroke="none"/>',
}
def lot_symbols():
    d = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="foil" gradientUnits="userSpaceOnUse" x1="10" y1="10" x2="110" y2="110"><stop offset="0" stop-color="#ffe9bd"/><stop offset=".35" stop-color="#e9b86c"/><stop offset=".6" stop-color="#fff3d6"/><stop offset="1" stop-color="#d79a55"/></linearGradient></defs>'
    for i, (k, body) in enumerate(LOTS.items()):
        d += f'<symbol id="lotA{i}" viewBox="0 0 120 120"><g {S}>{body}</g></symbol>'
    d += f'<symbol id="lotRays" viewBox="0 0 120 120"><g {S} opacity=".55">{rays()}</g></symbol></svg>'
    return d
SEAL = '<path d="M39 3C49 1 54 8 62 11C71 14 75 22 74 31C73 39 78 45 74 53C70 62 62 63 56 69C49 76 39 76 32 72C24 68 15 69 9 61C4 54 7 46 4 38C1 29 6 21 13 16C20 11 28 5 39 3Z" fill="url(#wax)"/><circle cx="39" cy="38" r="25" fill="#8e2140" opacity=".55"/><circle cx="39" cy="38" r="25" fill="none" stroke="#f08aa0" stroke-opacity=".5" stroke-width="1.200"/>'
def seal_face():
    p = ''.join(f'<path d="{PETAL}" transform="rotate({k * 36}) translate(0 -8) scale(.44)" fill="#c64463" stroke="#f3a0b0" stroke-opacity=".6" stroke-width="1.600"/>' for k in range(10))
    return SEAL + f'<g transform="translate(39 38)">{p}<circle r="11" fill="#b93657" stroke="#f3a0b0" stroke-opacity=".6" stroke-width=".8"/><path d="M-6-1q2.200-3 4.400 0M1.600-1q2.200-3 4.400 0M0 2.500v1.500M0 4q-.5 2.500-3 2M0 4q.5 2.500 3 2" fill="none" stroke="#ffd3da" stroke-width="1.100" stroke-linecap="round"/></g>'
