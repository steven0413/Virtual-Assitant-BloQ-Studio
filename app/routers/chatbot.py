from fastapi import APIRouter
from app.schemas.models import WebhookMessage

router = APIRouter(prefix="/api/v1/chatbot", tags=["Chatbot MVP"])

# Memoria temporal de sesión para el MVP
user_sessions = {}

@router.post("/webhook")
async def receive_message(data: WebhookMessage):
    phone = data.sender_phone
    text = data.message_text.lower().strip()
    
    if phone not in user_sessions:
        user_sessions[phone] = {"step": "MENU_INICIAL"}
    
    current_step = user_sessions[phone]["step"]
    response = ""
    
    if current_step == "MENU_INICIAL":
        if any(keyword in text for keyword in ["hola", "precio", "info", "servicio"]):
            response = (
                "¡Hola! Soy el asistente virtual de 🏢 **Bloq Studio**. "
                "¿Qué servicio te interesa consultar hoy?\n\n"
                "1️⃣ Fotografía y Videografía\n"
                "2️⃣ Alquiler de Espacio / Equipos\n"
                "3️⃣ Servicio de Fotógrafo Profesional"
            )
            user_sessions[phone]["step"] = "ESPERANDO_SELECCION"
        else:
            response = "¡Hola! Escribe 'Hola' para ver los servicios disponibles en Bloq Studio."
            
    elif current_step == "ESPERANDO_SELECCION":
        if "1" in text or "foto" in text or "video" in text:
            user_sessions[phone]["service"] = "Foto y Video"
            user_sessions[phone]["step"] = "RECOLECTANDO_DATOS"
            response = "Excelente. ¿Cuántas horas estimas de rodaje o cuántas locaciones se van a registrar?"
        elif "2" in text or "alquiler" in text or "espacio" in text:
            user_sessions[phone]["service"] = "Alquiler"
            user_sessions[phone]["step"] = "RECOLECTANDO_DATOS"
            response = "Perfecto. ¿Qué fecha y cuántas horas requieres el espacio o los equipos?"
        elif "3" in text or "fotógrafo" in text:
            user_sessions[phone]["service"] = "Fotógrafo"
            user_sessions[phone]["step"] = "RECOLECTANDO_DATOS"
            response = "Muy bien. ¿La sesión es en el estudio de Bloq Studio o en exteriores?"
        else:
            response = "Por favor, selecciona una opción válida ingresando 1, 2 o 3."
            
    elif current_step == "RECOLECTANDO_DATOS":
        user_sessions[phone]["details"] = text
        service_chosen = user_sessions[phone]["service"]
        
        response = (
            f"✅ ¡Datos recibidos para tu servicio de **{service_chosen}**!\n\n"
            "Un asesor de Bloq Studio revisará la información y se pondrá en contacto contigo muy pronto. ¡Gracias!"
        )
        user_sessions[phone]["step"] = "MENU_INICIAL"
        
    return {"status": "success", "reply": response}