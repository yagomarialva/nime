# ==============================================================================
# NimeOS 2.0 — Sistema de Celular Modular (Refatorado)
# ==============================================================================

# Estado persistente por save (compatível com saves antigos)
default current_wallpaper = "#141824"
default current_wallpaper_id = "dark"
default unlocked_wallpaper_ids = ["dark"]
default phone_app = "home"
default phone_show_completed_quests = False
default phone_gifts_bought_chapter = {}

# Lista legada mantida para compatibilidade com saves existentes
default unlocked_wallpapers = [
    {"id": "dark", "name": "Escuro", "color": "#141824", "card": "#1f2638", "text": "#ffffff", "subtext": "#9aa4b8", "accent": "#6c8cff", "price": 0},
    {"id": "navy", "name": "Azul Neon", "color": "#0b192c", "card": "#132a47", "text": "#f0f7ff", "subtext": "#8fb3d9", "accent": "#38bdf8", "price": 100},
    {"id": "pink", "name": "Rosa Pastel", "color": "#ffd6e0", "card": "#fff0f4", "text": "#3a1c28", "subtext": "#7c4a5f", "accent": "#e11d74", "price": 150},
    {"id": "matrix", "name": "Verde Matrix", "color": "#06210b", "card": "#0e3616", "text": "#e2ffe8", "subtext": "#7ed493", "accent": "#22c55e", "price": 200},
    {"id": "sunset", "name": "Roxo Crepúsculo", "color": "#231433", "card": "#331e4a", "text": "#faf5ff", "subtext": "#c4b0dc", "accent": "#c084fc", "price": 180},
    {"id": "solaria", "name": "Dourado Solária", "color": "#2b2112", "card": "#3d2f1a", "text": "#fff8e7", "subtext": "#d6c096", "accent": "#f59e0b", "price": 220},
]

# Quests / Mensagens
default available_quests = [
    {"id": "q1", "sender": "Professor Alan", "title": "Me ajude com planilhas", "reward_money": 100, "cost_energy": 20, "completed": False},
    {"id": "d1", "sender": "Nicole", "target": "nicole", "title": "Convite: Tomar Sorvete", "cost_money": 50, "reward_affinity": 10, "completed": False},
    {"id": "q2", "sender": "Cafeteria Solária", "title": "Turno extra no caixa", "reward_money": 80, "cost_energy": 15, "completed": False},
    {"id": "d2", "sender": "Katia", "target": "katia", "title": "Sessão de cinema indie", "cost_money": 45, "reward_affinity": 10, "completed": False},
    {"id": "d3", "sender": "Samantha", "target": "samantha", "title": "Noite de RPG na república", "cost_money": 35, "reward_affinity": 10, "completed": False},
    {"id": "d4", "sender": "Larissa", "target": "larissa", "title": "Açaí após o treino", "cost_money": 40, "reward_affinity": 10, "completed": False},
]

# Transform ATL para abertura suave do celular
transform phone_slide_in:
    alpha 0.0
    yoffset 36
    zoom 0.96
    easein 0.22 alpha 1.0 yoffset 0 zoom 1.0

