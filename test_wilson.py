"""Pruebas: valores de referencia calculados a mano y casos límite."""
from wilson import wilson

def cerca(a, b, tol=0.005):
    return abs(a - b) < tol

def test_referencia_27_de_30():
    lo, hi = wilson(27, 30)
    assert cerca(lo, 0.744) and cerca(hi, 0.965)

def test_mitad():
    lo, hi = wilson(15, 30)
    assert cerca(lo, 0.332) and cerca(hi, 0.668)

def test_extremos_dentro_de_rango():
    assert wilson(0, 30)[0] == 0.0 and wilson(30, 30)[1] <= 1.0

if __name__ == "__main__":
    for f in (test_referencia_27_de_30, test_mitad, test_extremos_dentro_de_rango):
        f(); print("ok", f.__name__)
