from pwdlib import PasswordHash

password_hasher = PasswordHash.recommended()
def hash(password: str) -> str:
    return password_hasher.hash(password)

def verify(hashed_password: str, password: str) -> bool:
    return password_hasher.verify(password, hashed_password)