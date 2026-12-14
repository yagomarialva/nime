# Definição de músicas do jogo e sistema automático de temas ("voz") e ambientes
# Cada personagem principal possui seu tema musical tocado enquanto sua caixa de diálogo está ativa.
# Quando a personagem termina de falar (narrador, mc ou personagem sem tema), o tema cessa e inicia
# o tema da próxima personagem ou a música ambiente do background atual.

# Músicas de menu e interface
define audio.main_menu = "sounds/menu.mp3"
define audio.game_menu = "music/menu.mp3"

# Músicas de ambiente (backgrounds)
define audio.campus_ambient = "music/jardins.mp3"
define audio.auditorium_ambient = "music/auditorio.mp3"
define audio.library_ambient = "music/biblioteca.mp3"
define audio.cafe_ambient = "music/cafeteira.mp3"
define audio.beach_ambient = "music/praia.mp3"
define audio.sports_ambient = "music/quadra_de_voley.mp3"

# Músicas emocionais / placeholders mantidos para compatibilidade
define audio.cinema_ambient = "music/cafeteira.mp3"
define audio.happy_moment = "music/jardins.mp3"
define audio.sad_moment = "music/biblioteca.mp3"
define audio.romantic_moment = "music/praia.mp3"
define audio.mysterious_moment = "music/auditorio.mp3"

# Músicas de eventos especiais
define audio.festival = "music/cafeteira.mp3"
define audio.party = "music/cafeteira.mp3"
define audio.study_session = "music/biblioteca.mp3"

# Músicas de personagens (temas / "voz")
define audio.nicole_theme = "music/nicole.mp3"
define audio.camille_theme = "music/camille.mp3"
define audio.katia_theme = "music/katia.mp3"
define audio.huey_theme = "music/huey.mp3"
define audio.samantha_theme = "music/samantha.mp3"
define audio.larissa_theme = "music/larissa.mp3"

# Músicas de transição e final
define audio.chapter_transition = "music/menu.mp3"
define audio.scene_transition = "music/menu.mp3"
define audio.ending_theme = "music/menu.mp3"
define audio.credits = "music/menu.mp3"

