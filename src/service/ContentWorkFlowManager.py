from src.service.AnalisisPage import analisisPage
from src.model.Show import Show
from src.utils.listener_time import ListenerTime
from src.service.NotificacionService import NotificacionService
from src.utils.report import build_report_message
from src.config.sender_addressee_confing import SENDER, ADDRESSEE

async def ContentWorkFlowManager(max_duration_seconds: float | None = None, TypeShow: str = "movie"):

    if not max_duration_seconds:
        max_duration_seconds = 60
    execute_time = max_duration_seconds

    time_listener = ListenerTime(execute_time)
    
    intentos = 0
    encontrados: list[Show] = []

    while not time_listener.tiempo_agotado():
        intentos += 1
        show_responst = await analisisPage(TypeShow)
        print("intento:", intentos)
        print(show_responst)

        if show_responst:

            encontrados.append(show_responst)
            print(
                f'\n✅ Pelicula: {show_responst.title}, categorias: {show_responst.categorys}, '
                f'descripcion: {show_responst.description}, url: {show_responst.get_stream_url()}'
            )
        
            # registrar el show responst

    print(
        f"\n⏱️ Ciclo terminado. Tiempo agotado: {time_listener.tiempo_agotado()}. "
        f"Intentos: {intentos}. Encontrados: {len(encontrados)}."
    )

    #Enviar reporte
    notificacionService = NotificacionService()

    message = build_report_message(encontrados=encontrados, execute_time=execute_time, intentos=intentos, type_show=TypeShow)

    if SENDER is not None and ADDRESSEE is not None:
        try:
            notificacionService.sendMessage(sender=SENDER, addressee=ADDRESSEE, body=message)
            print("notificación enviada")
        except Exception as e:
            print(f"Error al enviar reporte: {e}")
    else :
        print ("Error al enviar reporte")

    return {
            "tiempo_agotado": time_listener.tiempo_agotado(),
            "intentos": intentos,
            "total_encontrados": len(encontrados),
            "encontrados": [m.title for m in encontrados],
    }