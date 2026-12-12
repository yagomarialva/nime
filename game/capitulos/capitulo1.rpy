label capitulo1:
    # Desbloqueia o capítulo na galeria e marca progresso no Flowchart
    if persistent.unlocked_chapters is None:
        $ persistent.unlocked_chapters = []
    if "capitulo1" not in persistent.unlocked_chapters:
        $ persistent.unlocked_chapters.append("capitulo1")
    $ played_chapters.add("capitulo1")
    
    # === ABERTURA: O AUDITÓRIO ===
    play music campus_ambient fadein 2.0
    
    scene bg auditorium with fade

    narrator "Entrei no auditório tentando fazer o mínimo de barulho possível com a mala, mas o zumbido constante do ar-condicionado já engolia qualquer passo."
    narrator "Éramos apenas três. Três estranhos convocados para a última reunião do 'Edital de Moradia Cultural'."
    
    mc "Início de semestre... a época em que o desespero financeiro nos faz assinar contratos que nem lemos direito."
    
    narrator "Duas fileiras à frente, uma garota ruiva de postura impecável segurava o edital impresso como quem segura um escudo, sublinhando parágrafos com uma caneta dourada."
    narrator "Longe dela, na última fileira, uma garota vestida de preto rabiscava algo furiosamente em um caderno. Mastigava chiclete sem pressa, alheia à tensão da sala."
    
    mc "Três pessoas lutando por um teto grátis..."

    # === O DISCURSO DO PROFESSOR WENDELL ===
    show professor_wendell neutral at center
    
    narrator "O Professor Wendell Garcez subiu ao palco com a calma de quem conhecia cada rachadura daquele prédio."
    
    professor_wendell "Bem-vindos. Vocês são os três primeiros selecionados do Edital da Rua Aurora, 57."
    
    show nicole neutral at left
    narrator "A garota ruiva levantou a mão antes mesmo que ele terminasse a frase."
    
    nicole "Com licença, Professor. O edital mencionava sete vagas. Onde estão os outros?"
    
    professor_wendell "Uma excelente observação, Nicole. Os outros quatro desistiram quando leram as letras miúdas. As vagas remanescentes serão preenchidas nas próximas semanas."
    
    show katia neutral at right
    narrator "Na última fileira, a garota de preto estourou uma bola de chiclete. O estalo ecoou pelo auditório vazio."
    
    katia "Letras miúdas? Você quer dizer a parte em que a casa tá caindo aos pedaços e nós somos a mão de obra grátis pra restaurar?"
    
    professor_wendell "Eu prefiro o termo 'Projeto de Restauração Colaborativa', Katia."
    
    narrator "Ele deu um passo à frente, o olhar atento percorrendo nós três."
    
    professor_wendell "A casa é antiga. O teto vaza. A pintura está descascando. Vocês têm moradia gratuita, mas precisam consertá-la e manter uma média acadêmica excelente. Falhem em qualquer um dos dois, e o edital é cancelado para todos."
    professor_wendell "Vocês precisam uns dos outros. As chaves estão na portaria."
    
    hide professor_wendell
    hide nicole
    hide katia

    # === CHEGADA À RUA AURORA, 57 ===
    scene bg rua_aurora with fade

    narrator "Meia hora depois, estávamos diante do portão de ferro da Rua Aurora, 57. O casarão tinha paredes descascadas, hera subindo pela caixa de correio torta e o ar teimoso de quem sobreviveu a décadas de abandono."

    mc "É... definitivamente não é um apartamento mobiliado."

    scene bg sala_estar_baguncada with dissolve

    narrator "Quando a porta pesada rangeu e cedeu, o cheiro de madeira antiga e poeira nos atingiu de frente. Um feixe de sol atravessava a sala, iluminando caixas empilhadas e móveis cobertos por lençóis."

    show nicole angry at left
    nicole "Tem uma infiltração no canto do teto. E zero planejamento de limpeza. Precisamos dividir as tarefas hoje mesmo, ou isso aqui vai virar um foco de mofo antes de sexta."

    show katia happy at right
    narrator "Katia jogou a mochila numa poltrona velha, levantando uma nuvem de pó, e sorriu de canto."

    katia "Relaxa, presidente do grêmio. O lugar tem charme. Parece exatamente o cenário onde um assassino de filme italiano dos anos setenta começa a caçar universitários."

    nicole "Você consegue levar alguma coisa a sério por cinco minutos?"

    katia "Se eu levar a sério, eu choro. Vou garantir o quarto mais escuro do segundo andar antes que apareça um fantasma."

    mc "Ei, espera — a gente nem decidiu quem fica com qual quarto ainda!"

    narrator "Mas Nicole já anotava algo freneticamente no bloco, murmurando que ia até a biblioteca pesquisar materiais de restauração baratos."
    narrator "Katia, por sua vez, aproveitou a distração para escapar pela porta com a desculpa de 'resolver umas coisas no cinema do campus'."

    hide nicole
    hide katia

    mc "Bom... parece que sobrei sozinho com a poeira. Melhor dar uma volta pelo campus antes de encarar essa faxina."
    
    # Inicializando stats
    $ dia_atual = 1
    $ periodo_atual = 1
    
    # Registrando eventos do Capítulo 1 no EventManager
    $ game_events.events = {}
    
    $ game_events.add_event("biblioteca", "evento_nicole_limpeza", 1, [1, 2, 3])
    $ game_events.add_event("cinema", "evento_katia_caixas", 1, [1, 2, 3])

    # Dia 2 
    $ game_events.add_event("laboratorio", "evento_nicole_bolsa", 2, [1, 2, 3])
    $ game_events.add_event("cinema", "evento_katia_filme", 2, [1, 2, 3])

