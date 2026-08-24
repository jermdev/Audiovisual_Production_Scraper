import sys
import os
import asyncio

# --- INICIO DE LA SOLUCIÓN DEL PATH ---
# Esto calcula la ruta de tu proyecto (Python-Consultas) y se la enseña a Python
ruta_raiz = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(ruta_raiz)
# --- FIN DE LA SOLUCIÓN ---

# Ahora Python ya sabe qué es 'src' y la importación no fallará
from src.service.UpdateMoviesMediaUrl import UpdateMoviesUrl

async def main():
    await UpdateMoviesUrl()
    print("Programa Terminado")   

if __name__ == "__main__":
    asyncio.run(main())