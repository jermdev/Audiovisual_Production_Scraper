from src.model.Show import Show
from datetime import datetime

def build_report_message(
    encontrados: list[Show],
    execute_time: float,
    intentos: int,
    type_show: str
) -> str:
    tasa_exito = (len(encontrados) / intentos * 100) if intentos > 0 else 0
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M")

    if len(encontrados) == 0:
        status_icon = "❌"
        status_text = "Sin resultados"
    elif tasa_exito < 50:
        status_icon = "⚠️"
        status_text = "Resultados parciales"
    else:
        status_icon = "✅"
        status_text = "Ejecución exitosa"

    titulos = "\n".join(f"• {s.title}" for s in encontrados[:10])
    if len(encontrados) > 10:
        titulos += f"\n_...y {len(encontrados) - 10} más_"

    message = (
        f"{status_icon} *Reporte de Scraper* — {status_text}\n"
        f"_{fecha}_\n"
        f"\n"
        f"*Tipo:* {type_show}\n"
        f"*Duración configurada:* {execute_time:.0f}s\n"
        f"*Intentos realizados:* {intentos}\n"
        f"*Encontrados:* {len(encontrados)}\n"
        f"*Tasa de éxito:* {tasa_exito:.1f}%\n"
    )

    if titulos:
        message += f"\n*Títulos registrados:*\n{titulos}\n"

    return message