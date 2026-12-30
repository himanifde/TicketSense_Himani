from fastapi import FastAPI

#Create our application
app= FastAPI(
    title= "TicketSense",
    description="AI Powered customer query resolution",
    version="0.1.0"

)

#First endpoint
@app.get("/")
def home():
    return {
        "application": "TicketSense",
        "message": "Welcome to TicketSense",
        "status": "running"
    }

# Health check endpoint
@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
