#!/usr/bin/env python3
"""Genera las fichas para imprimir (PDF y miniaturas) en static/fichas/.

Uso:  python fichas.py      (necesita playwright con Chromium, pypdf y pillow)

Las soluciones se calculan aquí mismo a partir de los ejercicios. Después hay que ejecutar build.py.
Los números al azar salen de una semilla fija: si no cambias nada, los ejercicios son los mismos.
"""
import random
import subprocess
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "static" / "fichas"
FONTS = (ROOT / "static" / "assets" / "fonts").as_uri()
ICONO = (ROOT / "static" / "img" / "icon-192.png").as_uri()

CSS = f"""
@font-face{{font-family:Fredoka;src:url({FONTS}/fredoka-latin-wght-normal.woff2);font-weight:300 700}}
@font-face{{font-family:Nunito;src:url({FONTS}/nunito-latin-wght-normal.woff2);font-weight:200 1000}}
@page{{size:A4;margin:0}} *{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Nunito;color:#111;font-size:13pt;line-height:1.45}}
.p{{width:210mm;height:296.5mm;padding:15mm 17mm 20mm;position:relative;page-break-after:always;overflow:hidden;display:flex;flex-direction:column}}
.p:last-child{{page-break-after:auto}}
h1{{font:600 25pt/1.15 Fredoka}} h2{{font:600 21pt/1.2 Fredoka}} h3{{font:600 14pt/1.3 Fredoka;margin-top:5mm}}
.sup{{display:flex;justify-content:space-between;align-items:baseline;gap:8mm;border-bottom:.6mm solid #111;padding-bottom:3mm}}
.sup h2{{white-space:nowrap}} .sup .n{{font-size:11pt;white-space:nowrap}}
.ins{{font-size:14pt;font-weight:600;margin:5mm 0 6mm}}
.pie{{position:absolute;left:17mm;right:17mm;bottom:9mm;display:flex;justify-content:space-between;font-size:9pt;color:#444}}
.pie a{{color:#444;text-decoration:none}}
.resto{{flex:1;display:flex;flex-direction:column;justify-content:space-evenly}}
ul,ol{{padding-left:6mm}} li+li{{margin-top:1.6mm}}
.linea{{border-bottom:.35mm solid #555;display:inline-block;flex:1;min-width:40mm;height:1.1em}}
.fila{{display:flex;gap:4mm;align-items:flex-end}}
.doblar{{border-top:.5mm dashed #333;margin:8mm -17mm 7mm;text-align:center;font-size:10.5pt;position:relative}}
.doblar span{{position:relative;top:-3mm;background:#fff;padding:0 4mm}}
.grande{{font-size:17pt}} .mayores .p{{font-size:14.5pt}} .mayores .ins{{font-size:16.5pt}}
.pal{{display:grid;grid-template-columns:1fr 1fr;gap:5mm 10mm;font:500 23pt/1.2 Fredoka;text-align:center}}
.caja{{border:.5mm solid #111;border-radius:4mm;padding:5mm 6mm}}
.letras{{display:grid;justify-content:space-between;text-align:center;font:500 22pt/1 Fredoka}}
.sdk{{border-collapse:collapse;margin:0 auto}} .sdk td{{border:.25mm solid #777;text-align:center;font-family:Fredoka;font-weight:500}}
.sdk{{border:.9mm solid #111}} .sdk .br{{border-right:.9mm solid #111}} .sdk .bb{{border-bottom:.9mm solid #111}}
.sol h3{{margin-top:4mm}} .sol p{{font-size:12pt}}
svg{{display:block}}
.logo{{display:flex;align-items:center;gap:3mm;font:600 14pt Fredoka;margin-bottom:9mm}} .logo img{{width:10mm;border-radius:2.4mm}}
"""


def doc(clase, paginas, titulo):
    n = len(paginas)
    cuerpo = "".join(
        f'<section class="p {c}">{h}<div class="pie"><a href="https://mentalitapp.com/fichas/">mentalitapp.com/fichas</a>'
        f'<span>Fotocópiala y repártela gratis</span><span>{i + 1} de {n}</span></div></section>'
        for i, (c, h) in enumerate(paginas))
    return f'<!doctype html><html lang="es"><meta charset="utf-8"><title>{titulo}</title><style>{CSS}</style><body class="{clase}">{cuerpo}</body></html>'


