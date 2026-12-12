label capitulo7_luau:
    play music campus_ambient fadein 2.0
    scene bg praia_areia with fade
    
    narrator "O sol finalmente mergulhou no oceano. A brisa salgada da noite tomou conta."
    
    narrator "Larissa, com sua teimosia lendária, acendeu uma pequena fogueira na areia bem em frente à cabana. Todos nós nos juntamos em volta, assando marshmallows baratos."
    
    show nicole bikini at right
    
    nicole "A fumaça dessa fogueira me dá gatilhos. Mas... confesso que é a primeira noite que eu consigo deitar sem pensar em boletos ou na minha mãe."
    
    show samantha bikini at left
    
    samantha "A praia à noite tem um ping menor. As pessoas somem. Fica aceitável."
    
    show katia bikini at center
    
    katia "Se a Larissa não queimar meu marshmallow de novo, eu concordo que foi uma boa fuga."
    
    narrator "Larissa riu e o grupo mergulhou em conversas paralelas."
    
    narrator "Eu aproveitei que a atenção delas estava longe de mim e puxei a mochila."
    
    mc "A caixa misteriosa."
    
    narrator "Antes de entrarmos na van depois do incêndio, eu tinha enfiado na mochila um pequeno cofre de metal que achei entre as cinzas do segundo andar."
    
    narrator "Aproveitando a luz alaranjada da fogueira, comecei a fuçar no trinco de latão queimado. O calor do incêndio havia amolecido o metal."
    
    narrator "Dei uma forçada final com o cabo de uma colher."
    
    # play sound "spark.ogg"  # SFX ausente no repositório
    
    narrator "O cadeado cedeu e a tampa abriu com um estalo seco."
    
    mc "Vamos ver o que a Rua Aurora, 57 esconde..."
    
    narrator "Não tinha ouro ou dinheiro. Havia apenas fotos antigas em preto e branco, um colar de contas desgastado que lembrava muito os que Camille costumava usar, e um caderno de couro grosso."
    
    narrator "Abri o caderno. A caligrafia era rebuscada. E a data da primeira página era clara:"
    
    mc "'Diário de Fundação do Teto Cheio de Amor - Março de 1970.'"
    
    narrator "O diário do dono original da casa. O criador do edital que nos juntou."
    
    narrator "Comecei a ler a primeira página. Meu sangue gelou."
    
    mc "'Hoje selecionei as seis novas vítimas. As paredes desta casa têm fome. E a única forma de aplacar essa energia é através da discórdia delas. Se elas sobreviverem ao primeiro ano sem que o fogo consuma a estrutura... eu estarei livre do pacto.'"
    
    narrator "Fechei o livro com força. Vítimas? Fogo? Pacto?"
    
    narrator "A casa da Rua Aurora não era um projeto de caridade estudantil."
    
    narrator "Nós éramos parte de um experimento sinistro que durava cinquenta anos."
    
    narrator "Olhei para as seis rindo em volta da fogueira. Eu não podia jogar essa sombra em cima delas agora — não na única noite de paz que tiveram. Mas assim que voltássemos para a Rua Aurora, eu ia descobrir a verdade por trás daquelas paredes."
    
    scene black with fade
    
    narrator "O Capítulo 7 chegou ao fim."
    
    if "capitulo8" not in persistent.unlocked_chapters:
        $ persistent.unlocked_chapters.append("capitulo8")
        
    call end_of_chapter_validation("capitulo8") from _call_end_of_chapter_validation_3
