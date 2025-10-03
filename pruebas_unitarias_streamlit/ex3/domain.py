import unicodedata
import string

SYMBOLS = set(string.punctuation)

def _normalize(s: str) -> str:
    nfkd = unicodedata.normalize("NFKD", s)
    # remove combining diacritics and lowercase
    return ''.join(ch for ch in nfkd if not unicodedata.combining(ch)).lower()

def is_strong_password(pwd: str, username: str) -> bool:
    """Valida reglas:
    - longitud mínima 10
    - al menos 1 mayúscula, 1 minúscula, 1 dígito, 1 símbolo
    - no contener username (insensible a mayúsculas y sin acentos)
    - no 3+ caracteres idénticos consecutivos
    - sin espacios al inicio o fin
    """
    if pwd is None or username is None:
        return False
    if not isinstance(pwd, str) or not isinstance(username, str):
        return False

    # no espacios al inicio/fin
    if pwd != pwd.strip():
        return False

    if len(pwd) < 10:
        return False

    has_upper = any(c.isupper() for c in pwd)
    has_lower = any(c.islower() for c in pwd)
    has_digit = any(c.isdigit() for c in pwd)
    has_symbol = any((c in SYMBOLS) for c in pwd)

    if not (has_upper and has_lower and has_digit and has_symbol):
        return False

    # no 3 o más caracteres consecutivos idénticos
    consec = 1
    for i in range(1, len(pwd)):
        if pwd[i] == pwd[i-1]:
            consec += 1
            if consec >= 3:
                return False
        else:
            consec = 1

    # normalizar y comparar inclusión username in password
    norm_user = _normalize(username)
    norm_pwd = _normalize(pwd)
    if norm_user and norm_user in norm_pwd:
        return False

    return True
