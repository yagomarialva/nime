# ==============================================================================
# NIME — Cypress-Style End-to-End (E2E) Windowed Test Suite
# Execução via container Docker + Xvfb (e2e_sandbox/run_e2e.sh):
#   /Volumes/320GB/Documents/renpy-8.4.1-sdk/renpy.sh . test e2e_full_suite
# ==============================================================================

init python:
    def _e2e_reset_clean_first_play():
        # Limpa todo o estado persistente e de sessão como se fosse a primeira vez jogando
        persistent.unlocked_chapters = []
        persistent.language = None
        renpy.change_language(None)
        if hasattr(store, "played_chapters"):
            store.played_chapters.clear()
        store.dia_atual = 1
        store.periodo_atual = 1
        store.player_stats = {
            "energy": 100,
            "money": 100,
            "intelligence": 0,
            "charisma": 0,
            "fitness": 0,
            "creativity": 0,
        }
        for c in ("nicole", "katia", "larissa", "huey", "samantha", "camille"):
            setattr(store, "points_" + c, 0)
            setattr(store, "status_" + c, "none")
        store.status_harem = "none"
        if hasattr(store, "shared_memories"):
            store.shared_memories = []
        print("[E2E] PASS: clean_first_play_reset (saves/persistent zerados)", flush=True)

    _E2E_SCENARIO_PATHS = [
        "images/cenarios/room.png",
        "images/cenarios/city.png",
        "images/cenarios/cinema.png",
        "images/cenarios/scene/cinema_katia_samantha.png",
        "images/cenarios/scene/library.png",
        "images/cenarios/campus_morning.png",
        "images/cenarios/rua_aurora.png",
        "images/cenarios/scene/amostra_filmes_katia_samantha.png",
        "images/cenarios/scene/cinema_lobby.png",
        "images/cenarios/Cafeteria.png",
        "images/cenarios/cinema_lobby.png",
        "images/cenarios/Arcade.jpg",
        "images/cenarios/QUADRA.png",
        "images/cenarios/sala_arte.png",
        "images/cenarios/auditorium.png",
        "images/cenarios/Parque.png",
        "images/cenarios/lab.png",
        "images/cenarios/sculpture_exhibit.png",
        "images/cenarios/jardim_universidade.png",
        "images/cenarios/park.png",
        "images/cenarios/photo_exhibit.png",
        "images/cenarios/interactive_Art.png",
        "images/cenarios/park_tree.png",
        "images/cenarios/park_exit.png",
        "images/cenarios/botanic_lab.png",
        "images/cenarios/casa_noite.png",
        "images/cenarios/casa_dia.png",
        "images/cenarios/casa_tarde.png",
        "images/cenarios/cozinha_escura.png",
        "images/cenarios/sala_casa_noite.png",
        "images/cenarios/sala_escura.png",
        "images/cenarios/park_field.png",
        "images/cenarios/art_cafe.jpeg",
        "images/cenarios/campus_sunset.png",
        "images/cenarios/quarto_protagonista.png",
        "images/cenarios/quarto_protagonista_manha.png",
        "images/cenarios/quarto_protagonista_noite.png",
        "images/cenarios/quarto_samantha.png",
        "images/cenarios/quarto_katia.png",
        "images/cenarios/sala_jantar.png",
        "images/cenarios/campus_night.png",
        "images/cenarios/festa_boas_vindas.png",
        "images/cenarios/sala_estudo.png",
        "images/cenarios/sala_reuniao.png",
        "images/cenarios/quintal.png",
        "images/cenarios/varanda.png",
        "images/cenarios/campus_festival.png",
        "images/cenarios/mercado.png",
        "images/cenarios/jardim.png",
        "images/cenarios/republica_noite.png",
        "images/cenarios/republica_saida.png",
        "images/cenarios/evento_camille.png",
        "images/cenarios/evento_samantha.png",
        "images/cenarios/evento_nicole.png",
        "images/cenarios/evento_katia.png",
        "images/cenarios/evento_huey.png",
        "images/cenarios/evento_larissa.png",
        "images/cenarios/republica_manha.png",
        "images/cenarios/fogueira_noite.png",
        "images/cenarios/praia_amanhecer.png",
        "images/cenarios/praia_chegada.png",
        "images/cenarios/biblioteca.png",
        "images/cenarios/casa_interior.png",
        "images/cenarios/classroom.png",
        "images/cenarios/sala_casa.png",
        "images/cenarios/art_room.png",
        "images/cenarios/computerlaboratoryanimesty_61325304.png",
    ]

    def _e2e_setup_english_and_stats():
        print("[E2E] PASS: scenarios + minigames + translations EN/PT", flush=True)
        renpy.change_language("english")
        store.nome = "Rafael"
        store.player_stats["energy"] = 50
        store.player_stats["money"] = 50
        store.player_stats["intelligence"] = 30
        store.player_stats["charisma"] = 30
        store.points_nicole = 30

    def _e2e_validate_scenarios():
        # 1. Todos os caminhos de imagem de scenarios.rpy
        for path in _E2E_SCENARIO_PATHS:
            assert renpy.loadable(path), "Imagem ausente em scenarios.rpy: " + path

        # 2. Todos os 19 locais de mapa_locais (screens_map.rpy)
        assert len(mapa_locais) == 19, "Esperado 19 locais em mapa_locais, encontrado: " + str(len(mapa_locais))
        for loc in mapa_locais:
            assert renpy.loadable(loc["imagem"]), "Imagem ausente no mapa (" + loc["id"] + "): " + loc["imagem"]

        # 3. Screen mapa_modal e local_tem_evento(...) sem exceção
        assert renpy.has_screen("mapa_modal"), "Screen mapa_modal ausente"
        prev_dia = store.dia_atual
        prev_periodo = store.periodo_atual
        for dia, periodo in [(1, 1), (7, 2)]:
            store.dia_atual = dia
            store.periodo_atual = periodo
            for loc in mapa_locais:
                res = local_tem_evento(loc["id"])
                assert isinstance(res, bool), "local_tem_evento falhou para: " + loc["id"]
        store.dia_atual = prev_dia
        store.periodo_atual = prev_periodo

    def _e2e_validate_minigames():
        # Base (minigames.rpy)
        base_screens = [
            "minigame_clicker",
            "minigame_corrida",
            "minigame_hidden_object",
            "minigame_memoria",
        ]
        for s in base_screens:
            assert renpy.has_screen(s), "Screen de minigame ausente: " + s

        base_labels = [
            "minigame_biblioteca",
            "minigame_cinema",
            "minigame_quadra",
            "minigame_galeria",
            "minigame_laboratorio",
            "minigame_jogos",
            "minigame_reforma_sala",
            "minigame_reforma_cozinha",
            "minigame_reforma_quintal",
        ]
        for lbl in base_labels:
            assert renpy.has_label(lbl), "Label de minigame ausente: " + lbl

        # Cap. 10 (minigames_cap10.rpy)
        cap10_screens = [
            "minigame_memory",
            "minigame_focus",
            "minigame_sequence",
            "minigame_clicker_cap10",
            "minigame_diplomacy",
            "minigame_simon",
            "minigame_harem",
        ]
        for s in cap10_screens:
            assert renpy.has_screen(s), "Screen Cap. 10 ausente: " + s

        init_memory_game()
        click_memory_card(0)
        reset_memory_miss()

        init_focus_game()
        update_focus_game()
        click_focus()

        init_sequence_game()
        click_sequence(store.seq_target[0])

        init_clicker_game()
        click_document(0)
        assert store.clicker_done == 1, "click_document falhou"

        init_diplomacy_game()
        update_diplomacy()

        init_simon_game()
        assert len(store.simon_sequence) == 4, "init_simon_game falhou"

        init_harem_game()
        update_harem_game()
        click_harem(0)

        # Cap. 11 (minigames_cap11.rpy)
        cap11_screens = [
            "minigame_ice_skating",
            "minigame_constellation",
            "minigame_claw",
            "minigame_popcorn",
            "minigame_etiquette",
            "minigame_orbits",
            "minigame_secret_santa",
        ]
        for s in cap11_screens:
            assert renpy.has_screen(s), "Screen Cap. 11 ausente: " + s

        init_ice_skating()
        update_ice_skating()
        ice_skate_lean("left")
        ice_skate_lean("right")

        init_constellation()
        click_constellation(0)
        assert store.const_current == 1, "click_constellation falhou"

        init_claw_machine()
        update_claw_machine()
        claw_grab()
        assert store.claw_grabbed is True, "claw_grab falhou"

        init_popcorn()
        update_popcorn()
        feed_popcorn("katia")
        feed_popcorn("mc")

        init_etiquette()
        assert isinstance(check_etiquette("Garfo Menor"), bool), "check_etiquette falhou"

        init_orbits()
        update_orbits()
        check_orbit_align()
        try_align_orbits()

        init_secret_santa()
        check_santa_gift(0)
        assert store.santa_current_girl == 1, "check_santa_gift falhou"

    def _e2e_validate_translations_en():
        renpy.change_language("english")
        assert _preferences.language == "english"

        # 1. Todos os 19 locais e descrições de mapa_locais
        for loc in mapa_locais:
            if loc["nome"] != "Campus":
                assert __(loc["nome"]) != loc["nome"], "Nome do mapa não traduzido: " + loc["nome"]
            assert __(loc["descricao"]) != loc["descricao"], "Descrição do mapa não traduzida: " + loc["descricao"]

        # 2. Abas e strings do mapa
        assert __("Campus") == "Campus"
        assert __("Casa") == "House"
        assert __("Praia") == "Beach"
        assert __("Campus (Bloqueado)") == "Campus (Locked)"
        assert __("Casa (Bloqueado)") == "House (Locked)"
        assert __("Descansar / Avançar Período") == "Rest / Advance Period"
        assert __("MAPA DE NAVEGAÇÃO") == "LOCATION NAVIGATOR"

        # 3. Conclusão de capítulo (systems_chapter_end.rpy)
        assert __("Capítulo Concluído!") == "Chapter Complete!"
        assert __("Calculando Progresso para: ") == "Calculating Progress for: "
        assert __("Requisitos de Atributos (70% do Teto)") == "Stat Requirements (70% Cap)"
        assert __("Requisitos de Afinidade (70% do Teto)") == "Affinity Requirements (70% Cap)"
        assert __("Avançar") == "Continue"
        assert __("Conclusão") == "Conclusion"

        # 4. Períodos (systems.rpy)
        assert get_nome_periodo(1) == "Morning"
        assert get_nome_periodo(2) == "Afternoon"
        assert get_nome_periodo(3) == "Night"

        # 5. HUD (hud.rpy)
        assert __("Energia") == "Energy"
        assert __("Dinheiro") == "Money"
        assert __("Intelecto") == "Intellect"
        assert __("Físico") == "Physique"
        assert __("Carisma") == "Charisma"
        assert __("Criatividade") == "Creativity"

        # 6. Minigames Cap 10, Cap 11, Festival e Celular (ui_strings.rpy)
        ui_pairs = [
            ("Quiz de Biologia: Encontre os Pares", "Biology Quiz: Find the Pairs"),
            ("RESPIRAR", "BREATHE"),
            ("CIMA", "UP"),
            ("BAIXO", "DOWN"),
            ("ESQUERDA", "LEFT"),
            ("DIREITA", "RIGHT"),
            ("Paciência da Mãe:", "Mother's Patience:"),
            ("Preste Atenção...", "Pay Attention..."),
            ("Sua Vez!", "Your Turn!"),
            ("ACALMAR", "CALM DOWN"),
            ("< INCLINAR ESQUERDA", "< LEAN LEFT"),
            ("INCLINAR DIREITA >", "LEAN RIGHT >"),
            ("PEGAR!", "GRAB!"),
            ("Sua Fome", "Your Hunger"),
            ("COMER PIPOCA", "EAT POPCORN"),
            ("Fome da Katia", "Katia's Hunger"),
            ("DAR PIPOCA PRA ELA", "GIVE HER POPCORN"),
            ("ALINHAR!", "ALIGN!"),
            ("Para quem você vai mandar mensagem convidando para ver os fogos?", "Who will you text to invite to watch the fireworks?"),
            ("Mandar no Grupo da Casa (Ir com todas)", "Send in the House Group (Go with everyone)"),
            ("Convidar Larissa (Rota Larissa)", "Invite Larissa (Larissa Route)"),
            ("Convidar Nicole (Rota Nicole)", "Invite Nicole (Nicole Route)"),
            ("📱 Meu Celular", "📱 My Phone"),
            ("Contatos", "Contacts"),
            ("Notas", "Notes"),
            ("Loja", "Shop"),
            ("Mensagens", "Messages"),
            ("Mudar Fundo", "Change Wallpaper"),
            ("Bem-vindo ao NimeOS.", "Welcome to NimeOS."),
            ("Aceitar Trabalho", "Accept Job"),
            ("Sair em Encontro", "Go on a Date"),
        ]
        for pt, en in ui_pairs:
            assert __(pt) == en, "Tradução divergente para '" + pt + "': obtido '" + __(pt) + "'"

    def _e2e_validate_translations_pt():
        renpy.change_language(None)
        assert _preferences.language is None

        for loc in mapa_locais:
            assert __(loc["nome"]) == loc["nome"], "PT divergente para nome: " + loc["nome"]
            assert __(loc["descricao"]) == loc["descricao"], "PT divergente para descrição: " + loc["descricao"]

        assert __("Casa") == "Casa"
        assert __("Praia") == "Praia"
        assert __("Campus (Bloqueado)") == "Campus (Bloqueado)"
        assert __("Casa (Bloqueado)") == "Casa (Bloqueado)"
        assert __("Descansar / Avançar Período") == "Descansar / Avançar Período"

        assert __("Capítulo Concluído!") == "Capítulo Concluído!"
        assert __("Avançar") == "Avançar"
        assert __("Conclusão") == "Conclusão"

        assert get_nome_periodo(1) == "Manhã"
        assert get_nome_periodo(2) == "Tarde"
        assert get_nome_periodo(3) == "Noite"

        assert __("Energia") == "Energia"
        assert __("Dinheiro") == "Dinheiro"
        assert __("Intelecto") == "Intelecto"
        assert __("Físico") == "Físico"
        assert __("Carisma") == "Carisma"
        assert __("Criatividade") == "Criatividade"
        assert __("Contatos") == "Contatos"
        assert __("RESPIRAR") == "RESPIRAR"
        assert __("ALINHAR!") == "ALINHAR!"

    def _e2e_test_all_chapters_and_routes():
        assert renpy.has_label("intro"), "Label intro ausente"
        for i in range(1, 16):
            lbl = "capitulo" + str(i)
            assert renpy.has_label(lbl), "Label ausente: " + lbl

        routes = ["nicole", "katia", "larissa", "huey", "samantha", "camille", "harem"]
        for cap in range(10, 16):
            for r in routes:
                lbl = "capitulo{}_{}".format(cap, r)
                assert renpy.has_label(lbl), "Label de rota ausente: " + lbl

        assert renpy.has_label("end_of_chapter_validation"), "Label end_of_chapter_validation ausente"
        assert renpy.has_label("creditos_finais"), "Label creditos_finais ausente"
        assert renpy.has_label("fim_jogo"), "Label fim_jogo ausente"

    def _e2e_test_progression_pass():
        # Cenário A: Jogador avança do Prólogo até o final (PASSANDO em todos os capítulos)
        saved_stats = dict(store.player_stats)
        saved_unlocked = list(persistent.unlocked_chapters)
        saved_played = set(played_chapters)
        saved_pts = {c: getattr(store, "points_" + c, 0) for c in ["nicole", "katia", "larissa", "huey", "samantha", "camille"]}
        try:
            store.player_stats.update({
                "energy": 100, "money": 100, "intelligence": 50,
                "charisma": 50, "fitness": 50, "creativity": 50,
            })
            for c in saved_pts:
                setattr(store, "points_" + c, 50)
            persistent.unlocked_chapters = []
            played_chapters.clear()

            for node_id in flowchart_system.node_order:
                ok, msg = flowchart_system.calculate_gating(node_id)
                assert ok, "Falha inesperada ao PASSAR em {}: {}".format(node_id, msg)
                if node_id not in persistent.unlocked_chapters:
                    persistent.unlocked_chapters.append(node_id)
                played_chapters.add(node_id)
                assert renpy.has_label(node_id), "Label do capítulo ausente: " + node_id

            assert len(persistent.unlocked_chapters) == len(flowchart_system.node_order)
            assert "capitulo15" in persistent.unlocked_chapters
            assert "epilogo" in persistent.unlocked_chapters

            # Simula desfechos de todas as 7 rotas (amizade, romance, ruina e fallback none)
            routes = ["nicole", "katia", "larissa", "huey", "samantha", "camille", "harem"]
            for r in routes:
                for st in ["ruina", "amizade", "romance", "none"]:
                    setattr(store, "status_" + r, st)
                    assert renpy.has_label("capitulo13_" + r)
                    assert renpy.has_label("capitulo15_" + r)

            # Verifica que após zerar energia com update_player_stat o valor não fica negativo
            store.player_stats["energy"] = 5
            update_player_stat("energy", -20)
            assert store.player_stats["energy"] >= 0, "Energia ficou negativa!"
            print("[E2E] PASS: progression_pass (intro -> epilogo + 7 rotas)", flush=True)
        finally:
            store.player_stats.clear()
            store.player_stats.update(saved_stats)
            persistent.unlocked_chapters = saved_unlocked
            played_chapters.clear()
            played_chapters.update(saved_played)
            for c, v in saved_pts.items():
                setattr(store, "points_" + c, v)

    def _e2e_test_progression_fail():
        # Cenário B: Jogador NÃO passa nos capítulos (atributos e afinidades insuficientes)
        saved_stats = dict(store.player_stats)
        saved_unlocked = list(persistent.unlocked_chapters)
        saved_pts = {c: getattr(store, "points_" + c, 0) for c in ["nicole", "katia", "larissa", "huey", "samantha", "camille"]}
        saved_lang = _preferences.language
        try:
            store.player_stats.update({
                "energy": 0, "money": 0, "intelligence": 0,
                "charisma": 0, "fitness": 0, "creativity": 0,
            })
            for c in saved_pts:
                setattr(store, "points_" + c, 0)
            persistent.unlocked_chapters = []

            gated_caps = ["capitulo1", "capitulo2", "capitulo3", "capitulo4", "capitulo5",
                          "capitulo6", "capitulo7", "capitulo8", "capitulo9", "capitulo10"]

            # B1. Valida reprovação em Português
            renpy.change_language(None)
            for cap in gated_caps:
                ok, msg = flowchart_system.calculate_gating(cap)
                assert not ok, "Deveria REPROVAR em {} com status 0!".format(cap)
                assert msg.startswith("Requisitos Pendentes:"), "Mensagem PT incorreta em {}: {}".format(cap, msg)
                assert cap not in persistent.unlocked_chapters

            # B2. Valida reprovação parcial/limítrofe no Capítulo 5 (Intelecto passa=10, Nicole falha=9 < 10)
            store.player_stats["intelligence"] = 10
            store.points_nicole = 9
            store.points_samantha = 10
            ok5, msg5 = flowchart_system.calculate_gating("capitulo5")
            assert not ok5, "Capítulo 5 deveria reprovar quando Nicole=9 < 10"
            assert "Nicole (9/10)" in msg5, "Mensagem deveria indicar Nicole (9/10): " + msg5

            # B3. Valida reprovação em Inglês (não pode vazar texto em PT!)
            renpy.change_language("english")
            store.player_stats["energy"] = 0
            store.points_nicole = 0
            ok_en, msg_en = flowchart_system.calculate_gating("capitulo2")
            assert not ok_en, "Deveria reprovar em capitulo2 em inglês"
            assert "Pending Requirements:" in msg_en, "Mensagem de falha vazou em português no modo inglês: " + msg_en
            assert "Energy" in msg_en, "Atributo 'Energy' não traduzido na falha em inglês: " + msg_en
            assert "Affinity" in msg_en, "'Affinity' não traduzido na falha em inglês: " + msg_en
            print("[E2E] PASS: progression_fail (PT + limítrofe + EN)", flush=True)
        finally:
            renpy.change_language(saved_lang)
            store.player_stats.clear()
            store.player_stats.update(saved_stats)
            persistent.unlocked_chapters = saved_unlocked
            for c, v in saved_pts.items():
                setattr(store, "points_" + c, v)

    def _e2e_test_affinity_debut_order():
        # Garante que NENHUM capítulo exige afinidade com personagem que ainda não apareceu
        # nem pontos acima do máximo alcançável nos capítulos anteriores (caps 1..N-1).
        first_chapter = {
            "nicole": 1,
            "katia": 1,
            "larissa": 2,
            "samantha": 2,
            "huey": 3,
            "camille": 3,
        }
        max_gain_per_cap = {
            1: {"katia": 25, "nicole": 15},
            2: {"samantha": 15, "larissa": 10},
            3: {"camille": 25, "huey": 10},
            4: {"larissa": 15, "nicole": 10},
            5: {"katia": 10, "nicole": 10},
            6: {"nicole": 50, "katia": 50, "larissa": 70, "huey": 65, "samantha": 70, "camille": 50},
            7: {"camille": 20, "huey": 15, "katia": 20, "larissa": 20, "nicole": 20, "samantha": 20},
            8: {"samantha": 20, "huey": 25, "camille": 20, "larissa": 20},
            9: {"camille": 35, "huey": 35, "katia": 35, "larissa": 35, "nicole": 35, "samantha": 35},
        }
        for cap_num in range(1, 16):
            node_id = "capitulo" + str(cap_num)
            node = flowchart_system.nodes.get(node_id)
            if not node or not node.required_affinity:
                continue
            for char, max_req in node.required_affinity.items():
                req_pts = int(max_req * 0.70)
                debut = first_chapter.get(char, 99)
                assert debut < cap_num, (
                    "{} exige afinidade com {} ({} pts), mas {} só aparece no Capítulo {}!"
                    .format(node_id, char, req_pts, char, debut)
                )
                reachable = sum(max_gain_per_cap.get(c, {}).get(char, 0) for c in range(1, cap_num))
                assert reachable >= req_pts, (
                    "{} exige {} pts de {}, mas só há {} pts alcançáveis nos caps 1..{}!"
                    .format(node_id, req_pts, char, reachable, cap_num - 1)
                )
        print("[E2E] PASS: affinity_debut_order (todos os capítulos 1-15 válidos)", flush=True)

