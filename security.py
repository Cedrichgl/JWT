# auth.py
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext

# Clé secrète pour signer les tokens (à mettre dans .env plus tard)
SECRET_KEY = "une_cle_secrete_tres_longue"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Le "moteur" de hashage
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# --- MOT DE PASSE ---

def hash_password(password: str) -> str:
    """Transforme 'MonMotDePasse' en '$2b$12$abc...' """
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Compare le mot de passe entré avec le hash stocké en BDD"""
    return pwd_context.verify(plain_password, hashed_password)


# --- JWT ---

def create_access_token(data: dict) -> str:
    """Génère un JWT à partir de données (ex: l'email)"""
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def verify_token(token: str) -> str:
    """Vérifie un JWT et retourne l'email s'il est valide"""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email = payload.get("sub")
        if email is None:
            raise ValueError("Token invalide")
        return email
    except JWTError:
        raise ValueError("Token invalide ou expiré")