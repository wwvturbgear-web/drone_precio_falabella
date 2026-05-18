import requests
from bs4 import BeautifulSoup
import time

TOKEN = "8885650493:AAFjpkSRQrGs8azCwrHkAQg0139D_TR3jiA"
CHAT_ID = "5514656131"
URL_PRODUCTO = "https://www.falabella.com.pe/falabella-pe/product/152372580/drone-dji-mini-5-pro-fly-more-combo-plus-con-control-dji-rc-2/152372581"
PRECIO_OBJETIVO = 5500 #Te aviso cuando baje de s/ 5500.Cambia este valor.

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebkit/537.36 (KHTML, like Gecko)Chrome/120.0.0.0 Safari/537.36",
    "Accept-Languaje": "es-PE,es;q=0.9"
}
def enviar_mensaje(texto):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID,"text": texto, "parse_mode": "HTML"}
    requests.post(url, data=data)

def obtener_precio():
    res = requests.get(URL_PRODUCTO, headers=HEADERS, timeout=15)
    res.raise_for_status()
    soup = BeautifulSoup(res.text, "html.parser")
    #busca el precio actual en falabella PE
    precio_tag = soup.find("span", class_="copy10")
    if not precio_tag:
        raise Exception("No se encontró el precio. la página pudo cambiar.")
    
    precio_texto = precio_tag.text.strip()
    #convierte "s/ 5.599" a 5599.0
    precio = float(precio_texto.replace("s/", "").replace(".", "").replace(".", ".").strip())
    return precio
def main():
    enviado = False
    enviar_mensaje("✅ <b>Bot iniciado</b>\nMonitoreando <b>DJI Mini 5 Pro Fly More Combo</b>\nRevisando cada 10 min")
    
    while True:
        try:
            precio = obtener_precio()
            print(f"Precio actual: S/{precio}")

            if precio <= PRECIO_OBJETIVO and not enviado:
                mensaje = f"""🚨 <b>¡Bajó el precio del DJI Mini 5 Pro!</b> 🚨
━━━━━━━━━━━━━━━
💰 Precio actual: <b>S/{precio:,.0f}</b>
🎯 Tu objetivo: <b>S/{PRECIO_OBJETIVO:,.0f}</b>
━━━━━━━━━━━━━━━
<a href="{URL_PRODUCTO}">Comprar en Falabella</a>"""
                enviar_mensaje(mensaje)
                enviado = True
                print("Alerta enviada")

            elif precio > PRECIO_OBJETIVO:
                enviado = False #Resetea para avisar de nuevo si vuelve a bajar
            time.sleep(600) #600s = 10 minutos
        except Exception as e:
            print(f"Error: {e}")
            enviar_mensaje(f"Error revisando precio: <code>{e}</code>")
            time.sleep(60)
    if __name__== "_main_":
        main()
