label evento_samantha_isolada:
    scene bg casa_interior with dissolve
    
    narrator "A porta do quarto da Samantha estava fechada. De fato, não vi a Samantha em nenhum cômodo da casa o dia inteiro."
    narrator "O único som que vazava por baixo da porta era o ruído abafado de cliques rápidos de teclado e luzes azuis intermitentes."
    
    mc "Ela vai acabar desmaiando se não comer nada."
    
    narrator "Bati na porta. Três toques leves."
    
    mc "Samantha? Eu guardei um pedaço de pizza pra você no microondas. Se quiser, é claro."
    
    narrator "Silêncio. Então, um arrastar de cadeira."
    
    samantha "Tô... no meio de uma partida ranqueada. Pode deixar aí na porta."
    
    menu:
        "Deixar a pizza e ir embora. (Poupar energia)":
            mc "Certo. Tá no chão. Não pisa em cima quando for pegar."
            samantha "Valeu..."
            $ add_affinity_points("samantha", 5) # Ela gosta que respeitem o espaço dela
            
        "Ficar e tentar conversar pela porta. (Gastar 15 Energia)":
            if store.player_stats["energy"] >= 15:
                $ update_player_stat("energy", -15)
                mc "A partida acaba em vinte minutos. Pizza fria não se defende sozinha."
                narrator "Fiquei ali, escorado na parede, tentando puxar conversa sem invadir o espaço dela."
                samantha "Lá fora é... barulhento demais. Todo mundo fala ao mesmo tempo, e eu nunca sei a hora certa de responder."
                mc "Você não precisa lidar com todo mundo hoje. Só eu e uma fatia de pizza já conta como progresso."
                narrator "A porta abriu uma frestinha. Um olho verde espiou pela fresta, por baixo da franja ruiva bagunçada."
                samantha "...Justo. Passa a pizza."
                narrator "Entreguei o prato. Ela pegou rápido e quase sorriu."
                $ add_affinity_points("samantha", 15)
            else:
                mc "Eu ia bater papo... mas tô quase fechando o olho. Tenta sair um pouco depois."
                samantha "Deu pra ouvir seu bocejo daqui. Vai descansar."
                
    return
