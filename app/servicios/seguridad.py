"""Hash de contraseñas con PBKDF2-SHA256 de la biblioteca estándar.

La contraseña nunca se guarda: solo se guarda el texto pbkdf2_sha256$iteraciones$sal$hash.
"""

import hashlib
import hmac
import secrets

ALGORITMO = "pbkdf2_sha256"
ITERACIONES = 600_000
BYTES_DE_SAL = 16


def _calcular(contrasena: str, sal: bytes, iteraciones: int) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", contrasena.encode("utf-8"), sal, iteraciones)


def generar_hash(contrasena: str) -> str:
    """Hash con una sal aleatoria nueva: dos hash de la misma contraseña son distintos."""
    sal = secrets.token_bytes(BYTES_DE_SAL)
    resultado = _calcular(contrasena, sal, ITERACIONES)
    return f"{ALGORITMO}${ITERACIONES}${sal.hex()}${resultado.hex()}"


def verificar_contrasena(contrasena: str, hash_guardado: str) -> bool:
    """Compara en tiempo constante la contraseña con el hash guardado."""
    try:
        algoritmo, iteraciones, sal, esperado = hash_guardado.split("$")
        calculado = _calcular(contrasena, bytes.fromhex(sal), int(iteraciones))
    except ValueError:
        return False
    return algoritmo == ALGORITMO and hmac.compare_digest(calculado.hex(), esperado)