init python:
    # Catálogo imutável da NimeStore (presentes para todas as 6 personagens)
    store_items = [
        {"id": "gift_nicole", "name": "Urso de Pelúcia", "price": 50, "affinity": 5, "target": "Nicole", "char_key": "nicole", "color": "#FF69B4"},
        {"id": "gift_katia", "name": "Livro de Romance", "price": 50, "affinity": 5, "target": "Katia", "char_key": "katia", "color": "#A855F7"},
        {"id": "gift_samantha", "name": "Ingresso de Show", "price": 100, "affinity": 10, "target": "Samantha", "char_key": "samantha", "color": "#F97316"},
        {"id": "gift_larissa", "name": "Garrafa Térmica Esportiva", "price": 60, "affinity": 6, "target": "Larissa", "char_key": "larissa", "color": "#FACC15"},
        {"id": "gift_huey", "name": "Kit de Pincéis Profissional", "price": 75, "affinity": 8, "target": "Aline (Hu Wei)", "char_key": "huey", "color": "#06B6D4"},
        {"id": "gift_camille", "name": "Buquê de Flores Silvestres", "price": 55, "affinity": 6, "target": "Camille", "char_key": "camille", "color": "#4ADE80"},
    ]

    # Metadados das personagens exibidas em Contatos
    PHONE_CHARACTERS = [
        ("nicole", "Nicole", "#FF69B4"),
        ("katia", "Katia", "#A855F7"),
        ("samantha", "Samantha", "#F97316"),
        ("larissa", "Larissa", "#FACC15"),
        ("huey", "Aline (Hu Wei)", "#06B6D4"),
        ("camille", "Camille", "#4ADE80"),
    ]

    PHONE_WALLPAPER_CATALOG = [
        {"id": "dark", "name": "Escuro", "color": "#141824", "card": "#1f2638", "text": "#ffffff", "subtext": "#9aa4b8", "accent": "#6c8cff", "price": 0},
        {"id": "navy", "name": "Azul Neon", "color": "#0b192c", "card": "#132a47", "text": "#f0f7ff", "subtext": "#8fb3d9", "accent": "#38bdf8", "price": 100},
        {"id": "pink", "name": "Rosa Pastel", "color": "#ffd6e0", "card": "#fff0f4", "text": "#3a1c28", "subtext": "#7c4a5f", "accent": "#e11d74", "price": 150},
        {"id": "matrix", "name": "Verde Matrix", "color": "#06210b", "card": "#0e3616", "text": "#e2ffe8", "subtext": "#7ed493", "accent": "#22c55e", "price": 200},
        {"id": "sunset", "name": "Roxo Crepúsculo", "color": "#231433", "card": "#331e4a", "text": "#faf5ff", "subtext": "#c4b0dc", "accent": "#c084fc", "price": 180},
        {"id": "solaria", "name": "Dourado Solária", "color": "#2b2112", "card": "#3d2f1a", "text": "#fff8e7", "subtext": "#d6c096", "accent": "#f59e0b", "price": 220},
    ]

    # Capítulo de estreia de cada personagem (evita presentes/encontros antes da personagem aparecer)
    PHONE_CHARACTER_DEBUT_CHAPTER = {
        "nicole": 1,
        "katia": 1,
        "samantha": 1,
        "larissa": 1,
        "huey": 1,
        "camille": 3,
    }

    def phone_current_chapter_num():
        unlocked = getattr(store.persistent, "unlocked_chapters", None) or ["intro"]
        best = 1
        for key in unlocked:
            s = str(key)
            if s.startswith("capitulo"):
                digits = ""
                for ch in s[8:]:
                    if ch.isdigit():
                        digits += ch
                    else:
                        break
                if digits:
                    best = max(best, int(digits))
        return best

    def phone_character_available(char_key):
        pts = getattr(store, "points_" + char_key, 0)
        if pts > 0:
            return True
        debut = PHONE_CHARACTER_DEBUT_CHAPTER.get(char_key, 1)
        return phone_current_chapter_num() >= debut

    def phone_gift_bought_this_chapter(char_key):
        bought = getattr(store, "phone_gifts_bought_chapter", {}) or {}
        key = "{}:{}".format(phone_current_chapter_num(), char_key)
        return bool(bought.get(key, False))

    def phone_empathy_level():
        return int(getattr(store, "player_empathy_level", 0))

    def phone_effective_price(base_price):
        if phone_empathy_level() >= 20:
            return max(1, int(round(base_price * 0.85)))
        return int(base_price)

    def phone_empathy_affinity_bonus():
        return 2 if phone_empathy_level() >= 10 else 0

    def phone_ensure_defaults():
        """Garante compatibilidade com saves antigos ao carregar."""
        if not hasattr(store, "unlocked_wallpaper_ids") or not isinstance(store.unlocked_wallpaper_ids, list):
            store.unlocked_wallpaper_ids = ["dark"]
        elif "dark" not in store.unlocked_wallpaper_ids:
            store.unlocked_wallpaper_ids.append("dark")

        if not hasattr(store, "current_wallpaper_id") or not store.current_wallpaper_id:
            # Tenta mapear cor antiga para id novo
            matched = next((w["id"] for w in PHONE_WALLPAPER_CATALOG if w["color"] == getattr(store, "current_wallpaper", "")), "dark")
            store.current_wallpaper_id = matched

        if not hasattr(store, "phone_app") or not store.phone_app:
            store.phone_app = "home"

        if not hasattr(store, "phone_show_completed_quests"):
            store.phone_show_completed_quests = False

        if not hasattr(store, "phone_gifts_bought_chapter") or not isinstance(store.phone_gifts_bought_chapter, dict):
            store.phone_gifts_bought_chapter = {}

        # Garante que quests antigas tenham o campo `target` quando forem encontros
        if hasattr(store, "available_quests") and isinstance(store.available_quests, list):
            for q in store.available_quests:
                if "reward_affinity" in q and "target" not in q:
                    sender = str(q.get("sender", "")).lower()
                    if "katia" in sender:
                        q["target"] = "katia"
                    elif "samantha" in sender:
                        q["target"] = "samantha"
                    elif "larissa" in sender:
                        q["target"] = "larissa"
                    elif "huey" in sender or "aline" in sender:
                        q["target"] = "huey"
                    elif "camille" in sender:
                        q["target"] = "camille"
                    else:
                        q["target"] = "nicole"

    config.after_load_callbacks.append(phone_ensure_defaults)

    def phone_get_wallpaper():
        wp_id = getattr(store, "current_wallpaper_id", "dark")
        for w in PHONE_WALLPAPER_CATALOG:
            if w["id"] == wp_id:
                return w
        return PHONE_WALLPAPER_CATALOG[0]

    def phone_relationship_label(rel_key):
        labels = {
            "stranger": __("Estranha"),
            "acquaintance": __("Conhecida"),
            "friend": __("Amiga"),
            "close_friend": __("Próxima"),
            "romantic": __("Romântico"),
        }
        return labels.get(rel_key, __("Estranha"))

    def phone_unread_messages_count():
        quests = getattr(store, "available_quests", []) or []
        count = 0
        for q in quests:
            if q.get("completed", False):
                continue
            if "reward_affinity" in q and not phone_character_available(q.get("target", "nicole")):
                continue
            count += 1
        return count

    def phone_money():
        return int(getattr(store, "player_stats", {}).get("money", 0))

    def phone_energy():
        return int(getattr(store, "player_stats", {}).get("energy", 0))

    def phone_buy_item(item):
        char_key = item["char_key"]
        if not phone_character_available(char_key):
            renpy.notify(__("Você ainda não conheceu essa personagem!"))
            return False
        if phone_gift_bought_this_chapter(char_key):
            renpy.notify(__("Você já comprou um presente para ela neste capítulo."))
            return False
        price = phone_effective_price(item["price"])
        if phone_money() < price:
            renpy.notify(__("Dinheiro insuficiente!"))
            return False
        bonus = phone_empathy_affinity_bonus()
        total_affinity = item["affinity"] + bonus
        update_player_stat("money", -price)
        add_affinity_points(char_key, total_affinity, __("Presente pelo celular"))
        store.phone_gifts_bought_chapter["{}:{}".format(phone_current_chapter_num(), char_key)] = True
        renpy.notify(__("Comprado! +") + str(total_affinity) + " " + __("afinidade com ") + item["target"])
        renpy.restart_interaction()
        return True

    def phone_accept_quest(q):
        if q.get("completed", False):
            return False
        if "reward_money" in q:
            cost_energy = q["cost_energy"]
            if phone_energy() < cost_energy:
                renpy.notify(__("Energia insuficiente!"))
                return False
            update_player_stat("energy", -cost_energy)
            update_player_stat("money", q["reward_money"])
            q["completed"] = True
            renpy.notify(__("Trabalho concluído!"))
            renpy.restart_interaction()
            return True
        elif "reward_affinity" in q:
            target = q.get("target", "nicole")
            if not phone_character_available(target):
                renpy.notify(__("Você ainda não conheceu essa personagem!"))
                return False
            cost_money = q["cost_money"]
            if phone_money() < cost_money:
                renpy.notify(__("Dinheiro insuficiente!"))
                return False
            bonus = phone_empathy_affinity_bonus()
            total_affinity = q["reward_affinity"] + bonus
            update_player_stat("money", -cost_money)
            add_affinity_points(target, total_affinity, __("Encontro pelo celular"))
            q["completed"] = True
            renpy.notify(__("Encontro incrível! Afinidade aumentou."))
            renpy.restart_interaction()
            return True
        return False

    def phone_select_or_buy_wallpaper(w):
        wp_id = w["id"]
        unlocked = getattr(store, "unlocked_wallpaper_ids", ["dark"])
        if wp_id in unlocked or w["price"] == 0:
            if wp_id not in unlocked:
                unlocked.append(wp_id)
            store.current_wallpaper_id = wp_id
            store.current_wallpaper = w["color"]
            renpy.notify(__("Fundo aplicado: ") + __(w["name"]))
            renpy.restart_interaction()
            return True

        if phone_money() < w["price"]:
            renpy.notify(__("Dinheiro insuficiente!"))
            return False

        update_player_stat("money", -w["price"])
        unlocked.append(wp_id)
        store.current_wallpaper_id = wp_id
        store.current_wallpaper = w["color"]
        renpy.notify(__("Fundo desbloqueado e aplicado!"))
        renpy.restart_interaction()
        return True

    def phone_home_or_close():
        if getattr(store, "phone_app", "home") != "home":
            store.phone_app = "home"
            renpy.restart_interaction()
        else:
            renpy.hide_screen("celular_ui")

