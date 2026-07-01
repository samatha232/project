from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    # bcrypt has a 72-byte input limit; enforce it explicitly to avoid backend errors
    if isinstance(password, str):
        b = password.encode("utf-8")
    else:
        b = bytes(password)
    if len(b) > 72:
        raise ValueError("password cannot be longer than 72 bytes; please truncate or choose a shorter password")
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)
