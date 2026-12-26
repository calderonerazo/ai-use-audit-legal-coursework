#!/usr/bin/env python3
"""
Intervalos de confianza de Wilson para proporciones pequeñas.

USO
  python wilson.py datos/agregados.csv          # tabla en Markdown
  python wilson.py --casos 27 --n 30            # una sola proporción

Por qué Wilson y no el intervalo normal: con n = 30 y proporciones cercanas
a 0 o 1, el intervalo normal (p ± 1.96·√(p(1−p)/n)) se sale de [0, 1] y
subestima la incertidumbre. Wilson se mantiene dentro del rango y tiene
mejor cobertura con muestras chicas.
"""
import csv, math, sys

Z95 = 1.959963984540054


def wilson(casos, n, z=Z95):
    if n <= 0 or not 0 <= casos <= n:
        raise ValueError("Se requiere 0 <= casos <= n y n > 0")
    p = casos / n
    den = 1 + z * z / n
    centro = (p + z * z / (2 * n)) / den
    margen = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return max(0.0, centro - margen), min(1.0, centro + margen)


def pct(x):
    return f"{round(x * 100):d} %"


def tabla(ruta):
    filas = ["| Medida | Casos | Proporción | IC 95 % (Wilson) | Esperado por cada 10 |",
             "| --- | --- | --- | --- | --- |"]
    with open(ruta, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            c, n = int(r["casos"]), int(r["n"])
            lo, hi = wilson(c, n)
            filas.append(f"| {r['medida']} | {c} de {n} | {pct(c / n)} | {pct(lo)} – {pct(hi)} | "
                         f"{lo * 10:.1f} a {hi * 10:.1f} |")
    return "\n".join(filas)


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--casos" in a and "--n" in a:
        c, n = int(a[a.index("--casos") + 1]), int(a[a.index("--n") + 1])
        lo, hi = wilson(c, n)
        print(f"{c}/{n} = {pct(c / n)}  ·  IC 95 % Wilson: {pct(lo)} – {pct(hi)}")
    elif a:
        print(tabla(a[0]))
    else:
        print(__doc__)
