import os
from datetime import datetime, timedelta
from typing import Union, Any
import jwt

#JWT - it is just a string(token)that proves you are logged in

ACCESS_TOKEN_EXPIRE_MINUTES = 30
REFRESH_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7 
ALGORITHM = "HS256"
JWT_SECRET_KEY = "mysecretkey"
# JWT_REFRESH_SECRET_KEY = os.environ['JWT_REFRESH_SECRET_KEY']

#payload - data inside token(user id,email)
#encode()- coverts data into JWT string
def create_access_token(payload):
   encoded_jwt = jwt.encode(payload, JWT_SECRET_KEY, algorithm=ALGORITHM)
   return encoded_jwt  