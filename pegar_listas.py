import requests

BASE = "https://economia.awesomeapi.com.br/json"


def pegar_listas():

    # Combinações: {"USD-BRL": "Dólar Americano/Real Brasileiro", ...}
    listas_combinacoes = requests.get(f"{BASE}/available", timeout=10).json()
    combinacoes = list(listas_combinacoes.keys())          
    # ["AED-BRL", "USD-BRL", ...]

    # Moedas: {"BRL": "Real Brasileiro", "USD": "Dólar Americano", ...}
    lista_moedas = requests.get(f"{BASE}/available/uniq", timeout=10).json()
    moedas = [f"{chave}: {conteudo}" for chave, conteudo in lista_moedas.items()]
    # ["BRL: Real Brasileiro", "USD: Dólar Americano", ...]

    siglas = []
    for nome in lista_moedas:
        siglas.append(nome.split(":")[0])

    return combinacoes, moedas, siglas