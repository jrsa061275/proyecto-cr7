from config import API_KEY, API_HOST

# URL base armada con host desde el archivo .env
BASE_URL = f"https://{API_HOST}/v3"

# Headers obligatorios para autenticarte
HEADERS  = {
    "X-RapidAPI-Key": API_KEY,
    "X-RapidAPI-Host": API_HOST
}