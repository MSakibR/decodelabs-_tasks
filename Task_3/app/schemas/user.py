from pydantic import BaseModel, ConfigDict, EmailStr, Field

class UserCreate(BaseModel):
    """
    Request schema for user registration.
    """

    name: str = Field(
        min_length=2,
        max_length=100,
    )

    email: EmailStr

    password: str = Field(
        min_length=8,
        max_length=128,
    )


class UserResponse(BaseModel):
    """
    Public representation of a user.
    """

    id: int
    name: str
    email: EmailStr
    role: str

    model_config = ConfigDict(
        from_attributes=True,
    )


class Token(BaseModel):
    """
    JWT authentication response.
    """

    access_token: str
    token_type: str


class TokenData(BaseModel):
    """
    Data extracted from a JWT token.
    """

    user_id: int