# ==============================================================================
# Botão flutuante HUD (mantido para compatibilidade)
# ==============================================================================
screen hud_celular():
    zorder 90

    frame:
        background None
        xalign 0.98
        yalign 0.85

        $ _badge_count = phone_unread_messages_count()

        button:
            xysize (58, 72)
            background Solid("#141824ee")
            hover_background Solid("#2a3452ff")
            padding (4, 4)
            action Show("celular_ui")
            tooltip _("Abrir Celular")

            fixed:
                text "📱" align (0.5, 0.5) size 28
                if _badge_count > 0:
                    frame:
                        background Solid("#ef4444")
                        xysize (22, 22)
                        xalign 1.0
                        yalign 0.0
                        padding (0, 0)
                        text "[_badge_count]" size 11 color "#ffffff" bold True align (0.5, 0.5)

# ==============================================================================
# Moldura principal do Smartphone (NimeOS 2.0)
# ==============================================================================
screen celular_ui():
    zorder 200
    modal True
    on "hide" action SetVariable("phone_app", "home")

    $ wp = phone_get_wallpaper()
    $ _day_num = getattr(store, "dia_atual", 1)
    $ _period_name = get_nome_periodo(getattr(store, "periodo_atual", 1))
    $ _money_val = phone_money()

    # Backdrop escurecido (clicar fora fecha o celular)
    button:
        xfill True
        yfill True
        background Solid("#000000aa")
        action Hide("celular_ui")

    # Carcaça externa do smartphone
    frame at phone_slide_in:
        xalign 0.5
        yalign 0.5
        xsize 416
        ysize 736
        background Solid("#090b10")
        padding (12, 12)

        # Tela interna com wallpaper ativo
        frame:
            xfill True
            yfill True
            background Solid(wp["color"])
            padding (0, 0)

            vbox:
                xfill True
                yfill True
                spacing 0

                # Barra de status superior (Dia/Período, Notch e Dinheiro)
                frame:
                    xfill True
                    ysize 40
                    background Solid("#00000055")
                    padding (14, 6)

                    hbox:
                        xfill True
                        yalign 0.5
                        text _("D") + str(_day_num) + " • " + _period_name size 13 color "#f1f5f9" bold True yalign 0.5
                        frame:
                            background Solid("#090b10")
                            xysize (68, 12)
                            xalign 0.5
                            yalign 0.5
                        text "$" + str(_money_val) size 13 color "#4ade80" bold True xalign 1.0 yalign 0.5

                # Área de conteúdo do app ativo
                frame:
                    xfill True
                    ysize 610
                    background None
                    padding (16, 14)

                    if phone_app == "home":
                        use phone_app_home(wp)
                    elif phone_app == "contacts":
                        use phone_app_contacts(wp)
                    elif phone_app == "notes":
                        use phone_app_notes(wp)
                    elif phone_app == "shop":
                        use phone_app_shop(wp)
                    elif phone_app == "messages":
                        use phone_app_messages(wp)
                    elif phone_app == "wallpapers":
                        use phone_app_wallpapers(wp)
                    elif phone_app == "status":
                        use phone_app_status(wp)

                # Barra de navegação inferior (Voltar/Home + Fechar)
                frame:
                    xfill True
                    ysize 62
                    background Solid("#00000055")
                    padding (16, 8)

                    hbox:
                        xfill True
                        yalign 0.5

                        textbutton (_("← Início") if phone_app != "home" else _("⌂ Início")):
                            action Function(phone_home_or_close)
                            text_size 15
                            text_color "#e2e8f0"
                            text_hover_color wp["accent"]
                            background None
                            yalign 0.5

                        textbutton _("✕ Fechar"):
                            action Hide("celular_ui")
                            text_size 15
                            text_color "#f87171"
                            text_hover_color "#fca5a5"
                            background None
                            xalign 1.0
                            yalign 0.5

