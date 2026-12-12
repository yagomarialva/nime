label capitulo3:
    if "capitulo3" not in persistent.unlocked_chapters:
        $ persistent.unlocked_chapters.append("capitulo3")
        
    scene bg sala_jantar with fade
    
    narrator "Manhã seguinte à Crise da Conta de Luz. A tensão na casa havia mudado de 'vamos ser despejados' para 'nós precisamos criar a Capela Sistina em três dias'."
    
    narrator "O professor Wendell foi bem claro: se não provássemos o valor cultural da casa com um Projeto Artístico Comunitário, a bolsa já era."
    
    show nicole neutral at right
    
    nicole "Muito bem. O plano de ação é simples. Precisamos de uma obra que comunique 'jovens acadêmicos revitalizando o patrimônio'."
    
    narrator "No centro da sala, a nossa recém-chegada — que tinha aparecido na noite anterior bem no meio da crise da conta de luz — parecia em outro planeta. Huey encarava a parede descascada da sala com a intensidade de quem procura um desenho escondido nas rachaduras."
    
    # Não existe um sprite exato chamado huey_neutral ou algo assim, o user só falou 'huey sad' antes, mas vamos tentar neutral e lidar com a imagem dps
    show huey neutral at left
    
    huey "...Tem um resto de ocre debaixo dessa tinta branca. Parece que a casa inteira tá cansada."
    
    mc "Huey, a gente não vai restaurar a parede. A gente precisa criar uma arte nova em cima dela. Um mural."
    
    huey "Não dá pra só passar tinta por cima se a parede ainda tá descascando. A gente precisa ouvir o que o lugar já tem."
    
    narrator "Huey falava baixo, os dedos ainda manchados de grafite, alheia à urgência na sala."
    
    katia "Ótimo. Nossa artista fuma as tintas em vez de pintar com elas."
    
    nicole "Concentre-se, Huey! Precisamos de um rascunho até o meio-dia!"
    
    huey "A luz do meio-dia é dura demais... eu me perco quando todo mundo fica olhando..."
    
    narrator "Antes que Nicole pudesse gritar, a campainha tocou."
    narrator "Na verdade, não foi a campainha. Foi um sino de vento batendo contra a madeira da porta."
    
    scene bg casa_interior with dissolve
    
    narrator "Fui abrir a porta. A fumaça de um incenso de sândalo me atingiu em cheio no rosto."
    
    show camille neutral at center
    
    narrator "Uma garota de cabelos longos castanho-claros e olhar sereno estava parada na varanda. Ela usava roupas leves e carregava duas malas imensas e um vaso gigantesco de espada-de-são-jorge."
    
    "???" "O ar aqui dentro tá bem pesado, não tá? Dá pra sentir da varanda."
    
    mc "Você também veio pelo edital, ou tá vendendo incenso?"
    
    camille "Sou Camille. A sétima moradora — a última vaga do edital."
    
    narrator "Ela passou por mim com uma naturalidade desconcertante, deixando as malas pesadíssimas no chão como se não pesassem nada."
    
    scene bg sala_jantar with dissolve
    
    show camille neutral at center
    show nicole angry at right
    show huey neutral at left
    
    camille "Oi, gente. Desculpa chegar assim... Nossa, você parece prestes a explodir de estresse."
    narrator "Depois de olhar para Nicole, Camille voltou os olhos claros para Huey."
    camille "Já você... tem uma energia boa, só tá meio perdida no barulho."
    
    huey "Acho que eu precisava mesmo de um pouco de silêncio..."
    
    nicole "Mas que loucura é essa?! A casa já está um caos e mandam mais gente bem no meio do prazo do edital?"
    
    camille "Respira um pouco. Se a gente fizer um chá e baixar a poeira, esse mural sai antes do que vocês imaginam."
    
    hide nicole
    hide huey
    hide camille
    
    mc "E assim, nossa formação estava completa. Sete pessoas completamente diferentes presas numa casa velha, tentando pintar um mural para salvar a própria pele."
    
    # === LOOP DO MAPA CAP 3 ===
    $ dia_atual = 3
    $ periodo_atual = 1
    
    $ game_events.events = {}
    
    # Dia 1 (Cap 3)
    $ game_events.add_event("quintal", "evento_huey_bloqueio", 3, [1, 2, 3])
    $ game_events.add_event("cozinha_escura", "evento_camille_cha", 3, [1, 2, 3])

    # Podemos colocar mais coisas no mapa se quiser
    # $ game_events.add_event("quadra", "evento_larissa_treino_leve", 3, [1, 2, 3]) # Removido temporariamente para o minigame da quadra rodar

label loop_mapa_cap3:
    if dia_atual >= 4:
        mc "Chega. O mural precisa ser terminado hoje à noite. Todo mundo pra sala."
        jump capitulo3_mural

    call screen mapa_modal
    
    $ local_escolhido = _return
    
    if local_escolhido is None:
        jump loop_mapa_cap3
    
    $ evt_label = game_events.get_pending_event(local_escolhido, dia_atual, periodo_atual)
    
    if evt_label:
        if evt_label == "evento_huey_bloqueio":
            $ add_shared_memory("huey_cores", ["huey"], "Descobri que o silêncio da Huey é porque o cérebro dela é barulhento demais.")
        elif evt_label == "evento_camille_cha":
            $ add_shared_memory("camille_peso", ["camille"], "Camille confessou que ser a âncora espiritual de todo mundo é exaustivo.")
            
        call expression evt_label from _call_expression_2
        
        $ game_events.mark_completed(evt_label)
        call avancar_tempo(15) from _call_avancar_tempo_4
    else:
        call local_sem_evento(local_escolhido) from _call_local_sem_evento_2
        call avancar_tempo(15) from _call_avancar_tempo_5
        
    jump loop_mapa_cap3