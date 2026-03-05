from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# --- EL PASE VIP (CORS) ---
# Esto le dice a tu compu: "Deja entrar las peticiones de cualquier página web"
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

ARCHIVOS_PEDIDOS = "Trabajo_Final/historial_ventas.txt"

# 1. Ruta para ver el menú
@app.get("/")
def ver_menu_web():
    return {
        "mensaje": "Bienvenido a la Máquina de Café Web",
        "menu": {
            "1": "Cafe Americano",
            "2": "Cafe con Leche",
            "3": "Capuchino",
            "4": "Latte"
        }
    }

# 2. Ruta para recibir el pedido del botón web
@app.post("/pedir/{opcion}")
def registrar_pedido_web(opcion: str):
    cafes = {
        "1": "Cafe Americano",
        "2": "Cafe con Leche",
        "3": "Capuchino",
        "4": "Latte"
    }
    
    if opcion in cafes:
        cafe_seleccionado = cafes[opcion]
        # Guardamos en TU mismo archivo txt
        with open(ARCHIVOS_PEDIDOS, "a", encoding="utf-8") as archivo:
            archivo.write(cafe_seleccionado + "\n")
        
        return {"exito": True, "mensaje": f"¡Se preparó tu {cafe_seleccionado}!"}
    else:
        return {"exito": False, "error": "Opción no válida"}

# 3. Ruta para que la web lea el historial
@app.get("/historial")
def ver_historial_web():
    try:
        with open(ARCHIVOS_PEDIDOS, "r", encoding="utf-8") as archivo:
            ventas = archivo.readlines()
            # Limpiamos los saltos de línea de tu txt para enviarlos a la web
            ventas_limpias = [venta.strip() for venta in ventas]
            return {"historial": ventas_limpias}
    except FileNotFoundError:
        return {"historial": [], "mensaje": "Aún no hay ventas."}
    
if __name__ == "__main__":
    import uvicorn 
    uvicorn.run ("api:app", host= "127.0.0.1", port= 8000, reload= True)