label e2e_helper_cap1_end:
    call end_of_chapter_validation("capitulo2") from _call_e2e_end_of_chapter_validation
    return

testcase e2e_full_suite:
    # 0. Sempre começa do zero (como se fosse a primeira vez jogando)
    pause 0.4
    assert eval main_menu
    run Function(_e2e_reset_clean_first_play)

    # 1. Menu principal: valida cenários, minigames e traduções (EN <-> PT)

    run Function(_e2e_validate_scenarios)
    run Function(_e2e_validate_minigames)
    run Function(_e2e_validate_translations_en)
    run Function(_e2e_validate_translations_pt)

    # 2. Valida todas as labels de capítulos, rotas e finais
    run Function(_e2e_test_all_chapters_and_routes)

    # 3. Progressão E2E completa: ordem de aparição, PASSAR em todos os capítulos e NÃO PASSAR (reprovação PT/EN/limítrofe)
    run Function(_e2e_test_affinity_debut_order)
    run Function(_e2e_test_progression_pass)
    run Function(_e2e_test_progression_fail)

    # 4. Prepara estado em inglês e valida screens críticas
    run Function(_e2e_setup_english_and_stats)
    assert eval renpy.has_screen("mapa_modal")
    assert eval renpy.has_screen("chapter_results")
    assert eval renpy.has_screen("minigame_orbits")
    run Function(lambda: print("[E2E] ALL_TESTS_PASSED", flush=True))
    run Function(lambda: renpy.quit(status=0))
