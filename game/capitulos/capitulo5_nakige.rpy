# capitulo5_nakige.rpy - MOMENTO EMOCIONAL CENTRAL DA HISTÓRIA

# === MOMENTO NAKIGE ESTRATÉGICO - PONTO DE VIRADA EMOCIONAL ===
label capitulo5_momento_reflexao:
    
    # Configuração atmosférica para o momento
    scene bg casa_noite with dissolve
    # play music "emotional_theme.ogg" fadein 2.0  # Arquivo de música opcional
    
    narrator "Era uma das últimas noites de maio. A casa estava em silêncio, mas minha mente fervilhava de pensamentos."
    narrator "Há algumas semanas, éramos apenas estranhos jogados juntos pelo acaso."
    narrator "Agora... éramos algo mais. Uma família escolhida, talvez."
    
    # Momento de reflexão profunda do protagonista
    scene bg quarto_protagonista with dissolve
    
    narrator "Sentado na cama, folheei as fotos no meu celular - momentos capturados nessas semanas intensas."
    narrator "A primeira foto no café com Nicole e Camille... O sorriso de Larissa após vencer no vôlei..."
    narrator "A expressão concentrada de Katia editando um de seus filmes... Samantha explicando D&D com paixão..."
    narrator "E Huey... sempre Huey, vendo arte onde outros viam apenas objetos comuns."
    
    # === REALIZAÇÃO EMOCIONAL (TÉCNICA NAKIGE) ===
    call emotional_moment("realization", None, "Consciência sobre a importância das conexões formadas") from _call_emotional_moment_cap5_nakige_1
    
    narrator "Guardei o celular, ouvindo o vento bater na janela do corredor."
    narrator "Eu não estava mais tentando apenas sobreviver ao semestre. Sem perceber, aquelas seis pessoas tinham virado o meu ponto de apoio."
    
    # Batida na porta - momento de vulnerabilidade compartilhada
    # play sound "knock.ogg"  # Arquivo de som opcional
    narrator "Uma batida suave na porta interrompeu meus pensamentos."
    
    # A personagem com maior afinidade aparece para um momento íntimo
    $ afinidades = {
        "camille": points_camille,
        "samantha": points_samantha,
        "nicole": points_nicole,
        "katia": points_katia,
        "huey": points_huey,
        "larissa": points_larissa
    }
    $ personagem_especial = max(afinidades, key=afinidades.get)
    
    if afinidades[personagem_especial] >= 20:
        if personagem_especial == "camille":
            jump momento_camille_vulnerabilidade
        elif personagem_especial == "samantha":
            jump momento_samantha_vulnerabilidade
        elif personagem_especial == "nicole":
            jump momento_nicole_vulnerabilidade
        elif personagem_especial == "katia":
            jump momento_katia_vulnerabilidade
        elif personagem_especial == "huey":
            jump momento_huey_vulnerabilidade
        elif personagem_especial == "larissa":
            jump momento_larissa_vulnerabilidade
    else:
        jump momento_coletivo_vulnerabilidade

# === MOMENTOS INDIVIDUAIS DE VULNERABILIDADE ===
label momento_camille_vulnerabilidade:
    show camille sad at center
    camille "Posso entrar? Eu... senti que você estava pensando em algo importante."
    mc "Como você sempre sabe essas coisas?"
    
    call emotional_moment("vulnerability", "camille", "Camille compartilha seus medos sobre ser aceita") from _call_emotional_moment_cap5_nakige_2
    
    camille "Às vezes eu me sinto como se vivesse em um mundo diferente de todo mundo..."
    camille "Como se as coisas que vejo e sinto fossem 'loucura' para os outros."
    camille "Mas com vocês... pela primeira vez me sinto... normal. Aceita."
    
    narrator "Lágrimas começaram a formar nos olhos de Camille, e meu coração se apertou."
    
    menu:
        "Abraçá-la e dizer que ela é especial exatamente como é":
            $ feedback = add_affinity_points("camille", 15, "Momento de aceitação profunda")
            $ growth = trigger_character_growth("camille", "confidence")
            narrator "[feedback]"
            narrator "[growth]"
            camille "Obrigada... por me ver de verdade."
            
        "Dividir suas próprias inseguranças com ela":
            $ feedback = add_affinity_points("camille", 12, "Vulnerabilidade mútua")
            $ player_empathy_level += 10
            narrator "Abri meu coração sobre minhas próprias dúvidas e medos."
            camille "Não estamos sozinhos em nossas estranhezas..."
    
    $ add_shared_memory("midnight_vulnerability", ["camille"], "A noite em que compartilhamos nossas vulnerabilidades mais profundas")
    
    jump momento_final_nakige_dialogo

