import sys
import os
import asyncio

# --- INICIO DE LA SOLUCIÓN DEL PATH ---
ruta_raiz = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if ruta_raiz not in sys.path:
    sys.path.insert(0, ruta_raiz)
# --- FIN DE LA SOLUCIÓN ---

from src.service.UpdateMoviesMediaUrl import UpdateMoviesUrl
from src.config.database.monogo_conexion import close_mongo_client

async def main():
    try:
        await UpdateMoviesUrl()
        print("\n✅ Proceso completado exitosamente.")
    except Exception as e:
        print(f"\n❌ Error durante la ejecución del programa: {e}")
    finally:
        # Cerrar conexiones activas (como el pool de MongoDB)
        close_mongo_client()
        print("🔒 Conexiones cerradas correctamente.")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n⚠️ Proceso interrumpido por el usuario (Ctrl + C).")