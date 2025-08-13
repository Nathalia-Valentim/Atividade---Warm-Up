import requests

try:
    url_localizacao = f"http://api.ipstack.com/check?access_key=c8707987ed7d12e97cae3393e0ba1d81" # obter localização pelo ipstack
    localizacao = requests.get(url_localizacao).json()
    
    # verificar se latitude e longitude funcionam
    if "latitude" not in localizacao or "longitude" not in localizacao:
        raise ValueError("Não foi possível obter a localização.")

    lat = localizacao["latitude"]
    lon = localizacao["longitude"]
    cidade = localizacao["city"]
    estado = localizacao["region_code"]

    # obter a temperatura considerando a localização (latitude e longitude)
    url_tempo = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&units=metric&lang=pt_br&appid=9afc994cd505e21312e240b488a5c81b"
    tempo = requests.get(url_tempo).json()

    temperatura = round(tempo["main"]["temp"])

    print(f"Localização atual: {cidade}, {estado}") # imprime a cidade usando as informações do ipstack
    print(f"Temperatura atual: {temperatura}°C") # imprime a temperatura usando as informações do openweathermap

# tratar os erros
except requests.exceptions.RequestException as e:
    print("Ocorreu um erro na conexão com as API's")
except ValueError as ve: 
    print("Erro nos dados recebidos", ve)
except Exception as ex:
    print("Erro inesperado:", ex)