from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr
from typing import List, Optional
import uvicorn

# Initialize App
app = FastAPI(title="User Registration API")

# --- 1. Data Models (Pydantic) ---
# This ensures the user sends the correct data format
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    username: str
    email: EmailStr
    message: str

# --- 2. Mock Database ---
# In a real app, replace this with a database connection (e.g., MongoDB, Postgres)
fake_users_db = []

# --- 3. Helper Functions ---
def get_user_by_email(email: str):
    for user in fake_users_db:
        if user["email"] == email:
            return user
    return None

# --- 4. API Endpoints ---

@app.get("/")
def read_root():
    return {"status": "active", "message": "API is running. Go to /docs to test."}

@app.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register_user(user: UserCreate):
    # Check if user already exists
    if get_user_by_email(user.email):
        raise HTTPException(
            status_code=400, 
            detail="Email already registered"
        )

    # In a real app, hash the password here before saving!
    # e.g., hashed_pw = bcrypt.hash(user.password)
    
    new_user = {
        "username": user.username,
        "email": user.email,
        "password": user.password  # Warning: Storing plain text password for demo only
    }
    
    # Save to mock database
    fake_users_db.append(new_user)
    
    return {
        "username": new_user["username"],
        "email": new_user["email"],
        "message": "User registered successfully"
    }

# Entry point for local testing
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)