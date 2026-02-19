from datetime import datetime, timedelta
import jwt
from fastapi import HTTPException,status
from jwt import PyJWTError
import os


SECRET_KEY = os.getenv("JWT_SECRET_KEY")
ALGORITHM = os.getenv("JWT_ALGORITHM")
EXPIRY_MINUTES =int(os.getenv("JWT_EXPIRY_MINUTES"))

   
def create_access_token(payload:dict):
   to_encode = payload.copy()

   issued_at = datetime.utcnow()
   expire = issued_at + timedelta(minutes=EXPIRY_MINUTES)

   to_encode.update({
      "iat":issued_at,
      "exp":expire,
      "type":"refresh"
      })
      
def create_refresh_token(payload:dict):
   to_encode = payload.copy()

   issued_at = datetime.utcnow()
   expire = issued_at + timedelta(days=7)

   to_encode.update({
      "iat":issued_at,
      "exp":expire,
      "type":"refresh"
      })

   token = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
   return token , issued_at, expire


def verify_token(token:str):
      try:
          payload = jwt.decode(
          token,
          SECRET_KEY,
          algorithms=[ALGORITHM]
         )
          return payload
      except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED , detail=" Token expired")
   
      except PyJWTError:
       raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED , detail="Invalid token")