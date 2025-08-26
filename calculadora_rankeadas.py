# Função que calcula o saldo de rankeadas e retorna o nível
def calcular_nivel(vitorias, derrotas):
    saldo = vitorias - derrotas
    
    if vitorias < 10:
        nivel = "Ferro"
    elif 11 <= vitorias <= 20:
        nivel = "Bronze"
    elif 21 <= vitorias <= 50:
        nivel = "Prata"
    elif 51 <= vitorias <= 80:
        nivel = "Ouro"
    elif 81 <= vitorias <= 90:
        nivel = "Diamante"
    elif 91 <= vitorias <= 100:
        nivel = "Lendário"
    else:  # vitorias >= 101
        nivel = "Imortal"
    
    return saldo, nivel

# Entrada do usuário
vitorias = int(input("Digite a quantidade de vitórias: "))
derrotas = int(input("Digite a quantidade de derrotas: "))

# Chamada da função
saldo_vitorias, nivel = calcular_nivel(vitorias, derrotas)

# Exibição do resultado
print(f"O Herói tem de saldo de **{saldo_vitorias}** está no nível de **{nivel}**")
