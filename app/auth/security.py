import secrets
import hashlib
import base64

def generate_state():
    state = secrets.token_urlsafe(32)
    return state

def generate_code_verifier()->str:
    return secrets.token_urlsafe(32)

def generate_code_challenge(code_verifier: str)->str:
    digest = hashlib.sha256(code_verifier.encode()).digest()
    challenge = base64.urlsafe_b64encode(digest).decode().rstrip("=")
    return challenge