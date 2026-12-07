from datetime import datetime,timedelta,timezone
from jose import jwt,JWTError
from pwdlib import PasswordHash
from .config import settings
ph=PasswordHash.recommended()
def hash_password(p): return ph.hash(p)
def verify_password(p,h): return ph.verify(p,h)
def create_token(uid):
    exp=datetime.now(timezone.utc)+timedelta(minutes=settings.jwt_expire_minutes)
    return jwt.encode({"sub":uid,"exp":exp},settings.jwt_secret,algorithm="HS256")
def decode_token(t):
    try:return jwt.decode(t,settings.jwt_secret,algorithms=["HS256"])
    except JWTError:return None
