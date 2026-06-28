from fastapi import FastAPI

app = FastAPI(
    title="AlgoTrade Pro",
    version="1.0.0",
    description="TradingView → Zerodha Algo Trading Platform"
)

@app.get("/")
def root():
    return {"message": "AlgoTrade Pro is running"}

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "AlgoTrade Pro"
    }