# ==============================================================================
# Subcomponente: Ícone de App da Tela Inicial
# ==============================================================================
screen phone_app_tile(icon, label_text, color_hex, target_app, wp, badge=0):
    button:
        xsize 172
        ysize 108
        background Solid(wp["card"])
        hover_background Solid(wp["accent"] + "33")
        padding (10, 10)
        action SetVariable("phone_app", target_app)

        fixed:
            vbox:
                align (0.5, 0.5)
                spacing 6

                frame:
                    background Solid(color_hex)
                    xysize (46, 46)
                    xalign 0.5
                    padding (0, 0)
                    text icon align (0.5, 0.5) size 22 color "#ffffff"

                text label_text size 14 color wp["text"] bold True xalign 0.5

            if badge > 0:
                frame:
                    background Solid("#ef4444")
                    xysize (24, 24)
                    xalign 0.98
                    yalign 0.02
                    padding (0, 0)
                    text "[badge]" size 11 color "#ffffff" bold True align (0.5, 0.5)

# ==============================================================================
# App: Tela Inicial (Home)
# ==============================================================================
screen phone_app_home(wp):
    $ _energy = phone_energy()
    $ _memories = len(getattr(store, "shared_memories", []))
    $ _unread = phone_unread_messages_count()

    vbox:
        xfill True
        spacing 16

        # Cartão de boas-vindas e energia rápida
        frame:
            xfill True
            background Solid(wp["card"])
            padding (14, 12)

            vbox:
                spacing 6
                hbox:
                    xfill True
                    text _("NimeOS 2.0") size 18 color wp["text"] bold True
                    text ("⚡ " + str(_energy) + "/100") size 13 color "#facc15" bold True xalign 1.0 yalign 0.5
                bar:
                    value _energy
                    range 100
                    xfill True
                    ysize 8
                    left_bar Solid("#facc15")
                    right_bar Solid("#00000044")
                text (_("Memórias registradas: ") + str(_memories)) size 12 color wp["subtext"]

        # Grade 2x3 de aplicativos
        grid 2 3:
            xalign 0.5
            spacing 14

            use phone_app_tile("👥", _("Contatos"), "#eab308", "contacts", wp)
            use phone_app_tile("💬", _("Mensagens"), "#0ea5e9", "messages", wp, badge=_unread)
            use phone_app_tile("🛒", _("Loja"), "#f43f5e", "shop", wp)
            use phone_app_tile("📝", _("Notas"), "#06b6d4", "notes", wp)
            use phone_app_tile("🖼️", _("Fundos"), "#a855f7", "wallpapers", wp)
            use phone_app_tile("📊", _("Status"), "#22c55e", "status", wp)

        null height 6
        text _("Bem-vindo ao NimeOS.") size 12 color wp["subtext"] xalign 0.5 italic True

