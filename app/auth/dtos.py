from pydantic import BaseModel

class UserSchema(BaseModel):
        email:str
        username:str
        password:str



class LoginSchema(BaseModel):
        username:str  
        password:str
        
