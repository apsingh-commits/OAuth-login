from fastapi import FastAPI ,HTTPException
from models import User
from database import collection
import os
# from utils import create_access_token

app= FastAPI()

@app.post("/users")
async def create_User(user:User):
    try:
      new_user = await collection.insert_one(user.model_dump())
      return{
          "id": str(new_user.inserted_id), 
          "message":"user added sucessfully"
       } 
    except Exception as e:
       raise HTTPException(status_code=500,detail=str(e))
    

@app.get("/users/{user_id}")
async def get_user_by_id(user_id:int):
    try:
       get_user = await collection.find_one({"user_id":user_id, "status": 1 })
       if get_user:
          get_user["_id"] = str(get_user["_id"])
          return get_user
       raise HTTPException(status_code=404,detail="user not found")
    except Exception as e:
       raise HTTPException(status_code=500,detail=str(e))
    

@app.put("/users/{user_id}")
async def update_user_by_id(user_id:int, user:User):
   try:
      await collection.update_one({
       "user_id":user_id},
       {"$set":user.model_dump()}
      )
      return {"message":"user updated sucessfully"}
   except Exception as e:
      raise HTTPException(status_code=500,detail= str(e))


@app.delete("/users/{user_id}")
async def delete_user(user_id: int):
    try:
       delete_user = await collection.update_one(
        {"user_id":user_id},
        {"$set":{"status":0}}
        )
       if delete_user.matched_count==0:
        raise HTTPException(status_code=404,detail="user not found")
    
       return {"user deleted successfully"}
    except Exception as e:
       raise HTTPException(status_code=500,detail=str(e))




# @app.post("/signup")
# async def signup(user:User):
#     existing_user = await collection.find_one({"email":user.email})
#     if existing_user:
#         return {"message":"user already existed"}
    
#     new_user = await collection.insert_one(user.model_dump())
#     return str(new_user.inserted_id)



# @app.post("/signin")
# async def sign_in(user:User):
#     user = await collection.find_one({
#         "email":user.email,
#        "password": user.password
#     })
    
#     if not user:
#         return {"message":"User not found"}
    
#     user["_id"] = str(user["_id"])

#     token = create_access_token({
#             "user_id":user["_id"],
#             "email":user["email"]
#         })
#     return {"user":user,"access_token": token}

