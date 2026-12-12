label evento_cap9_huey:
    scene bg corredor_salas with dissolve
    
    narrator "O corredor do pavilhão de artes estava incrivelmente silencioso comparado ao resto do festival."
    
    show huey neutral at center
    
    narrator "Huey estava sentada no chão, perfeitamente alinhada com os azulejos, montando uma estrutura colossal usando apenas palitos de sorvete."
    
    mc "Isso parece frágil."
    
    huey "A fragilidade é só aparência. Uma ponte de treliça distribui o peso igualmente pelos nós. Se a forma estiver em equilíbrio, isso vai suportar até cinco quilos."
    
    mc "Pura arte e estrutura. Precisa de uma mão com a cola quente?"
    
    huey "Sim. Mas a precisão precisa ser de milímetros. A cola endurece em três segundos."
    
    menu:
        "Ficar apenas observando. (Poupar energia)":
            mc "Minha coordenação motora fina é a de um elefante. Vou ficar de guarda pra ninguém esbarrar."
            huey "Faz sentido. Proteger a obra ao redor já ajuda muito."
            $ add_affinity_points("huey", 5)
            
        "Ajudar na ponte. (Gastar 15 Energia e 20 Inteligência)":
            if store.player_stats["energy"] >= 15 and store.player_stats["intelligence"] >= 20:
                $ update_player_stat("energy", -15)
                mc "Eu entendo de ângulos retos. Me dá essa pistola de cola."
                narrator "Sentei no chão ao lado dela, cruzando as pernas. Ela segurava as peças minúsculas enquanto eu aplicava gotas perfeitas de cola quente."
                narrator "Trabalhamos em um silêncio sincronizado que só a Huey conseguia proporcionar."
                narrator "Em um movimento, nossos ombros se tocaram. Ela não se afastou."
                huey "Você tem a mão firme... e um bom olho para proporção."
                mc "Acho que a gente faz uma boa dupla."
                huey "É raro encontrar alguém que entre no meu ritmo sem quebrar o silêncio."
                narrator "Ela olhou pro lado, e eu vi o menor dos sorrisos no canto da boca dela."
                mc "E quando eu quebro o silêncio?"
                huey "Aí você vira o detalhe fora do esboço... que acaba deixando a composição melhor."
                $ add_affinity_points("huey", 20)
            else:
                mc "Eu não lembro nada de trigonometria, vou acabar torto."
                huey "Reconhecer os próprios limites também faz parte do processo criativo."
                $ add_affinity_points("huey", 10)
                
    hide huey
    return