init -2 python:
    # Tema musical de cada personagem (tocado como "voz" durante sua fala)
    CHARACTER_THEME_MUSIC = {
        "nicole": "music/nicole.mp3",
        "camille": "music/camille.mp3",
        "katia": "music/katia.mp3",
        "huey": "music/huey.mp3",
        "samantha": "music/samantha.mp3",
        "larissa": "music/larissa.mp3",
    }

    # Canais dedicados (um por personagem + um de ambiente) para pausar e retomar do ponto exato
    CHARACTER_THEME_CHANNELS = {
        tag: f"theme_{tag}" for tag in CHARACTER_THEME_MUSIC
    }
    AMBIENT_CHANNEL = "ambient"

    for _ch_name in [AMBIENT_CHANNEL] + list(CHARACTER_THEME_CHANNELS.values()):
        renpy.music.register_channel(
            _ch_name,
            mixer="music",
            loop=True,
            stop_on_mute=True,
        )

    # Tempos de transição suave (crossfade) ao trocar de personagem ou voltar ao ambiente
    THEME_FADE_OUT = 0.45
    THEME_FADE_IN = 0.55

    import threading

    _channel_tokens = {
        ch: 0 for ch in [AMBIENT_CHANNEL] + list(CHARACTER_THEME_CHANNELS.values())
    }
    _channel_timers = {}
    _active_audio_channel = None

    def _cancel_pause_timer(ch):
        t = _channel_timers.pop(ch, None)
        if t is not None:
            try:
                t.cancel()
            except Exception:
                pass

    def _fade_out_and_pause(ch, duration=THEME_FADE_OUT):
        _cancel_pause_timer(ch)
        _channel_tokens[ch] = _channel_tokens.get(ch, 0) + 1
        token = _channel_tokens[ch]
        try:
            renpy.music.set_volume(0.0, delay=duration, channel=ch)
        except Exception:
            pass

        def _do_pause():
            if _channel_tokens.get(ch) == token:
                try:
                    renpy.music.set_pause(True, channel=ch)
                except Exception:
                    pass

        timer = threading.Timer(duration + 0.05, _do_pause)
        timer.daemon = True
        _channel_timers[ch] = timer
        timer.start()

    def _fade_in_channel(ch, track_path, duration=THEME_FADE_IN):
        global _active_audio_channel
        _cancel_pause_timer(ch)
        _channel_tokens[ch] = _channel_tokens.get(ch, 0) + 1

        currently_loaded = renpy.music.get_playing(channel=ch)
        is_same_active = (_active_audio_channel == ch and currently_loaded == track_path)

        if is_same_active:
            renpy.music.set_pause(False, channel=ch)
            renpy.music.set_volume(1.0, delay=duration, channel=ch)
            return

        if currently_loaded != track_path:
            renpy.music.set_volume(0.0, delay=0.0, channel=ch)
            renpy.music.play(
                track_path,
                channel=ch,
                loop=True,
                fadein=0.0,
            )
            renpy.music.set_pause(False, channel=ch)
            renpy.music.set_volume(1.0, delay=duration, channel=ch)
        else:
            # Retoma do ponto exato com fade-in suave
            renpy.music.set_pause(False, channel=ch)
            renpy.music.set_volume(1.0, delay=duration, channel=ch)

        _active_audio_channel = ch

    # Música ambiente por atributo de background (`scene bg <attr>`)
    BACKGROUND_AMBIENT_MUSIC = {
        # Auditório / institucional
        "auditorium": "music/auditorio.mp3",
        "auditorio": "music/auditorio.mp3",
        "comicio": "music/auditorio.mp3",
        "predio_adm": "music/auditorio.mp3",

        # Biblioteca / salas de estudo / laboratório / interno calmo
        "library": "music/biblioteca.mp3",
        "biblioteca": "music/biblioteca.mp3",
        "sala_estudo": "music/biblioteca.mp3",
        "escritorio": "music/biblioteca.mp3",
        "corredor_salas": "music/biblioteca.mp3",
        "sala_reuniao": "music/biblioteca.mp3",
        "sala_gremio": "music/biblioteca.mp3",
        "pc_room": "music/biblioteca.mp3",
        "lab": "music/biblioteca.mp3",
        "art_room": "music/biblioteca.mp3",
        "sala_arte": "music/biblioteca.mp3",
        "museum_hall": "music/biblioteca.mp3",
        "sculpture_exhibit": "music/biblioteca.mp3",
        "photo_exhibit": "music/biblioteca.mp3",
        "interactive_art": "music/biblioteca.mp3",
        "galeria_arte": "music/biblioteca.mp3",
        "galeria_arte_caos": "music/biblioteca.mp3",

        # Cafeteria / cinema / festas / restaurante / fliperama
        "cinema_cafe": "music/cafeteira.mp3",
        "cinema_cafeteria": "music/cafeteira.mp3",
        "cafeteria": "music/cafeteira.mp3",
        "cafe_artistic": "music/cafeteira.mp3",
        "cafe": "music/cafeteira.mp3",
        "restaurante_chique": "music/cafeteira.mp3",
        "cinema": "music/cafeteira.mp3",
        "cinema_katia_samantha": "music/cafeteira.mp3",
        "cinema_exhibition": "music/cafeteira.mp3",
        "cinema_lobby": "music/cafeteira.mp3",
        "cinema_lobby_empty": "music/cafeteira.mp3",
        "cinema_arcade": "music/cafeteira.mp3",
        "fliperama": "music/cafeteira.mp3",
        "mercado": "music/cafeteira.mp3",
        "pub": "music/cafeteira.mp3",
        "festa_boas_vindas": "music/cafeteira.mp3",
        "quintal_festa": "music/cafeteira.mp3",
        "republica_foto": "music/cafeteira.mp3",

        # Praia / luau / fogueira
        "praia_amanhecer": "music/praia.mp3",
        "praia_chegada": "music/praia.mp3",
        "fogueira_noite": "music/praia.mp3",

        # Quadra / esportes / ginásio
        "quadra_volei": "music/quadra_de_voley.mp3",
        "quadra": "music/quadra_de_voley.mp3",
        "ginasio": "music/quadra_de_voley.mp3",

        # Jardins / parque / campus / ruas / áreas externas
        "jardim_universidade": "music/jardins.mp3",
        "jardim": "music/jardins.mp3",
        "jardim_campus": "music/jardins.mp3",
        "jardim_botanico": "music/jardins.mp3",
        "botanic_lab": "music/jardins.mp3",
        "park": "music/jardins.mp3",
        "parque": "music/jardins.mp3",
        "park_tree": "music/jardins.mp3",
        "park_exit": "music/jardins.mp3",
        "park_field": "music/jardins.mp3",
        "campus": "music/jardins.mp3",
        "campus_morning": "music/jardins.mp3",
        "campus_day": "music/jardins.mp3",
        "campus_sunset": "music/jardins.mp3",
        "campus_night": "music/jardins.mp3",
        "campus_evening": "music/jardins.mp3",
        "campus_autumn": "music/jardins.mp3",
        "campus_festival": "music/jardins.mp3",
        "campus_principal": "music/jardins.mp3",
        "campus_noite": "music/jardins.mp3",
        "faculdade": "music/jardins.mp3",
        "muro_campus": "music/jardins.mp3",
        "pátio": "music/jardins.mp3",
        "estacionamento": "music/jardins.mp3",
        "ceu_estrelado": "music/jardins.mp3",
        "planetario": "music/jardins.mp3",
        "quintal": "music/jardins.mp3",
        "varanda": "music/jardins.mp3",
        "rua_aurora": "music/jardins.mp3",
        "rua_noite": "music/jardins.mp3",
        "city": "music/jardins.mp3",
        "cidade_entardecer": "music/jardins.mp3",
        "cidade_neve": "music/jardins.mp3",
        "sunset": "music/jardins.mp3",

        # Eventos e espaços pessoais das personagens (tema da personagem)
        "evento_camille": "music/camille.mp3",
        "quarto_camille": "music/camille.mp3",
        "evento_samantha": "music/samantha.mp3",
        "quarto_samantha": "music/samantha.mp3",
        "estudio_samantha": "music/samantha.mp3",
        "evento_nicole": "music/nicole.mp3",
        "flat_nicole": "music/nicole.mp3",
        "evento_katia": "music/katia.mp3",
        "quarto_katia": "music/katia.mp3",
        "evento_huey": "music/huey.mp3",
        "atelie_huey": "music/huey.mp3",
        "evento_larissa": "music/larissa.mp3",

        # Quartos e interiores calmos / noturnos (clima de biblioteca)
        "room": "music/biblioteca.mp3",
        "quarto": "music/biblioteca.mp3",
        "quarto_protagonista": "music/biblioteca.mp3",
        "quarto_protagonista_manha": "music/biblioteca.mp3",
        "quarto_protagonista_noite": "music/biblioteca.mp3",
        "casa_noite": "music/biblioteca.mp3",
        "casa_interior": "music/biblioteca.mp3",
        "casa_simples": "music/biblioteca.mp3",
        "sala_casa_noite": "music/biblioteca.mp3",
        "sala_escura": "music/biblioteca.mp3",
        "sala_luxo": "music/biblioteca.mp3",
        "cozinha_escura": "music/biblioteca.mp3",
        "republica_noite": "music/biblioteca.mp3",
        "republica_vazia": "music/biblioteca.mp3",
        "carta_manha": "music/biblioteca.mp3",
        "hospital_quarto": "music/biblioteca.mp3",

        # Casa de dia / tardes / áreas comuns / república (clima de jardins)
        "casa_dia": "music/jardins.mp3",
        "casa_tarde": "music/jardins.mp3",
        "casa_natal": "music/jardins.mp3",
        "sala_casa": "music/jardins.mp3",
        "sala_comum": "music/jardins.mp3",
        "sala_estar": "music/jardins.mp3",
        "sala_estar_baguncada": "music/jardins.mp3",
        "republica_manha": "music/jardins.mp3",
        "republica_saida": "music/jardins.mp3",

        # Cozinha e sala de jantar (clima de cafeteria)
        "sala_jantar": "music/cafeteira.mp3",
        "cozinha": "music/cafeteira.mp3",
    }

    def get_current_bg_ambient():
        try:
            attrs = renpy.get_attributes("bg", layer="master")
            if attrs:
                bg_name = attrs[0]
                return BACKGROUND_AMBIENT_MUSIC.get(bg_name)
        except Exception:
            pass
        return None

    def pause_all_theme_channels():
        """Pausa todos os canais de tema/ambiente com fade-out suave e libera o canal padrão."""
        global _active_audio_channel
        try:
            for ch in [AMBIENT_CHANNEL] + list(CHARACTER_THEME_CHANNELS.values()):
                _cancel_pause_timer(ch)
                _channel_tokens[ch] = _channel_tokens.get(ch, 0) + 1
                renpy.music.set_volume(0.0, delay=0.0, channel=ch)
                renpy.music.set_pause(True, channel=ch)
            _active_audio_channel = None
            renpy.music.set_volume(1.0, delay=0.25, channel="music")
            renpy.music.set_pause(False, channel="music")
        except Exception:
            pass

    def play_speaker_or_ambient_music(tag):
        """Faz crossfade suave pausando o canal anterior no ponto exato e retomando (ou
        iniciando) o tema da personagem que está falando ou o ambiente do background atual."""
        global _active_audio_channel
        try:
            # Pausa o canal padrão para não sobrepor chamadas antigas de `play music`
            renpy.music.set_pause(True, channel="music")

            target_file = CHARACTER_THEME_MUSIC.get(tag) if tag else None
            if target_file and renpy.loadable(target_file):
                target_ch = CHARACTER_THEME_CHANNELS[tag]
            else:
                bg_ambient = get_current_bg_ambient()
                if bg_ambient and renpy.loadable(bg_ambient):
                    target_ch = AMBIENT_CHANNEL
                    target_file = bg_ambient
                else:
                    target_ch = None
                    target_file = None

            # Faz fade-out e pausa todos os canais ativos que não são o destino
            for ch in [AMBIENT_CHANNEL] + list(CHARACTER_THEME_CHANNELS.values()):
                if ch != target_ch and (ch == _active_audio_channel):
                    _fade_out_and_pause(ch, THEME_FADE_OUT)

            if target_ch and target_file:
                _fade_in_channel(target_ch, target_file, THEME_FADE_IN)
            else:
                _active_audio_channel = None
        except Exception:
            pass
