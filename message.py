from dotenv import load_dotenv
import os
import asyncio
from playwright.async_api import async_playwright
load_dotenv("data.env")
CONTACTO = os.getenv("CONTACTO")
MENSAJE = os.getenv("MENSAJE")
async def main():
    # check env variables
    if not CONTACTO or not MENSAJE:
        print("no definiste bien el contacto o el mensaje")
        return
    async with async_playwright() as p:
        # launch browser
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()
        # open whatsapp web
        await page.goto("https://web.whatsapp.com")
        print("escanea el qr y presiona enter")
        input()
        # search contact
        search_selector = 'div[contenteditable="true"][data-tab="3"]'
        await page.wait_for_selector(search_selector)
        await page.fill(search_selector, CONTACTO)
        # select contact
        await page.wait_for_selector(f"text={CONTACTO}")
        await page.click(f"text={CONTACTO}")
        # write message
        msg_selector = 'div[aria-placeholder="Escribe un mensaje"]'
        await page.wait_for_selector(msg_selector)
        await page.fill(msg_selector, MENSAJE)
        # send message
        await page.keyboard.press("Enter")
        print("mensaje enviado")
        # wait and close
        await page.wait_for_timeout(1500)
        await browser.close()
if __name__ == "__main__":
    asyncio.run(main())
