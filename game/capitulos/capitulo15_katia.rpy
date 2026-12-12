label capitulo15_katia:
    if status_katia == "amizade":
        scene bg escritorio with fade
        narrator "A cerimônia de casamento de Katia foi tão elegante quanto fria."
        narrator "O noivo era produtor executivo de um grande conglomerado de mídia. Eles formavam uma parceria comercial impecável. O beijo deles no altar parecia a assinatura de um contrato."
        narrator "Katia apertou minha mão na saída da igreja, um sorriso diplomático no rosto."
        narrator "Ela havia chegado ao topo da indústria de comerciais e grandes estúdios, inabalável, mas desprovida do fogo caótico e autoral que a tornava humana."
        jump creditos_finais
        
    elif status_katia == "romance":
        scene bg comicio with fade
        narrator "A praça em frente ao festival estava lotada. Holofotes, faixas e uma multidão barulhenta."
        narrator "O locutor gritava no sistema de som: 'Senhoras e senhores, a diretora mais jovem e mais combativa do nosso cinema, Katia!'"
        show katia happy at center
        narrator "Ela usava um terninho impecável, descendo do palco suada, rouca, mas sorrindo como uma leoa que havia acabado de vencer uma caçada."
        mc "A plateia ficou em silêncio absoluto nos créditos. E levamos o grande prêmio do júri e do público. É a vitória oficial."
        show katia blush
        narrator "Ela me puxou para trás do carro de equipamento, longe dos repórteres, prendendo-me contra a lataria."
        katia "Nós levamos o grande prêmio. O meu filme venceu sem cortar uma única cena."
        mc "E eu sou um produtor executivo muito bem casado."
        narrator "Ela riu, me puxando pelo colarinho. O beijo foi rápido, intenso, e carregado da mesma adrenalina das brigas pelo Clube de Cinema."
        katia "Nenhum prêmio significa nada sem você comigo nos bastidores. A cena que eu não corto nunca é a de voltar para casa pra você."
        narrator "E o roteiro da nossa vida juntos estava apenas no primeiro ato."
        jump creditos_finais
    else:
        jump creditos_finais