# ==============================================================================
# App: Contatos / Relacionamentos
# ==============================================================================
screen phone_app_contacts(wp):
    vbox:
        xfill True
        yfill True
        spacing 10

        text _("👥 Relacionamentos") size 20 color wp["text"] bold True

        viewport:
            xfill True
            ysize 520
            mousewheel True
            scrollbars "vertical"

            vbox:
                xfill True
                spacing 10

                for char_key, char_name, accent in PHONE_CHARACTERS:
                    $ _pts = getattr(store, "points_" + char_key, 0)
                    $ _rel = getattr(store, "relationship_" + char_key, "stranger")
                    $ _rel_label = phone_relationship_label(_rel)
                    $ _initial = char_name[0]

                    frame:
                        xfill True
                        background Solid(wp["card"])
                        padding (12, 10)

                        hbox:
                            xfill True
                            spacing 10
                            yalign 0.5

                            frame:
                                background Solid(accent)
                                xysize (38, 38)
                                padding (0, 0)
                                yalign 0.5
                                text _initial align (0.5, 0.5) size 18 color "#ffffff" bold True

                            vbox:
                                xfill True
                                spacing 4
                                hbox:
                                    xfill True
                                    text char_name size 15 color wp["text"] bold True
                                    text "[_pts]/100" size 13 color accent bold True xalign 1.0 yalign 0.5
                                bar:
                                    value _pts
                                    range 100
                                    xfill True
                                    ysize 7
                                    left_bar Solid(accent)
                                    right_bar Solid("#00000044")
                                text _rel_label size 11 color wp["subtext"]