label momento_samantha_vulnerabilidade:
    show samantha sad at center
    samantha "Ei... não consegui dormir. Você também está acordado?"
    
    call emotional_moment("vulnerability", "samantha", "Samantha revela pressões sobre suas ambições") from _call_emotional_moment_cap5_nakige_3
    
    samantha "Sabe... às vezes cansa tentar ser sempre a pessoa leve que faz piada pra quebrar o gelo."
    samantha "Como se eu só soubesse lidar com as coisas quando tudo parece um jogo..."
    samantha "Mas quando o peso bate de verdade, eu não sei quem chamar."
    
    narrator "Ela encarou as próprias mãos, sem o sorriso rápido de sempre."
    
    menu:
        "Assegurar que ela pode contar comigo sempre":
            $ feedback = add_affinity_points("samantha", 15, "Promessa de apoio incondicional")
            $ growth = trigger_character_growth("samantha", "wisdom")
            samantha "Isso... isso significa tudo para mim."
            
        "Lembrar momentos em que ela foi forte sem forçar":
            $ feedback = add_affinity_points("samantha", 12, "Reconhecimento de sua autenticidade")
            samantha "Você realmente me vê, não é? A pessoa real por trás da máscara alegre."
    
    jump momento_final_nakige_dialogo

label momento_nicole_vulnerabilidade:
    show nicole sad at center
    nicole "Desculpa o horário... Eu só não conseguia parar de olhar para o teto pensando em tudo que ainda pode dar errado."
    mc "Você não precisa carregar a casa inteira nas costas sozinha, Nicole."
    call emotional_moment("vulnerability", "nicole", "Nicole admite o medo de falhar sem a rede de segurança da família") from _call_emotional_moment_cap5_nakige_nicole
    nicole "A vida inteira me disseram que, se eu não fosse perfeita, eu não servia pra nada. Aqui... eu erro, grito, e vocês continuam aqui."
    menu:
        "Segurar a mão dela e lembrar que ela já provou seu valor":
            $ feedback = add_affinity_points("nicole", 15, "Apoio incondicional")
            $ growth = trigger_character_growth("nicole", "confidence")
            nicole "Obrigada... por ficar."
        "Dizer que todos na casa estão aprendendo juntos":
            $ feedback = add_affinity_points("nicole", 12, "Empatia mútua")
            nicole "É estranho... mas acho que pela primeira vez eu gosto de não ter controle de tudo."
    jump momento_final_nakige_dialogo

label momento_katia_vulnerabilidade:
    show katia sad at center
    katia "Não olha assim. Só vim ver se você também não tá conseguindo dormir."
    mc "Insônia?"
    call emotional_moment("vulnerability", "katia", "Katia baixa a guarda sobre o medo de se apegar") from _call_emotional_moment_cap5_nakige_katia
    katia "Eu passo a vida mantendo distância pra não me machucar quando todo mundo vai embora. E aí vocês invadem meu espaço e fazem eu me importar."
    menu:
        "Garantir que ela não vai precisar enfrentar isso sozinha":
            $ feedback = add_affinity_points("katia", 15, "Confiança genuína")
            $ growth = trigger_character_growth("katia", "wisdom")
            katia "...Se você quebrar essa promessa, eu juro que filmo sua derrota."
        "Rir baixo e dizer que o sentimento é mútuo":
            $ feedback = add_affinity_points("katia", 12, "Cumplicidade")
            katia "É. Que droga, né?"
    jump momento_final_nakige_dialogo

label momento_huey_vulnerabilidade:
    show huey sad at center
    huey "Posso ficar aqui um pouco? O silêncio do meu quarto tava alto demais hoje."
    mc "Claro. Entra."
    call emotional_moment("vulnerability", "huey", "Huey fala sobre o medo de não ser compreendida") from _call_emotional_moment_cap5_nakige_huey
    huey "Eu sempre achei que tinha nascido no lugar errado, falando uma língua que ninguém entendia. Mas vocês olharam pro meu caos e pintaram junto."
    menu:
        "Dizer que a sensibilidade dela deu vida à casa":
            $ feedback = add_affinity_points("huey", 15, "Aceitação artística e emocional")
            $ growth = trigger_character_growth("huey", "confidence")
            huey "Vocês são as minhas cores favoritas agora."
        "Ficar em silêncio confortável ao lado dela":
            $ feedback = add_affinity_points("huey", 12, "Presença acolhedora")
            huey "Obrigada por não precisar de muitas palavras."
    jump momento_final_nakige_dialogo

label momento_larissa_vulnerabilidade:
    show larissa sad at center
    larissa "Ei... tá acordado? Meu joelho tá doendo um pouco e eu comecei a pensar demais."
    mc "Senta aqui. Quer conversar?"
    call emotional_moment("vulnerability", "larissa", "Larissa aceita que seu valor vai além das quadras") from _call_emotional_moment_cap5_nakige_larissa
    larissa "Eu passei anos achando que só importava quando tava correndo na frente de todo mundo. Agora que eu desacelerei... eu ainda sou eu, né?"
    menu:
        "Afirmar que ela é muito mais do que qualquer medalha":
            $ feedback = add_affinity_points("larissa", 15, "Reconstrução de identidade")
            $ growth = trigger_character_growth("larissa", "wisdom")
            larissa "Valeu... eu precisava ouvir isso de você."
        "Lembrar do quanto ela motivou a casa inteira":
            $ feedback = add_affinity_points("larissa", 12, "Reconhecimento genuíno")
            larissa "Acho que eu só mudei de quadra, então."
    jump momento_final_nakige_dialogo

