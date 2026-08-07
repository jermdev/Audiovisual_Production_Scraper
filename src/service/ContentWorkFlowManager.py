from src.service.AnalisisPage import analisisPage
from src.model.Show import Show
from src.utils.listener_time import ListenerTime
from src.service.NotificacionService import NotificacionService
from src.utils.report import build_report_message
from src.config.telegram_settings import BOT_TOKEN, CHAT_ID
from src.service.MessengerTelegram import MessengerTelegram
from src.service.RegistrarMovieService import RegistrarMovieService

async def ContentWorkFlowManager(max_duration_seconds: float | None = None, TypeShow: str = "movie"):

    if not max_duration_seconds:
        max_duration_seconds = 60
    execute_time = max_duration_seconds

    time_listener = ListenerTime(execute_time)
    
    intentos = 0
    encontrados: list[Show] = []
    registrar_service = RegistrarMovieService()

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

            try:
                registro = await registrar_service.registrar_show(show_responst)
                print(f"Registro de película: {registro}")
            except Exception as exc:
                print(f"Error registrando película: {exc}")

    print(
        f"\n⏱️ Ciclo terminado. Tiempo agotado: {time_listener.tiempo_agotado()}. "
        f"Intentos: {intentos}. Encontrados: {len(encontrados)}."
    )

    #Enviar reporte
    print("Token:", BOT_TOKEN, "Chat ID:", CHAT_ID)
    notificacionService = NotificacionService(MessengerTelegram(BOT_TOKEN, CHAT_ID))
    message = build_report_message(encontrados=encontrados, execute_time=execute_time, intentos=intentos, type_show=TypeShow)

    if BOT_TOKEN is not None and CHAT_ID is not None:
        try:

            result = await notificacionService.sendMessage(body=message)
            print(f"Reporte enviado: result={result}")
            # print("notificación enviada")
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