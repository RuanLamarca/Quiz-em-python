print("Seja muito bem-vindo ao quiz de futebol avançado!")

usuario = input("Quer começar? (S/N) ").upper()

if usuario != "S":
    quit()

print("Começando...\n")
pontuacao = 0  


print("1. Quem foi o artilheiro da Copa do Mundo de 2018?")
print("(A) Harry Kane")
print("(B) Kylian Mbappé")
print("(C) Cristiano Ronaldo")
print("(D) Luka Modrić")
print("(E) Antoine Griezmann")
answer = input("Resposta: ").upper()
if answer == "A":
    print("Correto!\n")
    pontuacao += 1
else:
    print("Incorreto! Resposta correta: A\n")


print("2. Qual clube tem o recorde de mais títulos da UEFA Champions League?")
print("(A) AC Milan")
print("(B) Liverpool")
print("(C) Real Madrid")
print("(D) Bayern de Munique")
print("(E) Barcelona")
answer = input("Resposta: ").upper()
if answer == "C":
    print("Correto!\n")
    pontuacao += 1
else:
    print("Incorreto! Resposta correta: C\n")


print("3. Qual seleção venceu a primeira Copa do Mundo da FIFA, em 1930?")
print("(A) Uruguai")
print("(B) Argentina")
print("(C) Brasil")
print("(D) Itália")
print("(E) França")
answer = input("Resposta: ").upper()
if answer == "A":
    print("Correto!\n")
    pontuacao += 1
else:
    print("Incorreto! Resposta correta: A\n")

print("4. Quem detém o recorde de mais gols em uma única edição da Champions League?")
print("(A) Lionel Messi")
print("(B) Cristiano Ronaldo")
print("(C) Robert Lewandowski")
print("(D) Neymar Jr.")
print("(E) Karim Benzema")
answer = input("Resposta: ").upper()
if answer == "B":
    print("Correto!\n")
    pontuacao += 1
else:
    print("Incorreto! Resposta correta: B\n")

print("5. Qual jogador brasileiro marcou mais gols em Copas do Mundo?")
print("(A) Ronaldo Fenômeno")
print("(B) Pelé")
print("(C) Romário")
print("(D) Neymar Jr.")
print("(E) Zico")
answer = input("Resposta: ").upper()
if answer == "A":
    print("Correto!\n")
    pontuacao += 1
else:
    print("Incorreto! Resposta correta: A\n")


print("6. Qual técnico comandou o Brasil na Copa de 1994?")
print("(A) Telê Santana")
print("(B) Carlos Alberto Parreira")
print("(C) Zagallo")
print("(D) Luiz Felipe Scolari")
print("(E) Dunga")
answer = input("Resposta: ").upper()
if answer == "B":
    print("Correto!\n")
    pontuacao += 1
else:
    print("Incorreto! Resposta correta: B\n")


print("7. Qual seleção venceu a Copa do Mundo de 1966, realizada na Inglaterra?")
print("(A) Inglaterra")
print("(B) Alemanha Ocidental")
print("(C) Brasil")
print("(D) Itália")
print("(E) Portugal")
answer = input("Resposta: ").upper()
if answer == "A":
    print("Correto!\n")
    pontuacao += 1
else:
    print("Incorreto! Resposta correta: A\n")


print("8. Quem marcou o gol da vitória na final da Copa do Mundo de 2010?")
print("(A) Andrés Iniesta")
print("(B) David Villa")
print("(C) Xavi Hernández")
print("(D) Iker Casillas")
print("(E) Fernando Torres")
answer = input("Resposta: ").upper()
if answer == "A":
    print("Correto!\n")
    pontuacao += 1
else:
    print("Incorreto! Resposta correta: A\n")


print("9. Qual clube detém o recorde de títulos do Campeonato Inglês de futebol?")
print("(A) Liverpool")
print("(B) Manchester United")
print("(C) Arsenal")
print("(D) Chelsea")
print("(E) Manchester City")
answer = input("Resposta: ").upper()
if answer == "B":
    print("Correto!\n")
    pontuacao += 1
else:
    print("Incorreto! Resposta correta: B\n")


print("10. Qual seleção venceu a Copa América de 2021?")
print("(A) Brasil")
print("(B) Argentina")
print("(C) Chile")
print("(D) Colômbia")
print("(E) Uruguai")
answer = input("Resposta: ").upper()
if answer == "B":
    print("Correto!\n")
    pontuacao += 1
else:
    print("Incorreto! Resposta correta: B\n")


print(f"Fim do quiz! Você acertou {pontuacao} de 10 perguntas.")
