# Calculadora de Partidas Rankeadas

## Descrição

Este programa calcula o saldo de partidas ranqueadas de um jogador baseado nas vitórias e derrotas. Além disso, define o **nível** do jogador de acordo com a quantidade de vitórias.

## Funcionalidades

- Recebe como entrada a quantidade de vitórias e derrotas.
- Calcula o saldo de partidas: `saldo = vitórias - derrotas`.
- Determina o nível do jogador de acordo com as vitórias:
  - Vitórias < 10: Ferro
  - 11 a 20: Bronze
  - 21 a 50: Prata
  - 51 a 80: Ouro
  - 81 a 90: Diamante
  - 91 a 100: Lendário
  - ≥101: Imortal
- Exibe o resultado final em formato de mensagem.

## Como usar

1. Abra o arquivo `calculadora_rankeadas.py`.
2. Execute o script com Python 3.
3. Insira a quantidade de vitórias e derrotas quando solicitado.
4. Veja o nível e o saldo do jogador.

## Exemplo de execução

```
Digite a quantidade de vitórias: 45
Digite a quantidade de derrotas: 20
O Herói tem de saldo de **25** está no nível de **Prata**
```
