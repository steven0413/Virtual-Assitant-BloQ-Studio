from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import chatbot, documents

app = FastAPI(
    title="Document Intelligence & Chatbot Service",
    version="0.1.0",
    description="Monolito modular — MVP AI-first para automatización conversacional y gestión de documentos."
)

# Configuración de CORS para permitir peticiones locales desde Swagger
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registrar routers
app.include_router(chatbot.router)
app.include_router(documents.router)

@app.get("/health", tags=["health"])
async def health_check():
    return {"status": "healthy", "service": "Bloq Studio Core Monolith"}