label prologo:
    jump intro

label intro:
    if persistent.unlocked_chapters is None:
        $ persistent.unlocked_chapters = []
    if "intro" not in persistent.unlocked_chapters:
        $ persistent.unlocked_chapters.append("intro")
    $ played_chapters.add("intro")

    scene black with fade

    narrator "Aviso: Esta obra é recomendada para maiores de 18 anos. Todos os personagens têm 18 anos ou mais."

    menu:
        "Confirmo que tenho 18 anos ou mais.":
            pass
        "Sou menor de 18 anos.":
            narrator "Este conteúdo não é adequado para menores de idade. Obrigado pela compreensão."
            return

    python:
        if not nome or not nome.strip():
            nome = "Jogador"

    narrator "NIME é uma história de romance universitário, escolhas e convivência — focada em conexões humanas, não em conteúdo explícito."

    # === PRÓLOGO: A CHEGADA ===
    scene bg campus_morning with fade
    play music campus_ambient fadein 2.0

    narrator "A rodinha esquerda da minha mala travou pela terceira vez antes mesmo de eu cruzar o portão da Faculdade Solária."
    narrator "Com o sol das oito da manhã batendo direto na nuca e a alça da mochila cortando meu ombro, eu parecia menos um calouro promissor e mais um fugitivo."

    mc "Quarenta e sete reais e oitenta centavos."

    narrator "Bloqueei a tela do celular antes que o saldo da conta bancária me desse ainda mais azia. Na barra de notificações, a mensagem do dono da pensão continuava sem resposta."
    narrator "A bolsa integral de Arte e Comunicação pagava minhas aulas, meus livros e até o bandejão. Só não pagava um teto."

    narrator "Ao meu redor, outros estudantes riam em grupos, segurando copos de café que custavam metade do meu orçamento semanal."
    narrator "Eu precisava de um milagre, de um terceiro bico noturno ou de um banco de praça bem macio."

    narrator "Foi quando um papel torto, preso no canto inferior do mural de avisos do pátio, chamou minha atenção."

    mc "'Edital de Moradia Cultural — Rua Aurora, 57'?"

    narrator "O carimbo da coordenação estava meio borrado, mas as palavras principais saltavam aos olhos: moradia gratuita para alunos de Arte e Comunicação. Sete vagas. Reunião extraordinária hoje, às oito e meia, no Auditório Principal."

    narrator "Olhei para o relógio no celular. Oito e vinte e dois."

    mc "Sete vagas. Moradia de graça no centro."

    narrator "Ninguém oferece uma casa inteira sem cobrar algum preço escondido. Mas, com quarenta e sete reais no bolso, eu não tinha o luxo de desconfiar antes de entrar na sala."
    narrator "Apertei a alça da mala, ignorei o protesto da rodinha quebrada e corri em direção ao auditório."

    scene black with fade
    jump capitulo1
