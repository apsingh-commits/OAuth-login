from fastapi import FastAPI ,HTTPException
from models import User
from database import collection 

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