# ==============================================================================
# App: Notas & Memórias Compartilhadas
# ==============================================================================
screen phone_app_notes(wp):
    $ _memories = getattr(store, "shared_memories", []) or []
    $ _moments = getattr(store, "emotional_moments_unlocked", []) or []

    vbox:
        xfill True
        yfill True
        spacing 10

        hbox:
            xfill True
            text _("📝 Notas Compartilhadas") size 18 color wp["text"] bold True
            text (str(len(_memories) + len(_moments))) size 13 color wp["accent"] bold True xalign 1.0 yalign 0.5

        viewport:
            xfill True
            ysize 520
            mousewheel True
            scrollbars "vertical"

            vbox:
                xfill True
                spacing 10

                if len(_memories) == 0 and len(_moments) == 0:
                    frame:
                        xfill True
                        background Solid(wp["card"])
                        padding (16, 20)
                        text _("Nenhuma memória registrada ainda...") size 14 color wp["subtext"] italic True xalign 0.5
                else:
                    if len(_memories) > 0:
                        text _("Memórias") size 13 color wp["accent"] bold True
                        for memory in _memories:
                            frame:
                                xfill True
                                background Solid(wp["card"])
                                padding (12, 10)
                                vbox:
                                    spacing 4
                                    if isinstance(memory, dict):
                                        text str(memory.get("description", "")) size 13 color wp["text"]
                                        $ _chars = memory.get("characters", [])
                                        $ _chap = memory.get("chapter", "")
                                        $ _meta = ", ".join(str(c).title() for c in _chars) if isinstance(_chars, (list, tuple)) else str(_chars)
                                        if _meta or _chap:
                                            text (_("Cap. ") + str(_chap) + (" • " + _meta if _meta else "")) size 11 color wp["subtext"]
                                    else:
                                        text str(memory) size 13 color wp["text"]

                    if len(_moments) > 0:
                        null height 4
                        text _("Momentos Emocionais") size 13 color "#f472b6" bold True
                        for moment in _moments:
                            frame:
                                xfill True
                                background Solid(wp["card"])
                                padding (12, 10)
                                text (str(moment.get("description", "")) if isinstance(moment, dict) else str(moment)) size 13 color wp["text"]

# ==============================================================================
# App: Loja (NimeStore)
# ==============================================================================
screen phone_app_shop(wp):
    $ _money = phone_money()
    $ _empathy = phone_empathy_level()
    $ _bonus = phone_empathy_affinity_bonus()

    vbox:
        xfill True
        yfill True
        spacing 8

        hbox:
            xfill True
            text _("🛒 NimeStore") size 20 color wp["text"] bold True
            text ("$" + str(_money)) size 15 color "#4ade80" bold True xalign 1.0 yalign 0.5

        if _empathy >= 20:
            text _("Bônus Empatia: 15% de desconto +2 afinidade!") size 11 color "#f472b6" bold True
        elif _empathy >= 10:
            text _("Bônus Empatia: +2 afinidade nos presentes!") size 11 color "#f472b6" bold True
        else:
            text _("1 presente por personagem por capítulo.") size 11 color wp["subtext"]

        viewport:
            xfill True
            ysize 500
            mousewheel True
            scrollbars "vertical"

            vbox:
                xfill True
                spacing 10

                for item in store_items:
                    $ _avail = phone_character_available(item["char_key"])
                    $ _already = phone_gift_bought_this_chapter(item["char_key"])
                    $ _price = phone_effective_price(item["price"])
                    $ _total_aff = item["affinity"] + _bonus
                    $ _can_buy = _avail and (not _already) and (_money >= _price)
                    frame:
                        xfill True
                        background Solid(wp["card"])
                        padding (12, 10)

                        vbox:
                            spacing 6
                            hbox:
                                xfill True
                                text item["name"] size 15 color wp["text"] bold True
                                text ("$" + str(_price)) size 14 color ("#4ade80" if _can_buy else "#f87171") bold True xalign 1.0

                            text (_("Presente para: ") + item["target"] + " (+" + str(_total_aff) + " " + _("Afinidade") + ")") size 12 color item["color"]

                            if not _avail:
                                text _("Disponível após conhecer a personagem.") size 11 color wp["subtext"] italic True
                            elif _already:
                                text _("Já comprado neste capítulo.") size 11 color "#4ade80" bold True
                            else:
                                textbutton (_("Comprar") if _can_buy else _("Saldo insuficiente")):
                                    background Solid(wp["accent"] if _can_buy else "#00000044")
                                    hover_background Solid("#22c55e" if _can_buy else "#00000044")
                                    padding (12, 6)
                                    text_size 13
                                    text_color ("#ffffff" if _can_buy else wp["subtext"])
                                    action [Function(phone_buy_item, item), SensitiveIf(_can_buy)]

