label capitulo2:
    if "capitulo2" not in persistent.unlocked_chapters:
        $ persistent.unlocked_chapters.append("capitulo2")
        
    scene bg sala_jantar with fade
    
    narrator "Acendi a lanterna do celular, apontando para o canto escuro."
    narrator "A garota cobriu os olhos com o braço. Os fios ruivo-alaranjados e a franja bagunçada caíam sobre o rosto dela enquanto tentava se encolher atrás da mochila."
    narrator "Ao lado dela, no chão, cacos de vidro brilhavam perto de uma torneira pingando."
    
    mc "Calma, calma... Eu moro aqui. Você está na Rua Aurora, 57, a casa do edital."
    
    narrator "Ela baixou o braço devagar, ainda tensa, tentando enxergar além da luz do celular."
    
    show samantha sad at center
    
    samantha "A porta dos fundos tava destrancada... Eu cheguei tarde do ônibus e só queria subir sem acordar ninguém. Aí eu esbarrei no copo..."
    
    mc "Você é uma das vagas remanescentes? E tentou se mudar no meio da madrugada?"
    
    samantha "Minha bateria social já tava no zero depois da viagem... Só queria um copo d'água no escuro, mas minha mão tremeu."
    
    menu:
        "Isso é ridículo. Vai dormir.":
            $ points_samantha -= 5
            mc "Olha, ninguém aqui morde. Deixa os cacos aí e vai descansar."
            narrator "Ela assentiu rápido, murmurando um pedido de desculpas baixo, e subiu as escadas apressada."
            hide samantha
            
        "Ajudá-la a recolher os cacos (Gastar 10 Energia)":
            if store.player_stats["energy"] >= 10:
                $ update_player_stat("energy", -10)
                $ points_samantha += 10
                mc "Cuidado com a mão."
                narrator "Abaixei-me e juntei os cacos maiores antes que ela tentasse pegar no escuro e se cortasse."
                narrator "Empurrei tudo para um canto seguro com um pedaço de papelão."
                samantha "O-obrigada... Por não surtar comigo."
                mc "Bem-vinda à casa. Eu termino de varrer isso amanhã cedo. Pode subir."
                narrator "Ela soltou um suspiro de alívio e subiu as escadas quase correndo."
                hide samantha
            else:
                mc "Eu queria te ajudar a limpar isso, mas mal tô conseguindo ficar de olhos abertos."
                narrator "Ela apenas assentiu rápido, pegou a mochila e sumiu no corredor de cima."
                hide samantha
    
    # === A MANHÃ SEGUINTE ===
    scene bg quarto_protagonista with fade
    
    narrator "O resto da madrugada foi silencioso. Até que..."
    
    # play sound "blender_noise.ogg"  # SFX ausente no repositório
    
    narrator "BZZZZZZZZZZZZT!"
    
    mc "Que barulho é esse? Alguém tá serrando a parede?!"
    
    scene bg sala_jantar with dissolve
    
    narrator "Desci correndo as escadas. Eram seis da manhã."
    
    show nicole angry at right
    nicole "Desligue isso imediatamente! A cláusula 4.2 do meu regulamento proíbe ruídos industriais antes das oito!"
    
    show katia angry at left
    katia "Se isso for um ataque terrorista, eu quero morrer dormindo! Cale a boca!"
    
    hide nicole
    hide katia
    
    show larissa happy at center
    
    narrator "Uma garota loira de postura atlética sorria enquanto segurava a tampa de um liquidificador potente."
    
    larissa "Bom dia! Eu sou a Larissa, a quinta moradora! Alguém quer vitamina de beterraba com banana? Já dei duas voltas no quarteirão e tô morrendo de fome!"
    
    narrator "Nicole massageava as têmporas. Katia parecia prestes a cometer um crime."
    
    mc "E de três pulamos para cinco."
    
    larissa "Relaxem, a gente vai se dar super bem! Só me deixem tomar meu café reforçado primeiro!"
    
    hide larissa
    
    # === LOOP DO MAPA CAP 2 ===
    narrator "Antes mesmo das sete da manhã, a casa já parecia pequena demais para nós cinco."
    
    $ dia_atual = 2
    $ periodo_atual = 1
    
    $ game_events.events = {}
    
    # Dia 2 (Cap 2)
    $ game_events.add_event("quadra", "evento_larissa_pista", 2, [1, 2, 3])
    $ game_events.add_event("sala", "evento_samantha_isolada", 2, [1, 2, 3])

    # Dia 2 (Cap 2)
    # Por enquanto, eventos temporários (você pode criar outros eventos depois)
    $ game_events.add_event("biblioteca", "evento_nicole_bolsa", 2, [1, 2, 3])
    $ game_events.add_event("cinema", "evento_katia_filme", 2, [1, 2, 3])

label loop_mapa_cap2:
    if dia_atual >= 3:
        mc "Foi um final de semana cheio. É melhor eu voltar pra casa pra tentar ter um minuto de paz."
        jump capitulo2_crise_conta

    call screen mapa_modal
    
    $ local_escolhido = _return
    
    if local_escolhido is None:
        jump loop_mapa_cap2
    
    $ evt_label = game_events.get_pending_event(local_escolhido, dia_atual, periodo_atual)
    
    if evt_label:
        if evt_label == "evento_samantha_isolada":
            $ add_shared_memory("samantha_room", ["samantha"], "Um momento de paz atrás de portas fechadas com a Samantha.")
        elif evt_label == "evento_larissa_pista":
            $ add_shared_memory("larissa_track", ["larissa"], "Vi Larissa ir além dos próprios limites físicos.")
            
        call expression evt_label from _call_expression_1
        
        $ game_events.mark_completed(evt_label)
        call avancar_tempo(15) from _call_avancar_tempo_2
    else:
        call local_sem_evento(local_escolhido) from _call_local_sem_evento_1
        call avancar_tempo(15) from _call_avancar_tempo_3
        
    jump loop_mapa_cap2
