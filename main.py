import customtkinter
import requests
from pegar_cotacao import pegar_cotacao
from pegar_listas import pegar_listas


# criar e configurar a janela

customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme("dark-blue")
janela = customtkinter.CTk()
janela.geometry("500x500")


# criar os botões, textos e outros elementos

combinacoes, moedas, siglas = pegar_listas()

titulo = customtkinter.CTkLabel(janela, text="Conversor de Moedas", font=("",20))
texto_moeda_origem = customtkinter.CTkLabel(janela, text="Selecione a moeda de origem")
texto_moeda_destino = customtkinter.CTkLabel(janela, text="Selecione a moeda de destino")

campo_moeda_origem = customtkinter.CTkOptionMenu(janela, values=siglas) 
campo_moeda_destino = customtkinter.CTkOptionMenu(janela, values=siglas)

resposta = customtkinter.CTkLabel(janela, text="")


def conversao():
    moeda1 = campo_moeda_origem.get()
    moeda2 = campo_moeda_destino.get()
    texto = f"{moeda1}-{moeda2}"

    if moeda1 == moeda2:
        resposta.configure(text="Selecione moedas diferentes")

    elif texto not in combinacoes:
        resposta.configure(text="Combinação não disponível para conversão")

    else:
        try:
            resposta.configure(text=f"{pegar_cotacao(moeda1, moeda2)}")
            
        except requests.exceptions.RequestException:
            resposta.configure(text="Erro de conexão. Tente novamente.")
            # trata caso mais comum (sem internet)
            

botao_converter = customtkinter.CTkButton(janela, text="Converter", command=conversao)


especificacoes = customtkinter.CTkScrollableFrame(janela)  # isso cria uma "sub" janela

for item in moedas:
    texto_moeda = customtkinter.CTkLabel(especificacoes, text=item)
    texto_moeda.pack()     # aqui o pack fica separado do restante



# colocar todos os elementos na tela

titulo.pack(padx=10, pady=10)
texto_moeda_origem.pack(padx=10, pady=10)
campo_moeda_origem.pack(padx=10)
texto_moeda_destino.pack(padx=10, pady=10)
campo_moeda_destino.pack(padx=10)
botao_converter.pack(padx=10, pady=10)
resposta.pack(padx=10)
especificacoes.pack(padx=10, pady=10)


# rodar a janela

janela.mainloop()
