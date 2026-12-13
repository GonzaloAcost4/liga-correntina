import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parent.parent / "liga.py"


@pytest.mark.e2e
def test_el_script_corre_de_punta_a_punta():
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)

    assert "Fecha 1: 10 goles" in salida.stdout


@pytest.mark.e2e
def test_hu1_seguidor_consulta_tabla_de_posiciones():
    # Dado el script con data/partidos.csv
    # Cuando se ejecuta de punta a punta
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)

    # Entonces imprime la tabla de posiciones ordenada
    assert "Tabla de posiciones" in salida.stdout
    assert salida.stdout.index("boca-unidos") < salida.stdout.index("alvear") < salida.stdout.index("curupay")