# === LOOP PRINCIPAL DO MAPA ===
label loop_mapa_cap1:
    if dia_atual >= 3:
        mc "O tempo livre acabou. Preciso voltar para a casa da Rua Aurora para o nosso primeiro jantar juntos."
        
        call capitulo1_terceira_escolha from _call_capitulo1_terceira_map
        jump capitulo1_final

    call screen mapa_modal
    
    $ local_escolhido = _return
    
    if local_escolhido is None:
        jump loop_mapa_cap1
    
    $ evt_label = game_events.get_pending_event(local_escolhido, dia_atual, periodo_atual)
    
    if evt_label:
        if evt_label == "evento_nicole_limpeza":
            $ add_shared_memory("nicole_library", ["nicole"], "Nicole pesquisando furiosamente sobre restauração")
        elif evt_label == "evento_katia_caixas":
            $ add_shared_memory("katia_cinema", ["katia"], "Katia fugindo das caixas no escuro do cinema")
            
        call expression evt_label from _call_expression
        
        $ game_events.mark_completed(evt_label)
        call avancar_tempo(10) from _call_avancar_tempo
        
    else:
        call local_sem_evento(local_escolhido) from _call_local_sem_evento
        call avancar_tempo(10) from _call_avancar_tempo_1
        
    jump loop_mapa_cap1
            
# === FINAL DO CAPÍTULO 1 - CLIFFHANGER ===
label capitulo1_final:
    scene bg quarto_protagonista_noite with fade
    
    narrator "Os primeiros dias na Rua Aurora foram exaustivos. Me joguei na cama, sentindo cada músculo do corpo reclamar."
    
    mc "Sobrevivemos... Pelo menos por agora."
    
    narrator "Fechei os olhos, deixando o cansaço me levar."
    narrator "..."
    narrator "..."
    
    # Tentativa de tocar um som se existir. Evitamos crash usando condicional ou omitindo o arquivo físico e deixando só a narração
    # play sound "glass_shatter.ogg"
    narrator "Um estilhaço seco e violento cortou o silêncio da casa."
    
    narrator "O barulho foi agudo e violento. Vidro quebrando no andar de baixo. Seguido por um silêncio mortal."
    
    mc "Que merda foi essa?"
    
    narrator "Desci as escadas correndo, tateando no escuro da velha casa."
    
    scene bg sala_jantar with dissolve
    
    narrator "A luz pálida do poste entrava pela janela da cozinha. Havia cacos de um copo espalhados pelo chão."
    narrator "No canto escuro, encolhida ao lado de uma mochila de rodinhas abarrotada, havia uma silhueta que não era nem da Nicole, nem da Katia."
    narrator "Ela abraçava os próprios joelhos, respirando rápido, com as mãos trêmulas cobrindo o rosto."
    
    "???" "Não era pra ter ninguém acordado... droga, eu estraguei tudo..."
    
    mc "Ei... quem tá aí?"
    
    narrator "Ela levantou o rosto de repente. Na penumbra, nossos olhares se cruzaram — o susto dela era tão grande quanto o meu."
    
    scene black with fade
    
    narrator "O Capítulo 1 chegou ao fim."
    
    call end_of_chapter_validation("capitulo2") from _call_end_of_chapter_validation
