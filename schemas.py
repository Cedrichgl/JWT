from pydantic import BaseModel, EmailStr, ConfigDict


# Ce qu'on recoit quand l'utilisateur s'inscrit 
class UserCreate(BaseModel):
    email: EmailStr
    password: str


# Ce qu'on renvoie après la connexion de l'itilisateur (Jamais le mdp)
class Token(BaseModel):
    acces_token: str
    token_type: str


# Ce qu'on lit depuis la base de données
class UserOut(BaseModel):
    id: int
    Email: EmailStr
    
    model_config = ConfigDict(from_attributes=True)