def ficha(n, titulo, ins, cuerpo, extra="Nombre: ____________________"):
    return ("", f'<div class="sup"><h2>{n}. {titulo}</h2><span class="n">{extra}</span></div><p class="ins">{ins}</p><div class="resto">{cuerpo}</div>')


DOBLAR = '<div class="doblar"><span>Dobla la hoja por esta línea</span></div>'
LOGO = f'<div class="logo"><img src="{ICONO}"><span>Mentalit</span></div>'


def lineas(n, cols=2, alto=13):
    return f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:{alto - 7}mm 10mm">' + "".join(f'<div class="fila">{i + 1}. <span class="linea"></span></div>' for i in range(n)) + "</div>"


# ---------------------------------------------------------------- figuras
def fig(k, s=26):
    f = {
        "circulo": '<circle cx="12" cy="12" r="9.5"/>', "cuadrado": '<rect x="3" y="3" width="18" height="18"/>',
        "triangulo": '<path d="M12 2.5 22 21H2z"/>', "rombo": '<path d="M12 1.5 21 12l-9 10.5L3 12z"/>',
        "cruz": '<path d="M9 2h6v7h7v6h-7v7H9v-7H2V9h7z"/>', "aro": '<circle cx="12" cy="12" r="8" fill="none" stroke="#111" stroke-width="3.4"/>',
        "estrella": '<path d="m12 1.5 3.2 7 7.5.8-5.6 5.1 1.6 7.5L12 18.1l-6.7 3.8 1.6-7.5L1.3 9.3l7.5-.8z"/>',
        "marco": '<rect x="4" y="4" width="16" height="16" fill="none" stroke="#111" stroke-width="3.2"/>',
        "abajo": '<path d="M2 3h20L12 21.5z" fill="none" stroke="#111" stroke-width="2.8"/>',
        "media": '<path d="M2 16a10 10 0 0 1 20 0z"/>', "flecha": '<path d="M12 2l8 9h-5v11H9V11H4z"/>',
    }[k]
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="#111">{f}</svg>'


