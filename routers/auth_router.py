from fastapi import APIRouter, HTTPException, status
from supabase_auth import UserResponse
from database import supabase
from models.user_model import (
    UserRegister,
    UserLogin,
    UserActionResponse
)
from security import (
    hash_password,
    verify_password
)

router = APIRouter(
    prefix='/auth',
    tags=["Auth"]
)


@router.post(
    '/register',
    response_model=UserActionResponse,
    status_code=status.HTTP_201_CREATED
)
def register_user(user: UserRegister):
    normalized_email = (
        str(user.email)
        .strip()
        .lower()
    )
    try:
        existing_user_response = (
            supabase
            .table("users")
            .select("id")
            .eq("email", normalized_email)
            .execute()
        )
    except Exception as error:
        print("Registration error:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to register user"
        )
    if existing_user_response.data:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already exists"
        )
    try:
        hashed_password = hash_password(user.password)
    except Exception as error:
        print("Hashing error:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to register user"
        )
    user_data = {
        "full_name": user.full_name.strip(),
        "email": normalized_email,
        "password_hash": hashed_password,
        "role": "user",
        "is_active": True
    }
    try:
        created_user_response = (
            supabase
            .table("users")
            .insert(user_data)
            .select("id , full_name, email, role, is_active, created_at")
            .execute()
        )
    except Exception as error:
        print("Registration error:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="unable to register user"
        )
    if not created_user_response.data:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to create user"
        )
    return {
        "message": "Registration successfull",
        "user": created_user_response.data[0]
    }