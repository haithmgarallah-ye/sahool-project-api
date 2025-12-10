from pydantic import BaseModel, EmailStr
from typing import Optional

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
class TokenData(BaseModel):
    username: Optional[str] = None
    tenant_id: Optional[str] = None
    sub: Optional[str] = None   # OPTIONAL: to match TokenPayload usage


class TokenPayload(BaseModel):
    sub: str | None = None


class LoginRequest(BaseModel):
    email: EmailStr
    password: str