import os

# Importando a lista das cidades do arquivo config.py
from config import CIDADES

# Importando as funções do sistema climático, com base o arquivo clima.py
from clima import(

    buscar_clima,
    exibir_cidade,
    salvar_historico,

)
# Permite adicionar uma nova cidade
Incluir_cidade = input("Digite uma cidade: ")

# Adiciona a cidade digitada no final da lista
CIDADES.append(Incluir_cidade)
# Pecorre todas a cidades incluidas na lista
for cidade in CIDADES:

    print(f"\n🔎 Buscando clima para {cidade},...\n")
    dados = buscar_clima(cidade)
    exibir_cidade(dados)
    salvar_historico(dados)

finalizar = input("\n Deseja finalizar o programa? (s/n): ")
if finalizar == "s":
    os.system("cls")
    print("Programa Finalizado.")

else:
    print("Programa em Execução")
