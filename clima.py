import requests
import json


url = "https://api.open-meteo.com/v1/forecast?latitude=-46.43&longitude=-67.52&current_weather=true"

try: 
    print("Consultando el clima en Caleta Olivia...")
    respuesta = requests.get(url)

    respuesta.raise_for_status()

    datos_clima = respuesta.json()


    clima_actual = datos_clima["current_weather"]
    temperatura = clima_actual["temperature"]
    viento = clima_actual["windspeed"]

    resultado_estructurado = {
        "ciudad" : "Caleta Olivia",
        "temperatura_celsius" : temperatura,
        "viento_kmh" : viento
    }

    with open("reporte_clima.json", "w") as archivo:
        json.dump(resultado_estructurado, archivo, indent=4)

    print("Los datos estructurados se guardaron en 'reporte_clima.json'.")
    print(f"Actualmente hacen {temperatura}°C de temperatura")

except requests.exceptions.RequestException as error:
    print(f"Ocurrió un error al conectar con la API: {error}")