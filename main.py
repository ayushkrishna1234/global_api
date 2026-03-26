from fastapi import FastAPI, HTTPException
import httpx # This is the library that "calls" other websites

app = FastAPI(title="GlobalExchange API")

# A public API that gives free exchange rates
EXCHANGE_URL = "https://open.er-api.com/v6/latest/USD"

@app.get("/")
def home():
    return {"message": "Currency Converter is Online"}

@app.get("/convert/{currency_code}")
async def get_exchange_rate(currency_code: str):
    currency_code = currency_code.upper()
    
    # We use httpx to fetch data from the internet
    async with httpx.AsyncClient() as client:
        response = await client.get(EXCHANGE_URL)
        
    if response.status_code != 200:
        raise HTTPException(status_code=500, detail="Could not fetch rates")
    
    data = response.json()
    rates = data.get("rates", {})
    
    if currency_code not in rates:
        raise HTTPException(status_code=404, detail="Currency code not found")
    
    return {
        "base": "USD",
        "target": currency_code,
        "rate": rates[currency_code],
        "last_updated": data.get("time_last_update_utc")
    }