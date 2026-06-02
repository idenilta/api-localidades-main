from fastapi import Security, HTTPException, status
from fastapi.security.api_key import APIKeyHeader

# Define que a chave vem no header "X-API-Key"
API_KEY_NAME = "X-API-Key"
api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=False)

# Chaves válidas (podes ter mais do que uma)
VALID_API_KEYS = {
    "stp-localidades-2025-key",   # chave principal
    "stp-dev-key-teste123"        # chave de desenvolvimento
}

async def verify_api_key(api_key: str = Security(api_key_header)):
    """Verifica se a API Key fornecida é válida"""
    if api_key is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="API Key em falta. Inclua o header: X-API-Key"
        )
    if api_key not in VALID_API_KEYS:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="API Key inválida ou sem permissão"
        )
    return api_key