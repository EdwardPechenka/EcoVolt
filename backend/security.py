import ssl
import bcrypt


def hash_password(plain_password: str) -> bytes:
    """Хешування пароля користувача за алгоритмом bcrypt."""
    salt = bcrypt.gensalt(rounds=12)
    return bcrypt.hashpw(plain_password.encode("utf-8"), salt)


def verify_password(plain_password: str, password_hash: bytes) -> bool:
    """Перевірка відповідності пароля збереженому bcrypt-хешу."""
    return bcrypt.checkpw(plain_password.encode("utf-8"), password_hash)


def create_tls13_context(certfile: str, keyfile: str) -> ssl.SSLContext:
    """Конфігурація криптографічного захисту TLS 1.3 для HTTPS/MQTTS."""
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version = ssl.TLSVersion.TLSv1_3
    context.load_cert_chain(certfile=certfile, keyfile=keyfile)
    return context
