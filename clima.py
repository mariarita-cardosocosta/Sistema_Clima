# Importando a Biblioteca  para as requisições HTTP
import requests

#Importando configurações do API
from config import API_KEY, BASE_URL

#Função para consultar o clima da cidade
def buscar_clima(cidade):

# Parametros enviados para API
    parametros = {
        "key": API_KEY,
        "q": cidade,
        "lang": "pt"
    }

    try:
    # Fazendo requisição GET para o API
        resposta = requests.get(
            BASE_URL,
            params=parametros,
            timeout=5
    )

        resposta.raise_for_status()
        # Convertendo resposta da API para o formato do JSON
        dados = resposta.json() 

        # Retorna os dados do clima
        return dados
    
    # Tratamento de erro e execução de conexão

    except requests.exceptions.ConnectionError:
     print("Erro de conexão.")
    except requests.exceptions.Timeout:
        print("Tempo esgotado.")
    except requests.HTTPError:
        print("Erro HTTP.")
    except Exception as erro:
        print(f"Erro inesperado: {erro}")

        return None
    
# Função para exibir os dados climáticos
def exibir_cidade(dados): 
     # verifica se os dados existem ou tem
        if dados is None:
            return
        print("=" * 60)

        print(f"🚩 Cidade: {dados['location']['name']}")

        print(f"🗺️  Região: {dados['location']['region']}")
        
        print(f"🔖 País: {dados['location']['country']}")

        print(f"🌡️  Temperatura: {dados['current']['temp_c']}°C")

        print(f"🥵 Sensação Térmica: {dados['current']['feelslike_c']}°C")

        print(f"💧 Umidade {dados['current']['humidity']}%")

        print("=" * 60)

# Função para salvar histórico em txt(em texto)
def salvar_historico(dados):
    # Abre o arquivo txt usando função de manipulação de dados "a"
        with open("historico.txt", "a", encoding="utf-8") as arquivo:
         arquivo.write(
            f" {dados['location']['name']} -"
            f" {dados['current']['temp_c']} °C\n"
         )