# === MOMENTO FINAL NAKIGE - CLÍMAX EMOCIONAL ===
label momento_final_nakige:
    scene bg casa_noite with fade
    
    # Todas as garotas se reúnem espontaneamente
    show nicole neutral at pos_6_1
    show katia neutral at pos_6_2
    show samantha happy at pos_6_3
    show larissa neutral at pos_6_4
    show huey neutral at pos_6_5
    show camille gentle at pos_6_6
    
    narrator "Bastou o estalo baixo da chaleira na cozinha para que, uma a uma, todas aparecessem na sala comum."
    narrator "Nenhuma palavra foi dita, mas todos sabíamos que algo especial estava acontecendo."

label momento_final_nakige_dialogo:
    nicole "Estatística improvável... nenhuma de nós conseguiu dormir no horário previsto hoje."
    katia "Corta o relatório, Nicole. Todo mundo aqui sentiu que o roteiro desta casa mudou hoje."
    larissa "É estranho... mas pela primeira vez, eu não sinto que tô correndo sozinha na pista."
    huey "As cores desta sala estão diferentes esta noite. Como se ninguém mais estivesse escondendo nada."
    samantha "Status da party atualizado: acho que a gente acabou de desbloquear o modo família."
    camille "A casa inteira está respirando em paz agora. Como se finalmente tivéssemos chegado ao nosso lugar."
    
    # === CRESCIMENTO COLETIVO (MOMENTO MAIS PODEROSO) ===
    call emotional_moment("realization", None, "Reconhecimento mútuo do amor familiar que foi construído") from _call_emotional_moment_cap5_nakige_4
    
    narrator "O silêncio que se seguiu foi quebrado apenas por alguns soluços baixos — não de tristeza, mas de alívio."
    
    # Todas crescem como pessoas
    $ trigger_character_growth("nicole", "wisdom")
    $ trigger_character_growth("katia", "wisdom") 
    $ trigger_character_growth("samantha", "wisdom")
    $ trigger_character_growth("larissa", "wisdom")
    $ trigger_character_growth("huey", "wisdom")
    $ trigger_character_growth("camille", "wisdom")
    $ add_affinity_points("nicole", 10, "Momento de conexão familiar")
    $ add_affinity_points("katia", 10, "Momento de conexão familiar")
    $ add_affinity_points("samantha", 10, "Momento de conexão familiar")
    $ add_affinity_points("larissa", 10, "Momento de conexão familiar")
    $ add_affinity_points("huey", 10, "Momento de conexão familiar")
    $ add_affinity_points("camille", 10, "Momento de conexão familiar")
    
    # Memória mais importante do jogo
    $ add_shared_memory("family_realization", ["nicole", "katia", "samantha", "larissa", "huey", "camille"], "A noite em que descobrimos que éramos uma família")
    
    show screen emotional_moment_notification("💖 Vocês descobriram que o amor não precisa ser romântico para ser eterno...")
    pause 4.0
    hide screen emotional_moment_notification
    
    narrator "Naquela noite, ninguém voltou para o próprio quarto. Dormimos espalhados pelos sofás e almofadas da sala, como quem não quer deixar a noite acabar."
    
    scene black with fade
    centered "{color=#FFD700}Este momento ficará para sempre gravado em seus corações...{/color}"
    
    return

# === MOMENTO COLETIVO PARA BAIXA AFINIDADE ===
label momento_coletivo_vulnerabilidade:
    narrator "Ouvi vozes baixas vindo da sala."
    scene bg casa_noite with dissolve
    
    narrator "Todas as garotas estavam reunidas, conversando em tons sussurrados."
    narrator "Ao me ver, elas sorriram e me convidaram para sentar com elas."
    
    call emotional_moment("realization", None, "Consciência de que ainda há muito para descobrir sobre cada uma") from _call_emotional_moment_cap5_nakige_5
    
    narrator "Naquele momento, percebi que ainda havia muito para aprender sobre cada uma delas."
    narrator "E que talvez, o verdadeiro tesouro não fosse encontrar o amor romântico..."
    narrator "Mas sim construir laços genuínos que durassem além da faculdade."
    
    $ add_affinity_points("nicole", 5, "Momento de conexão coletiva")
    $ add_affinity_points("katia", 5, "Momento de conexão coletiva")
    $ add_affinity_points("samantha", 5, "Momento de conexão coletiva")
    $ add_affinity_points("larissa", 5, "Momento de conexão coletiva")
    $ add_affinity_points("huey", 5, "Momento de conexão coletiva")
    $ add_affinity_points("camille", 5, "Momento de conexão coletiva")
    
    jump momento_final_nakige_dialogo