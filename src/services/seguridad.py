"""Utilidades de seguridad: hash y verificación de contraseñas (PBKDF2-SHA256)."""

import hashlib
import hmac
import secrets

ITERACIONES = 200_000
PREFIJO = "pbkdf2_sha256"


def hashear_password(password: str, iteraciones: int = ITERACIONES) -> str:
    """Devuelve la contraseña como 'pbkdf2_sha256$iteraciones$sal$hash'."""
    sal = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", str(password).encode("utf-8"), bytes.fromhex(sal), iteraciones
    )
    return f"{PREFIJO}${iteraciones}${sal}${digest.hex()}"


def verificar_password(password: str, almacenado) -> bool:
    """Comprueba la contraseña contra un hash guardado (tiempo constante)."""
    try:
        prefijo, iteraciones, sal, esperado = str(almacenado).split("$")
        if prefijo != PREFIJO:
            return False
        calculado = hashlib.pbkdf2_hmac(
            "sha256",
            str(password).encode("utf-8"),
            bytes.fromhex(sal),
            int(iteraciones),
        )
        return hmac.compare_digest(calculado.hex(), esperado)
    except (ValueError, TypeError):
        return False
