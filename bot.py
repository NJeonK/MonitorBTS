import os
import requests
import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def enviar_telegram(mensaje):
    token = os.getenv('TELEGRAM_TOKEN')
    chat_id = os.getenv('TELEGRAM_CHAT_ID')
    url = f"https://api.telegram.org/bot{token}/sendMessage?chat_id={chat_id}&text={mensaje}"
    requests.get(url)

def revisar_ticketmaster():
    # URL de la fecha específica
    url_evento = "https://www.ticketmaster.com.mx/bts-world-tour-arirang-in-mexico-ciudad-de-mexico-07-05-2026/event/1400642AA1B78268" 
    
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36")
    
    driver = webdriver.Chrome(options=options)
    
    try:
        now = datetime.datetime.now()
        print(f"Ejecución a las: {now}")
        
        driver.get(url_evento)
        import time
        time.sleep(10)
        
        cuerpo = driver.page_source.lower()
        
        # 1. REVISIÓN DE BOLETOS
        if "seleccionar" in cuerpo or "disponible" in cuerpo:
             enviar_telegram(f"🚨 ¡BOLETOS BTS DETECTADOS! Entra ya: {url_evento}")
        else:
            print("Sigue agotado...")
            
        # 2. SEÑAL DE VIDA (Cada 30 min aprox)
        # Como GitHub corre cada 15 min, mandamos señal si el minuto es entre 0-14 o 30-44
        if now.minute < 15 or (now.minute >= 30 and now.minute < 45):
            enviar_telegram(f"🤖 Señal de vida: Sigo monitoreando BTS. Todo agotado por ahora.")

    except Exception as e:
        print(f"Error: {e}")
    finally:
        driver.quit()

if __name__ == "__main__":
    revisar_ticketmaster()
