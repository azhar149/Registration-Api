from pwdlib import PasswordHash

#Reuseable instance
password_hash = PasswordHash.recommended()

def hash_password(password : str) -> str:
    return password_hash.hash(password)

def verify_password(original_password: str,hashed_password: str)-> bool:
    return password_hash.verify(original_password,hashed_password)