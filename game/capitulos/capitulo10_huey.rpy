label capitulo10_huey:
    scene bg biblioteca with dissolve
    play music "music/biblioteca.mp3" fadein 1.0
    
    narrator "A entrega do portfólio final de Teoria das Cores e Composição era o terror do curso de Artes. Mas Huey geralmente sorria diante de qualquer tela em branco."
    narrator "Não hoje."
    
    show huey sad at center
    
    narrator "Ela estava parada na frente da mesa do grupo de estudos, encarando um caderno de esboços cheio de traços rabiscados e apagados pela metade."
    
    mc "Huey? A entrega é daqui a dois dias. Seus estudos de paleta sumiram da mesa."
    
    huey "Meu olhar está completamente fora de foco."
    
    mc "O quê? Como assim?"
    
    narrator "Ela virou pra mim. Os olhos, geralmente atentos a cada detalhe e matiz, estavam cansados e marejados."
    
    huey "Eu sempre consegui traduzir o mundo em formas e tons. O problema é que entrou uma cor nova no meu cotidiano, e eu não sei mais misturar o resto."
    
    mc "Que cor?"
    
    huey "Você."
    
    narrator "Dei um passo para trás, surpreso."
    
    huey "Meu coração dispara toda vez que você entra na sala. Eu tento desenhar as sombras e as proporções da referência, mas minha mão só pensa em procurar a sua. Eu perdi o controle do meu próprio traço."
    
    mc "Eu tô... atrapalhando o seu trabalho?"
    
    huey "Sim. E o mais assustador de tudo..."
    
    narrator "Ela andou até mim, parando a centímetros de distância."
    
    huey "É que eu não quero apagar esse borrão. Eu quero que você continue na tela."
    
    mc "Huey..."
    
    narrator "Segurei a mão dela. Estava fria e manchada de grafite. Ela estava genuinamente em pânico com os próprios sentimentos."
    
    mc "A arte não precisa ser perfeita o tempo todo, Huey. Sentimentos não cabem numa régua ou numa escala de tons. Você só precisa deixá-los respirar."
    
    mc "Nós vamos sentar agora, e eu vou segurar a sua mão enquanto você faz o primeiro esboço daquele caderno. E eu prometo que, quando a sua respiração acalmar, você vai ver que eu não tô estragando a sua obra. Eu tô aqui pra somar."
    
    narrator "O primeiro sorriso genuíno da noite apareceu no rosto dela."
    
    huey "Uma cor que soma... Eu gosto dessa ideia."
    
    $ init_simon_game()
label loop_simon_huey:
    call screen minigame_simon
    
    if _return == "lose":
        huey "Minha mão tremeu de novo... O traço saiu torto."
        mc "Respira fundo. Olha pra sequência de cores de novo. A gente faz junto."
        $ init_simon_game()
        jump loop_simon_huey
        
    scene black with fade
    
    narrator "Ela trabalhou com a minha mão sobre a dela. A respiração dela se acalmou, e a sensibilidade voltou a fluir livremente pelo papel."
    narrator "Na avaliação final, ela tirou 10. O maior elogio da banca."
    
    scene bg sala_jantar with dissolve
    
    show huey gentle at center
    
    narrator "Quando ela chegou em casa, não disse nada. Apenas andou até mim no sofá, tirou os fones do pescoço e sentou ao meu lado, apoiando-se em mim."
    
    mc "Isso é novo."
    
    huey "Eu decidi parar de observar de longe. Quero sentir de perto."
    
    narrator "E então ela me beijou, um beijo tímido no início, mas que rapidamente encontrou um ritmo doce e seguro."
    
    huey "Você virou a minha cor favorita, [nome]."
    
    call end_of_chapter_validation("capitulo11") from _call_end_of_chapter_validation_6
