import os
from fastapi import FastAPI ,Request,Response,HTTPException
from database import collection
from authlib.integrations.starlette_client import OAuth
from starlette.middleware.sessions import SessionMiddleware
from utils import create_refresh_token,create_access_token,verify_token
from dotenv import load_dotenv
load_dotenv()

app= FastAPI()


GOOGLE_CLIENT_ID= os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET= os.getenv("GOOGLE_CLIENT_SECRET")
SECRET_KEY = os.getenv("SECRET_KEY", "random_session_secret")

app.add_middleware(
    SessionMiddleware,
    secret_key=os.getenv("SECRET_KEY")
)


oauth = OAuth()

oauth.register(
        name="google",
        client_id=os.getenv("GOOGLE_CLIENT_ID"),
        client_secret=os.getenv("GOOGLE_CLIENT_SECRET"),
        server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
        client_kwargs={"scope": "openid email profile"}
) 

@app.get("/login/")
async def login(request: Request):
    redirect_uri = request.url_for("auth_callback")
    print("Redirect URI being sent:", redirect_uri)
    return await oauth.google.authorize_redirect(
        request,
        redirect_uri,
        prompt="select_account"
        )

@app.get("/auth_callback", name="auth_callback")
async def auth_callback(request: Request,response:Response):
    
    token = await oauth.google.authorize_access_token(request)

    user_info = await oauth.google.userinfo(token=token)

    email = user_info["email"]

    existing_user = await collection.find_one({"email": email})
    if not existing_user:
        # Create new user
        new_user = {
            "email": email,
            "name": user_info.get("name"),
            "google_id": user_info["sub"],
            "auth_provider": "google"
        }

        await collection.insert_one(new_user)

    refresh_token = create_refresh_token({"sub": email})
    access_token = create_refresh_token({"sub": email})

    response.set_cookie(
        key="refresh_token",       # cookie name
        value=refresh_token,      # JWT token
        httponly=True,            # JS cannot read it
        secure=True,              # only over HTTPS
        samesite="strict",        # prevents CSRF attacks
    )

    return {
        "message": "Login successful",
        "email": email,
        "name": user_info.get("name"),
        "google_id":user_info["sub"],
        "access_token":access_token,
        "token_type": "bearer"

    }

@app.post("/refresh")
async def refresh_token_endpoint(request: Request):

    refresh_token = request.cookies.get("refresh_token")

    if not refresh_token:
        raise HTTPException(status_code=401, detail="Missing refresh token")

    payload = verify_token(refresh_token)
    email = payload.get("sub")

    new_access_token = create_access_token({"sub": email})

    return {
        "access_token": new_access_token,
        "token_type": "bearer"
    }

    
