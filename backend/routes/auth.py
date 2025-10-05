from fastapi import APIRouter, HTTPException, Depends
from motor.motor_asyncio import AsyncIOMotorClient
from datetime import datetime
import os
from bson import ObjectId

from models.user import User, UserCreate, UserLogin, UserResponse
from utils.auth import hash_password, verify_password, create_access_token, get_current_user_id

# Database connection
from database import db

router = APIRouter(prefix="/auth", tags=["authentication"])

@router.post("/register", response_model=dict)
async def register(user_data: UserCreate):
    """Register a new user."""
    # Check if user already exists
    existing_user = await db.users.find_one({"email": user_data.email})
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Hash password
    hashed_password = hash_password(user_data.password)
    
    # Create user document
    user_dict = user_data.dict()
    user_dict["password"] = hashed_password
    user_dict["created_at"] = datetime.utcnow()
    user_dict["is_active"] = True
    
    # Insert user
    result = await db.users.insert_one(user_dict)
    user_dict["_id"] = result.inserted_id
    
    # Create access token
    access_token = create_access_token(data={"sub": str(result.inserted_id)})
    
    # Return user data and token
    user_response = UserResponse(
        id=str(result.inserted_id),
        email=user_dict["email"],
        full_name=user_dict["full_name"],
        phone=user_dict.get("phone"),
        avatar=user_dict.get("avatar"),
        created_at=user_dict["created_at"],
        is_admin=user_dict.get("is_admin", False)
    )
    
    return {
        "user": user_response.dict(),
        "access_token": access_token,
        "token_type": "bearer"
    }

@router.post("/login", response_model=dict)
async def login(user_credentials: UserLogin):
    """Login user."""
    # Find user by email
    user = await db.users.find_one({"email": user_credentials.email})
    if not user:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    # Verify password
    if not verify_password(user_credentials.password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    # Update last login
    await db.users.update_one(
        {"_id": user["_id"]},
        {"$set": {"last_login": datetime.utcnow()}}
    )
    
    # Create access token
    access_token = create_access_token(data={"sub": str(user["_id"])})
    
    # Return user data and token
    user_response = UserResponse(
        id=str(user["_id"]),
        email=user["email"],
        full_name=user["full_name"],
        phone=user.get("phone"),
        avatar=user.get("avatar"),
        created_at=user["created_at"],
        last_login=user.get("last_login"),
        is_admin=user.get("is_admin", False)
    )
    
    return {
        "user": user_response.dict(),
        "access_token": access_token,
        "token_type": "bearer"
    }

@router.get("/profile", response_model=UserResponse)
async def get_profile(current_user_id: str = Depends(get_current_user_id)):
    """Get current user profile."""
    try:
        user = await db.users.find_one({"_id": ObjectId(current_user_id)})
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        return UserResponse(
            id=str(user["_id"]),
            email=user["email"],
            full_name=user["full_name"],
            phone=user.get("phone"),
            avatar=user.get("avatar"),
            created_at=user["created_at"],
            last_login=user.get("last_login"),
            is_admin=user.get("is_admin", False)
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))