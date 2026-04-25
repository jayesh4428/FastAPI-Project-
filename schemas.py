from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

# User Schemas
class UserCreate(BaseModel):
    name: str
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    
    class Config:
        from_attributes = True

class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

# Client Schemas
class ClientCreate(BaseModel):
    client_name: str

class ClientUpdate(BaseModel):
    client_name: str

class ProjectBasic(BaseModel):
    id: int
    project_name: str
    
    class Config:
        from_attributes = True

class ClientResponse(BaseModel):
    id: int
    client_name: str
    created_by: int
    created_at: datetime
    created_by_user: Optional[str] = None
    projects: List[ProjectBasic] = []
    
    class Config:
        from_attributes = True

# Project Schemas
class ProjectCreate(BaseModel):
    project_name: str
    client_id: int
    users: List[int]

class ProjectUserInfo(BaseModel):
    id: int
    name: str
    email: str
    
    class Config:
        from_attributes = True

class ClientInfo(BaseModel):
    id: int
    client_name: str
    
    class Config:
        from_attributes = True

class ProjectResponse(BaseModel):
    id: int
    project_name: str
    client_id: int
    client: ClientInfo
    users: List[ProjectUserInfo]
    
    class Config:
        from_attributes = True