# ==============================================================================
# App: Mensagens & Quests
# ==============================================================================
screen phone_app_messages(wp):
    $ _quests = getattr(store, "available_quests", []) or []
    $ _money = phone_money()
    $ _energy = phone_energy()
    $ _pending = [
        q for q in _quests
        if (not q.get("completed", False)) and (
            ("reward_affinity" not in q) or phone_character_available(q.get("target", "nicole"))
        )
    ]
    $ _done = [q for q in _quests if q.get("completed", False)]

    vbox:
        xfill True
        yfill True
        spacing 10

        hbox:
            xfill True
            text _("💬 Mensagens & Quests") size 18 color wp["text"] bold True
            textbutton (_("Ver Pendentes") if phone_show_completed_quests else (_("Histórico (") + str(len(_done)) + ")")):
                action ToggleVariable("phone_show_completed_quests")
                background None
                text_size 12
                text_color wp["accent"]
                xalign 1.0
                yalign 0.5

        viewport:
            xfill True
            ysize 520
            mousewheel True
            scrollbars "vertical"

            vbox:
                xfill True
                spacing 10

                $ _display_list = _done if phone_show_completed_quests else _pending

                if len(_display_list) == 0:
                    frame:
                        xfill True
                        background Solid(wp["card"])
                        padding (16, 20)
                        text (_("Nenhuma quest concluída ainda.") if phone_show_completed_quests else _("Todas as mensagens foram respondidas!")) size 14 color wp["subtext"] italic True xalign 0.5
                else:
                    for q in _display_list:
                        frame:
                            xfill True
                            background Solid(wp["card"])
                            padding (12, 10)

                            vbox:
                                spacing 5
                                hbox:
                                    xfill True
                                    text q["sender"] size 14 color "#facc15" bold True
                                    if q.get("completed", False):
                                        text _("Concluída") size 11 color "#4ade80" bold True xalign 1.0

                                text q["title"] size 14 color wp["text"]

                                if not q.get("completed", False):
                                    if "reward_money" in q:
                                        $ _ok = _energy >= q["cost_energy"]
                                        text (_("Recompensa: $") + str(q["reward_money"]) + " | " + _("Custo: ") + str(q["cost_energy"]) + " " + _("Energia")) size 12 color wp["subtext"]
                                        textbutton _("Aceitar Trabalho"):
                                            background Solid("#0ea5e9" if _ok else "#00000044")
                                            hover_background Solid("#38bdf8" if _ok else "#00000044")
                                            padding (12, 6)
                                            text_size 13
                                            text_color ("#ffffff" if _ok else wp["subtext"])
                                            action [Function(phone_accept_quest, q), SensitiveIf(_ok)]
                                    elif "reward_affinity" in q:
                                        $ _ok = _money >= q["cost_money"]
                                        text (_("Custo do Encontro: $") + str(q["cost_money"]) + " | +" + str(q["reward_affinity"]) + " " + _("Afinidade")) size 12 color wp["subtext"]
                                        textbutton _("Sair em Encontro"):
                                            background Solid("#ec4899" if _ok else "#00000044")
                                            hover_background Solid("#f472b6" if _ok else "#00000044")
                                            padding (12, 6)
                                            text_size 13
                                            text_color ("#ffffff" if _ok else wp["subtext"])
                                            action [Function(phone_accept_quest, q), SensitiveIf(_ok)]

