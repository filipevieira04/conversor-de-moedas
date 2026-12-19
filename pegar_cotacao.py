import requests

def pegar_cotacao(moeda_origem, moeda_destino):
    link = f"https://economia.awesomeapi.com.br/json/last/{moeda_origem}-{moeda_destino}"
    requisicao = requests.get(link, timeout=10)

    cotacao = requisicao.json()[f"{moeda_origem}{moeda_destino}"]["bid"]
    return cotacao
