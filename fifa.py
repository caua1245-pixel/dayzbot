# Mini Bot de Perguntas sobre Python

print("🤖: Olá! Eu sou o FifaBot, seu assistente de Fifa.")
print("Digite 'sair' para encerrar a conversa.\n")

while True:
    pergunta = input("Você: ").strip().lower()

    if pergunta == "sair":
        print("🤖: Até mais! Boa Partida! 👋")
        break

    # Respostas pré-definidas
    elif "quadrado" in pergunta:
        print("🤖: O quadrado serve para você Chutar a bola no gol. Exemplo: \n segure o quadrado para chutar no gol")

    elif "bolinha" in pergunta:
        print("🤖: A bolinha servr para você fazer um cruzamento para um companheiro do seu time. Exemplo: \n segure bolinha para tocar para seu time")

    elif "chute" in pergunta or "curva" in pergunta:
        print("🤖: Chute curva e usado para fazer gol. Exeplo \n segure R2 e aperte quadrado.")

    elif "triangulo" in pergunta:
        print("🤖: O triangulo faz um passe para frente do personagem que você quer toca. Exemplo \n segure triangulo para fazer um passe long.")

    elif "força" in pergunta or "segure" in pergunta:
        print("🤖: Para você ver a força que vai chutar e so apertar o botão quadrado, triangulo, bolinha ou X. Exemplo \n aperte um botão e segure para medir a força.")

    else:
        print("🤖: Hmmm... não entendi. Faça uma pergunta sobre o jogo.")