# ---------------------------------------------------------------- sudokus
def contar(g, n, bh, bw, limite=2):
    from functools import reduce
    g = g[:]
    fil, col, blo = [0] * n, [0] * n, [0] * n
    b = lambda i: (i // n) // bh * (n // bw) + (i % n) // bw
    for i, v in enumerate(g):
        if v:
            fil[i // n] |= 1 << v; col[i % n] |= 1 << v; blo[b(i)] |= 1 << v
    sols = []

    def rec():
        mejor, ops = -1, None
        for i in range(n * n):
            if g[i]:
                continue
            o = [v for v in range(1, n + 1) if not (fil[i // n] | col[i % n] | blo[b(i)]) >> v & 1]
            if ops is None or len(o) < len(ops):
                mejor, ops = i, o
        if ops is None:
            sols.append(g[:]); return
        for v in ops:
            m = 1 << v; g[mejor] = v; fil[mejor // n] |= m; col[mejor % n] |= m; blo[b(mejor)] |= m
            rec()
            g[mejor] = 0; fil[mejor // n] &= ~m; col[mejor % n] &= ~m; blo[b(mejor)] &= ~m
            if len(sols) >= limite:
                return
    rec()
    return sols


def directo(p, n, bh, bw):
    """¿Se resuelve sin suponer nada? Solo «casilla única» y «único sitio en fila, columna o bloque»."""
    g = p[:]
    zonas = [[r * n + c for c in range(n)] for r in range(n)] + [[r * n + c for r in range(n)] for c in range(n)]
    zonas += [[(r0 + a) * n + c0 + b for a in range(bh) for b in range(bw)] for r0 in range(0, n, bh) for c0 in range(0, n, bw)]
    while 0 in g:
        cand = {i: {v for v in range(1, n + 1) if not any(i in z and v in [g[j] for j in z] for z in zonas)} for i in range(n * n) if not g[i]}
        paso = next(((i, next(iter(s))) for i, s in cand.items() if len(s) == 1), None)
        if not paso:
            for z in zonas:
                for v in range(1, n + 1):
                    d = [i for i in z if i in cand and v in cand[i]]
                    if len(d) == 1:
                        paso = (d[0], v); break
                if paso:
                    break
        if not paso:
            return False
        g[paso[0]] = paso[1]
    return True


def sudoku(rnd, n, bh, bw, pistas):
    while True:
        base = [(bw * (r % bh) + r // bh + c) % n + 1 for r in range(n) for c in range(n)]
        filas = [b * bh + r for b in rnd.sample(range(n // bh), n // bh) for r in rnd.sample(range(bh), bh)]
        cols = [b * bw + c for b in rnd.sample(range(n // bw), n // bw) for c in rnd.sample(range(bw), bw)]
        perm = rnd.sample(range(1, n + 1), n)
        sol = [perm[base[r * n + c] - 1] for r in filas for c in cols]
        p, quedan = sol[:], n * n
        for i in rnd.sample(range(n * n), n * n):
            if quedan <= pistas:
                break
            v, p[i] = p[i], 0
            if len(contar(p, n, bh, bw)) != 1:
                p[i] = v
            else:
                quedan -= 1
        if quedan <= pistas and contar(p, n, bh, bw) == [sol] and directo(p, n, bh, bw):
            return p, sol


def tabla(g, n, bh, bw, mm, pt, dadas=None):
    h = '<table class="sdk">'
    for r in range(n):
        h += "<tr>"
        for c in range(n):
            v = g[r * n + c]
            cl = " ".join(k for k, ok in (("br", (c + 1) % bw == 0 and c < n - 1), ("bb", (r + 1) % bh == 0 and r < n - 1)) if ok)
            gr = "font-weight:700" if dadas and dadas[r * n + c] else ""
            h += f'<td class="{cl}" style="width:{mm}mm;height:{mm}mm;font-size:{pt}pt;{gr}">{v or ""}</td>'
        h += "</tr>"
    return h + "</table>"


# ---------------------------------------------------------------- 1. personas mayores
def mayores():
    rnd = random.Random(41)
    compra = ["pan", "naranjas", "jabón", "leche", "velas", "arroz", "tomates", "sellos"]
    refranes = [("A quien madruga,", "Dios le ayuda"), ("Más vale tarde", "que nunca"), ("En casa del herrero,", "cuchillo de palo"),
                ("Perro ladrador,", "poco mordedor"), ("No por mucho madrugar", "amanece más temprano"), ("A caballo regalado,", "no le mires el diente"),
                ("Más vale pájaro en mano", "que ciento volando"), ("Ojos que no ven,", "corazón que no siente"), ("Quien mucho abarca,", "poco aprieta")]
    intrusos = [("naranja pera martillo limón", "martillo", "no es una fruta"), ("perro silla gato caballo", "silla", "no es un animal"),
                ("enero abril julio martes", "martes", "es un día y no un mes"), ("Sevilla Portugal Valencia Zaragoza", "Portugal", "es un país y no una ciudad"),
                ("rosa clavel lechuga margarita", "lechuga", "no es una flor"), ("guitarra piano violín cuchara", "cuchara", "no es un instrumento"),
                ("nevera médico panadero maestra", "nevera", "no es un oficio"), ("zapato lámpara bota sandalia", "lámpara", "no se pone en los pies")]
    for f, x, _ in intrusos:
        assert f.split().count(x) == 1 and len(f.split()) == 4
    P = {"Barra de pan": 1, "Kilo de naranjas": 2, "Docena de huevos": 3, "Queso": 5, "Botella de aceite": 6, "Pescado": 8}
    pan, nar, hue, que, ace, pes = P.values()
    cuentas = [("Una barra de pan y una docena de huevos", pan + hue), ("Un queso y un kilo de naranjas", que + nar),
               ("Dos kilos de naranjas y una barra de pan", 2 * nar + pan), ("Aceite, huevos y pan", ace + hue + pan),
               ("Compras el pescado y pagas con 10 €. ¿Cuánto te devuelven?", 10 - pes),
               ("Compras pan, queso y pescado y pagas con 20 €. ¿Cuánto te devuelven?", 20 - pan - que - pes)]
    letras = [rnd.choice("AAEOMRSTLNVH") for _ in range(100)]
    na = letras.count("A")
    parejas = [("reloj", "playa"), ("sopa", "tren"), ("carta", "jardín"), ("gato", "paraguas"), ("silla", "luna"), ("queso", "puente")]
    series = [("lunes, miércoles, viernes…", "domingo"), ("2, 4, 6, 8…", "10"), ("enero, marzo, mayo…", "julio"), ("5, 10, 15, 20…", "25"),
              ("primavera, verano, otoño…", "invierno"), ("100, 90, 80, 70…", "60"), ("abuelo, padre, hijo…", "nieto"), ("30, 27, 24, 21…", "18")]
    recuerdos = ["¿Cómo era la cocina de la casa donde creciste? ¿A qué olía?", "¿Qué canción te recuerda a tu juventud? ¿Quién la cantaba?",
                 "¿Cuál fue tu primer trabajo? ¿Qué hiciste con el primer sueldo?", "Describe un viaje que no se te olvida. ¿Con quién ibas?",
                 "¿A qué jugabas en la calle? Explica las reglas a los demás."]
    pal = lambda xs: '<div class="pal">' + "".join(f"<div>{x}</div>" for x in xs) + "</div>"
    pg = [("", f"""{LOGO}<h1>Fichas de memoria para personas mayores</h1>
<p class="ins">Ocho fichas con letra grande para hacer en casa, en un centro de día o en una residencia. Las soluciones están al final.</p>
<h3>Cómo usarlas</h3><ul><li>Una o dos fichas por sesión, unos 15 minutos. Mejor por la mañana y sin la tele puesta.</li>
<li>Se pueden hacer solos, por parejas o en grupo, con una persona que lea en voz alta.</li>
<li>Sin cronómetro. Si alguien se atasca, dale una pista en lugar de la respuesta.</li>
<li>Las fichas 1 y 6 se doblan por la línea de puntos: primero se lee la parte de arriba y luego se escribe abajo sin mirar.</li></ul>
<h3>Qué ficha elegir</h3><ul><li><b>Memoria:</b> 1 (lista de la compra), 6 (parejas) y 8 (recuerdos).</li><li><b>Lenguaje:</b> 2 (refranes) y 3 (el intruso).</li>
<li><b>Atención:</b> 5 (busca la letra).</li><li><b>Números y orden:</b> 4 (la compra) y 7 (qué viene después).</li></ul>
<h3>Para hacerlas más fáciles o más difíciles</h3><ul><li>Más fácil: tapa la mitad de la ficha, o en la 1 y la 6 usa solo cuatro palabras.</li>
<li>Más difícil: en la 1 y la 6, espera diez minutos antes de escribir.</li></ul>
<p class="caja" style="margin-top:8mm">Son pasatiempos para practicar y conversar. No sirven para detectar ni tratar problemas de memoria. Si te preocupan los olvidos de alguien, habla con su médico de cabecera.</p>""")]
    pg.append(ficha(1, "La lista de la compra", "Lee la lista dos veces, despacio. Dobla la hoja y escribe abajo todo lo que recuerdes.",
                    pal(compra) + DOBLAR + lineas(8, 2, 17)))
    pg.append(ficha(2, "Refranes a medias", "Termina cada refrán.", "".join(f'<div><div class="grande">{i + 1}. {a}</div><div class="fila" style="margin-top:3mm"><span class="linea"></span></div></div>' for i, (a, _) in enumerate(refranes))))
    pg.append(ficha(3, "El intruso", "En cada fila sobra una palabra. Rodéala y explica por qué.",
                    "".join(f'<div style="display:grid;grid-template-columns:9mm repeat(4,1fr);font:500 18pt Fredoka;border-bottom:.25mm solid #999;padding-bottom:5mm"><span>{i + 1}.</span>' + "".join(f"<span>{w}</span>" for w in f.split()) + "</div>" for i, (f, _, _) in enumerate(intrusos))))
    pg.append(ficha(4, "La compra", "Mira los precios y calcula. Puedes usar papel.",
                    '<div class="caja" style="display:grid;grid-template-columns:1fr 1fr;gap:2.5mm 14mm;font-size:17pt">' + "".join(f'<div style="display:flex;justify-content:space-between"><span>{k}</span><b>{v} €</b></div>' for k, v in P.items()) + "</div>"
                    + "".join(f'<div class="fila grande" style="align-items:baseline"><span style="max-width:125mm">{i + 1}. {q}</span><span class="linea" style="min-width:25mm"></span>€</div>' for i, (q, _) in enumerate(cuentas))))
    pg.append(ficha(5, "Busca la letra", "Rodea todas las letras A. Después, cuéntalas.",
                    f'<div class="letras" style="grid-template-columns:repeat(10,1fr);row-gap:8.5mm;font-size:27pt">{"".join(f"<span>{x}</span>" for x in letras)}</div><div class="fila grande" style="margin-top:5mm">Hay <span class="linea" style="flex:0 0 30mm;min-width:0"></span> letras A.</div>'))
    orden = [3, 0, 5, 2, 4, 1]
    pg.append(ficha(6, "Parejas de palabras", "Imagina una escena con cada pareja, cuanto más rara, mejor. Dobla la hoja y completa la palabra que falta.",
                    '<div class="pal">' + "".join(f"<div>{a} – {b}</div>" for a, b in parejas) + "</div>" + DOBLAR + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:9mm 12mm">' + "".join(f'<div class="fila" style="font:500 20pt Fredoka">{parejas[i][0]} – <span class="linea" style="min-width:20mm"></span></div>' for i in orden) + "</div>"))
    pg.append(ficha(7, "¿Qué viene después?", "Descubre la regla y escribe el siguiente.", "".join(f'<div class="fila" style="font:500 19pt Fredoka">{i + 1}. {a} <span class="linea"></span></div>' for i, (a, _) in enumerate(series))))
    pg.append(ficha(8, "Recuerdos para compartir", "Elige una pregunta y cuéntasela a alguien, o escríbela. Aquí no hay respuestas malas.",
                    "".join(f'<div class="caja grande">{x}</div>' for x in recuerdos) + "".join('<div class="fila"><span class="linea"></span></div>' for _ in range(3))))
    j = lambda xs: " · ".join(f"<b>{i + 1}.</b> {x}" for i, x in enumerate(xs))
    pg.append(("sol", '<div class="sup"><h2>Soluciones</h2></div>'
               + f"<h3>2. Refranes a medias</h3><p>{j([b for _, b in refranes])}. Puede haber otras versiones: «cuchara de palo» también vale.</p>"
               + f"<h3>3. El intruso</h3><p>{j([f'{x} ({m})' for _, x, m in intrusos])}. Si alguien defiende otra respuesta con una buena razón, dásela por válida.</p>"
               + f"<h3>4. La compra</h3><p>{j([f'{r} €' for _, r in cuentas])}</p><h3>5. Busca la letra</h3><p>Hay <b>{na}</b> letras A.</p>"
               + f"<h3>6. Parejas de palabras</h3><p>{' · '.join(f'{a} – {b}' for a, b in parejas)}</p><h3>7. ¿Qué viene después?</h3><p>{j([b for _, b in series])}</p>"
               + "<h3>1 y 8</h3><p>La ficha 1 se corrige con la propia lista. La 8 no tiene solución: es para conversar.</p>"))
    return doc("mayores", pg, "Fichas de memoria para personas mayores"), {"A": na}


# ---------------------------------------------------------------- 2. niños
def laberinto(rnd, w, h, mm):
    abiertas, vis, pila = set(), {(0, 0)}, [(0, 0)]
    padre = {(0, 0): None}
    while pila:
        x, y = pila[-1]
        ops = [(x + a, y + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + a < w and 0 <= y + b < h and (x + a, y + b) not in vis]
        if not ops:
            pila.pop(); continue
        q = rnd.choice(ops); vis.add(q); padre[q] = (x, y); abiertas.add(frozenset(((x, y), q))); pila.append(q)
    ruta, q = [], (w - 1, h - 1)
    while q:
        ruta.append(q); q = padre[q]
    s = 10
    d = "".join(f"M{x * s} {y * s}v{s}" for x in range(1, w) for y in range(h) if frozenset(((x - 1, y), (x, y))) not in abiertas)
    d += "".join(f"M{x * s} {y * s}h{s}" for y in range(1, h) for x in range(w) if frozenset(((x, y - 1), (x, y))) not in abiertas)
    d += f"M{s} 0H{w * s}V{h * s}M{(w - 1) * s} {h * s}H0V0"

    def svg(ancho, sol):
        r = f'<polyline points="{" ".join(f"{x * s + 5},{y * s + 5}" for x, y in ruta)}" fill="none" stroke="#777" stroke-width="3" stroke-linejoin="round"/>' if sol else ""
        return f'<svg style="margin:0 auto" width="{ancho}mm" viewBox="-1 -1 {w * s + 2} {h * s + 2}">{r}<path d="{d}" fill="none" stroke="#111" stroke-width="1.5" stroke-linecap="round"/></svg>'
    return svg, len(ruta)


def ninos():
    rnd = random.Random(7)
    caza = [rnd.choice("bbbdddpqpq") for _ in range(12 * 12)]
    nb = caza.count("b")
    figs = ["circulo"] * 36 + ["cuadrado"] * 12
    while True:
        rnd.shuffle(figs)
        if "cuadrado" not in figs[:3] and not any(figs[i:i + 3] == ["cuadrado"] * 3 for i in range(46)):
            break
    cod = dict(zip("AELMNOPRST", ["circulo", "cuadrado", "triangulo", "rombo", "cruz", "aro", "estrella", "marco", "abajo", "media"]))
    palabras = ["SOL", "TREN", "PERRO", "TOMATE", "PLANETA"]
    frase = "LOS PATOS NO SALEN SOLOS"
    def cifra(t, s=30):
        return '<div style="display:flex;gap:3.2mm;flex-wrap:wrap">' + "".join(f'<div style="text-align:center">{fig(cod[c], s)}<div style="border-bottom:.4mm solid #111;height:9mm"></div></div>' if c != " " else '<div style="width:5mm"></div>' for c in t) + "</div>"
    sud = [sudoku(rnd, 4, 2, 2, k) for k in (8, 7, 6, 5)]
    robot = ["00001", "00111", "00101", "00111", "00001", "11111", "10111", "10111", "00100", "01100"]
    mitad = [[int(x) for x in fila] for fila in robot]

    def espejo(mm, sol):
        t = '<table style="border-collapse:collapse;margin:0 auto">'
        for r in range(10):
            t += "<tr>"
            for c in range(10):
                on = mitad[r][c] if c < 5 else (mitad[r][9 - c] if sol else 0)
                t += f'<td style="width:{mm}mm;height:{mm}mm;border:.25mm solid #888;{"border-right:1mm solid #111;" if c == 4 else ""}{"background:#444;" if on else ""}"></td>'
            t += "</tr>"
        return t + "</table>"
    lab, _ = laberinto(rnd, 15, 18, 10)
    mochila = ["linterna", "bocadillo", "gorra", "mapa", "botella", "cuerda", "chubasquero", "cuaderno"]
    flechas = [rnd.choice((0, 90, 180, 270)) for _ in range(40)]
    pg = [("", f"""{LOGO}<h1>Fichas de atención y memoria para niños</h1>
<p class="ins">Ocho fichas para primaria, de 6 a 12 años, para clase o para casa. Se imprimen en blanco y negro y llevan las soluciones al final.</p>
<h3>Qué ficha elegir</h3><table style="width:100%;border-collapse:collapse;font-size:12.5pt">
{"".join(f'<tr>{"".join(f"<td style=&quot;border-bottom:.25mm solid #999;padding:2mm 3mm 2mm 0;font-weight:{700 if i == 0 else 400}&quot;>{c}</td>" for c in fila)}</tr>' for i, fila in enumerate([("Ficha", "Qué practica", "Edad", "Minutos"), ("1. Caza la b", "Atención", "6-9", "3"), ("2. Palmadas", "Frenar a tiempo", "6-12", "2"), ("3. Flechas al revés", "Frenar y cambiar", "7-12", "3"), ("4. El robot en el espejo", "Fijarse en el espacio", "6-10", "5"), ("5. Mensaje secreto", "Atención y lectura", "7-12", "8"), ("6. Cuatro sudokus de 4 × 4", "Lógica", "6-10", "10"), ("7. El laberinto", "Planificar", "6-10", "5"), ("8. La mochila", "Memoria", "6-12", "5")]))}</table>
<h3>Para que salga bien en clase</h3><ul><li>Una ficha al empezar la mañana o después del recreo. Mejor pocas y a menudo.</li><li>Las fichas 2 y 3 se hacen mejor de pie: proyéctalas o reparte una por pareja.</li><li>Primero sin prisa y sin fallos. El cronómetro, solo si les divierte, y para comparar cada uno consigo mismo.</li><li>La ficha 8 se dobla: se memoriza la parte de arriba y se escribe en la de abajo.</li></ul>
<p class="caja" style="margin-top:7mm">Son juegos para practicar, no pruebas para evaluar a nadie. Si te preocupa la atención de un niño, habla con la familia, el orientador o el pediatra.</p>""".replace("&quot;", '"'))]
    pg.append(ficha(1, "Caza la b", "Rodea todas las letras <b>b</b>. Ojo: la d, la p y la q se parecen mucho.",
                    f'<div class="letras" style="grid-template-columns:repeat(12,1fr);row-gap:7mm;font:600 24pt/1 Nunito">{"".join(f"<span>{x}</span>" for x in caza)}</div><div class="fila grande">He encontrado <span class="linea" style="flex:0 0 28mm;min-width:0"></span> letras b.</div>'))
    pg.append(ficha(2, "Palmadas", "Sigue las filas con el dedo. Da una palmada con cada <b>círculo</b>. Con el <b>cuadrado</b>, ¡manos quietas!",
                    f'<div style="display:grid;grid-template-columns:repeat(6,1fr);justify-items:center;row-gap:9mm">{"".join(fig(x, 58) for x in figs)}</div>'))
    pg.append(ficha(3, "Flechas al revés", "Di en voz alta hacia dónde apunta cada flecha, pero <b>al revés</b>: si apunta arriba, di «abajo»; si apunta a la derecha, di «izquierda».",
                    f'<div style="display:grid;grid-template-columns:repeat(5,1fr);justify-items:center;row-gap:9mm">{"".join(f"<div style=transform:rotate({a}deg)>{fig("flecha", 62)}</div>" for a in flechas)}</div>'))
    pg.append(ficha(4, "El robot en el espejo", "La línea gruesa es un espejo. Colorea la mitad que le falta al robot, como si se reflejara.", espejo(16.5, False)))
    pg.append(ficha(5, "Mensaje secreto", "Cada figura es una letra. Usa la clave para leer las palabras.",
                    '<div class="caja" style="display:flex;justify-content:space-between">' + "".join(f'<div style="text-align:center;font:600 19pt Fredoka">{fig(v, 34)}<div style="margin-top:2mm">{k}</div></div>' for k, v in cod.items()) + "</div>"
                    + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:9mm 8mm">' + "".join(f"<div>{cifra(x)}</div>" for x in palabras) + "</div><div><h3 style='margin:0 0 4mm'>Y ahora, una frase:</h3>" + cifra(frase, 25) + "</div>"))
    pg.append(ficha(6, "Cuatro sudokus de 4 × 4", "Pon los números del 1 al 4. No se pueden repetir en la misma fila, en la misma columna ni en el mismo bloque de 2 × 2.",
                    '<div style="display:grid;grid-template-columns:1fr 1fr;gap:14mm 8mm">' + "".join(f'<div>{tabla(p, 4, 2, 2, 18, 26)}<p style="text-align:center;margin-top:3mm">{t}</p></div>' for (p, _), t in zip(sud, ("Fácil", "Fácil", "Medio", "Difícil"))) + "</div>"))
    pg.append(ficha(7, "El laberinto", "Entra por arriba a la izquierda y sal por abajo a la derecha. Antes de usar el lápiz, prueba con el dedo.", lab(166, False)))
    pg.append(ficha(8, "La mochila de la excursión", "Mira durante un minuto lo que hay en la mochila. Dobla la hoja y escribe todo lo que recuerdes.",
                    '<div class="pal">' + "".join(f"<div>{x}</div>" for x in mochila) + "</div>" + DOBLAR + lineas(8, 2, 17)))
    inv = {0: "abajo", 90: "izquierda", 180: "arriba", 270: "derecha"}
    pg.append(("sol", '<div class="sup"><h2>Soluciones</h2></div>'
               + f'<div style="display:grid;grid-template-columns:1fr 62mm;gap:9mm"><div><h3>1. Caza la b</h3><p>Hay <b>{nb}</b> letras b.</p>'
               + f"<h3>2. Palmadas</h3><p>{figs.count('circulo')} palmadas y {figs.count('cuadrado')} cuadrados.</p>"
               + "<h3>3. Flechas al revés</h3><p>" + "<br>".join(f"Fila {i + 1}: " + ", ".join(inv[a] for a in flechas[i * 5:i * 5 + 5]) for i in range(8)) + "</p>"
               + f"<h3>5. Mensaje secreto</h3><p>{', '.join(p.lower() for p in palabras)}.<br>«{frase.capitalize()}».</p></div>"
               + f'<div><h3>4. El espejo</h3><div style="margin:3mm 0">{espejo(5, True)}</div><h3>7. El laberinto</h3><div style="margin-top:3mm">{lab(58, True)}</div></div></div>'
               + '<h3>6. Sudokus</h3><div style="display:flex;justify-content:space-between;margin-top:3mm">' + "".join(tabla(s, 4, 2, 2, 8.5, 12.5, p) for p, s in sud) + "</div>"))
    return doc("ninos", pg, "Fichas de atención y memoria para niños"), {"b": nb}


# ---------------------------------------------------------------- 3. sudokus
def sudokus():
    rnd = random.Random(2027)
    lista = [(t, *sudoku(rnd, 9, 3, 3, k)) for t, k in [("Muy fácil", 45)] * 4 + [("Fácil", 38)] * 4 + [("Medio", 32)] * 4]
    assert len({tuple(s) for _, _, s in lista}) == 12
    pg = []
    for i in range(0, 12, 2):
        pg.append(("", f'<div class="sup"><h2>Sudokus {lista[i][0].lower()}{"es" if lista[i][0] != "Medio" else "s"}</h2><span class="n">Del 1 al 9, sin repetir en fila, columna ni bloque</span></div>'.replace("medios", "de nivel medio") + '<div class="resto">'
                   + "".join(f'<div style="display:flex;gap:7mm;align-items:flex-start;justify-content:center"><b style="font:600 20pt Fredoka;width:12mm;text-align:right">{k + 1}</b>{tabla(lista[k][1], 9, 3, 3, 12.6, 21)}<span style="width:12mm"></span></div>' for k in (i, i + 1)) + "</div>"))
    pg.append(("", '<div class="sup"><h2>Soluciones</h2></div><div class="resto"><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:7mm 6mm">'
               + "".join(f'<div><p style="text-align:center;font:600 12pt Fredoka;margin-bottom:1.5mm">{k + 1}</p>{tabla(s, 9, 3, 3, 5.2, 9.5, p)}</div>' for k, (_, p, s) in enumerate(lista)) + "</div></div>"))
    return doc("sudokus", pg, "12 sudokus fáciles para imprimir"), {}


def main():
    from PIL import Image
    from playwright.sync_api import sync_playwright
    from pypdf import PdfReader, PdfWriter
    OUT.mkdir(parents=True, exist_ok=True)
    tmp = ROOT / ".fichas-tmp"; tmp.mkdir(exist_ok=True)
    with sync_playwright() as pw:
        nav = pw.chromium.launch()
        for nombre, f, titulo, portada in (("fichas-memoria-personas-mayores", mayores, "Fichas de memoria para personas mayores", 3),
                                           ("fichas-atencion-ninos", ninos, "Fichas de atención y memoria para niños", 6),
                                           ("sudokus-faciles-para-imprimir", sudokus, "12 sudokus fáciles para imprimir", 1)):
            html, datos = f()
            (tmp / f"{nombre}.html").write_text(html, encoding="utf-8")
            g = nav.new_page(); g.goto((tmp / f"{nombre}.html").as_uri()); g.evaluate("document.fonts.ready")
            fuera = g.evaluate("""()=>[...document.querySelectorAll('.p')].map((p,i)=>{const pie=p.querySelector('.pie').getBoundingClientRect(),r=p.getBoundingClientRect();
              let m=0,d=0;p.querySelectorAll('*').forEach(e=>{if(e.closest('.pie')||e.closest('.doblar'))return;const q=e.getBoundingClientRect();m=Math.max(m,q.bottom-pie.top);d=Math.max(d,q.right-r.right+40)});return [i+1,Math.round(m),Math.round(d)]}).filter(x=>x[1]>0||x[2]>0)""")
            if fuera:
                print("AVISO, se sale de la página:", nombre, fuera)
            pdf = tmp / f"{nombre}.pdf"; g.pdf(path=str(pdf), prefer_css_page_size=True, print_background=True)
            w = PdfWriter(clone_from=PdfReader(str(pdf)))
            w.add_metadata({"/Title": titulo, "/Author": "Mentalit", "/Subject": "Fichas para imprimir gratis · mentalitapp.com/fichas"})
            w.compress_identical_objects(); w.write(str(OUT / f"{nombre}.pdf"))
            subprocess.run(["pdftoppm", "-r", "50", "-png", "-f", str(portada), "-l", str(portada), str(OUT / f"{nombre}.pdf"), str(tmp / nombre)], check=True)
            im = Image.open(next(tmp.glob(f"{nombre}-*.png"))).convert("RGB"); im.thumbnail((380, 540)); im.save(OUT / f"{nombre}.webp", quality=80)
            print(nombre, len(w.pages), "páginas", (OUT / f"{nombre}.pdf").stat().st_size // 1024, "KB", datos)
        nav.close()
    import shutil
    shutil.rmtree(tmp)


if __name__ == "__main__":
    main()
