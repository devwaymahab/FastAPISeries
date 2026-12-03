from fastapi import Header, HTTPException, status


def verify_token(
    auth_token: str | None = Header(default=None)
):
    
    print("Received Authorization:", repr(auth_token))
    if auth_token is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authorization header is missing"
        )
        
    if auth_token != "Bearer secret123":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication token"
        )
        
    return {
        "username": "admin",
        "role": "admin"
    }