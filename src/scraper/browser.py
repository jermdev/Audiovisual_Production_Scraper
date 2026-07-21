from playwright.async_api import async_playwright
from src.config import settings

async def create_browser_and_page():
    """
    Crea y devuelve (browser, context, page) listos para usar.
    """
    playwright = await async_playwright().start()
    browser = await playwright.chromium.launch(
        headless=settings.HEADLESS,
        args=settings.BROWSER_ARGS
    )
    device = playwright.devices.get(settings.DEVICE_NAME)
    context = await browser.new_context(**device)
    page = await context.new_page()
    
    # Bloqueo de recursos pesados (imágenes, CSS)
    await page.route("**/*.{png,jpg,jpeg,webp,svg,gif}", lambda route: route.abort())
    await page.route("**/*.css", lambda route: route.abort())
    
    return playwright, browser, context, page