# ==============================================================================
# App: Fundos (Wallpapers)
# ==============================================================================
screen phone_app_wallpapers(wp):
    $ _unlocked = getattr(store, "unlocked_wallpaper_ids", ["dark"])
    $ _money = phone_money()

    vbox:
        xfill True
        yfill True
        spacing 10

        hbox:
            xfill True
            text _("🖼️ Fundos") size 20 color wp["text"] bold True
            text ("$" + str(_money)) size 15 color "#4ade80" bold True xalign 1.0 yalign 0.5

        text _("Apenas cosmético — não afeta a história.") size 11 color wp["subtext"] italic True

        viewport:
            xfill True
            ysize 500
            mousewheel True
            scrollbars "vertical"

            vbox:
                xfill True
                spacing 10

                for w in PHONE_WALLPAPER_CATALOG:
                    $ _is_active = (current_wallpaper_id == w["id"])
                    $ _is_owned = (w["id"] in _unlocked or w["price"] == 0)
                    $ _can_buy = _money >= w["price"]

                    frame:
                        xfill True
                        background Solid(w["color"])
                        padding (12, 10)

                        hbox:
                            xfill True
                            yalign 0.5

                            vbox:
                                spacing 3
                                text _(w["name"]) size 15 color w["text"] bold True
                                if _is_active:
                                    text _("Ativo") size 12 color "#22c55e" bold True
                                elif _is_owned:
                                    text _("Desbloqueado") size 12 color w["subtext"]
                                else:
                                    text ("$" + str(w["price"])) size 12 color ("#4ade80" if _can_buy else "#f87171") bold True

                            if not _is_active:
                                if _is_owned:
                                    textbutton _("Aplicar"):
                                        xalign 1.0
                                        yalign 0.5
                                        background Solid(w["accent"])
                                        padding (12, 6)
                                        text_size 13
                                        text_color "#ffffff"
                                        action Function(phone_select_or_buy_wallpaper, w)
                                else:
                                    textbutton _("Comprar"):
                                        xalign 1.0
                                        yalign 0.5
                                        background Solid(w["accent"] if _can_buy else "#00000044")
                                        padding (12, 6)
                                        text_size 13
                                        text_color ("#ffffff" if _can_buy else w["subtext"])
                                        action [Function(phone_select_or_buy_wallpaper, w), SensitiveIf(_can_buy)]

# ==============================================================================
# App: Status do Jogador
# ==============================================================================
screen phone_app_status(wp):
    $ _stats = getattr(store, "player_stats", {})
    $ _empathy = getattr(store, "player_empathy_level", 0)
    $ _status_rows = [
        (_("Energia"), _stats.get("energy", 0), "#facc15"),
        (_("Inteligência"), _stats.get("intelligence", 0), "#38bdf8"),
        (_("Carisma"), _stats.get("charisma", 0), "#f472b6"),
        (_("Criatividade"), _stats.get("creativity", 0), "#c084fc"),
        (_("Físico"), _stats.get("fitness", 0), "#4ade80"),
        (_("Empatia"), _empathy, "#fb7185"),
    ]

    vbox:
        xfill True
        yfill True
        spacing 12

        text _("📊 Meu Status") size 20 color wp["text"] bold True

        frame:
            xfill True
            background Solid(wp["card"])
            padding (14, 12)
            hbox:
                xfill True
                text _("Saldo disponível") size 14 color wp["subtext"]
                text ("$" + str(phone_money())) size 18 color "#4ade80" bold True xalign 1.0

        vbox:
            xfill True
            spacing 10
            for _label, _val, _color in _status_rows:
                frame:
                    xfill True
                    background Solid(wp["card"])
                    padding (12, 10)
                    vbox:
                        spacing 4
                        hbox:
                            xfill True
                            text _label size 14 color wp["text"] bold True
                            text "[_val]/100" size 13 color _color bold True xalign 1.0
                        bar:
                            value _val
                            range 100
                            xfill True
                            ysize 8
                            left_bar Solid(_color)
                            right_bar Solid("#00000044")
