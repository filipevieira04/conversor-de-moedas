# Conversor de Moedas

Este repositório contém um conversor de moedas com interface gráfica, que consulta a cotação atual entre duas moedas escolhidas pelo usuário.

Este programa foi feito na linguagem Python.

## Como rodar o projeto

1. Instale o [Python](https://www.python.org/downloads/) 3.8 ou superior.
2. Abra o terminal na pasta do projeto (onde estão os arquivos `main.py`, `pegar_cotacao.py` e `pegar_listas.py`).
3. Instale as dependências do programa:

```bash
python -m pip install customtkinter requests
```

4. Execute o programa:

No Windows:

```bash
python main.py
```

No Linux ou macOS, se necessário, use `python3`:

```bash
python3 main.py
```

**Observações:**

* É necessário ter conexão com a internet, pois o programa busca as moedas e as cotações em uma API online.
* No Linux, caso apareça um erro relacionado ao `tkinter`, instale-o com `sudo apt install python3-tk` (Ubuntu/Debian).

## Como usar

1. Ao abrir o programa, selecione a **moeda de origem** no primeiro menu.
2. Selecione a **moeda de destino** no segundo menu.
3. Clique em **Converter**.
4. A cotação aparece logo abaixo do botão.
5. Na parte de baixo da janela há uma lista com a sigla e o nome de todas as moedas disponíveis.

## Como funciona o programa

* A interface foi feita com a biblioteca [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter), em modo escuro.

* As cotações e a lista de moedas vêm da [AwesomeAPI](https://docs.awesomeapi.com.br/api-de-moedas).

* O valor mostrado é a cotação de compra (`bid`) de 1 unidade da moeda de origem em relação à moeda de destino.

* O programa avisa o usuário nos seguintes casos:
  * quando as duas moedas selecionadas são iguais;
  * quando a combinação escolhida não está disponível na API;
  * quando ocorre um erro de conexão ao buscar a cotação.

## Estrutura do projeto

* `main.py`: cria a janela, os botões e os textos, e controla a conversão;

* `pegar_listas.py`: busca na API as moedas e as combinações disponíveis para conversão;

* `pegar_cotacao.py`: busca na API a cotação entre duas moedas.
