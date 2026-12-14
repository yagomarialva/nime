# Transforms reutilizáveis de palco (4, 5 e 6 posições horizontais sem sobreposição)
transform pos_4_1:
    xalign 0.125
    yalign 1.0

transform pos_4_2:
    xalign 0.375
    yalign 1.0

transform pos_4_3:
    xalign 0.625
    yalign 1.0

transform pos_4_4:
    xalign 0.875
    yalign 1.0

transform pos_5_1:
    xalign 0.10
    yalign 1.0

transform pos_5_2:
    xalign 0.30
    yalign 1.0

transform pos_5_3:
    xalign 0.50
    yalign 1.0

transform pos_5_4:
    xalign 0.70
    yalign 1.0

transform pos_5_5:
    xalign 0.90
    yalign 1.0

transform pos_6_1:
    xalign 0.08
    yalign 1.0

transform pos_6_2:
    xalign 0.25
    yalign 1.0

transform pos_6_3:
    xalign 0.42
    yalign 1.0

transform pos_6_4:
    xalign 0.58
    yalign 1.0

transform pos_6_5:
    xalign 0.75
    yalign 1.0

transform pos_6_6:
    xalign 0.92
    yalign 1.0

# Sistema automático de palco: garante sprite visível, evita sobreposição e traz quem fala para frente
init -1 python:
    STAGE_CHARACTER_TAGS = (
        "nicole",
        "katia",
        "larissa",
        "huey",
        "samantha",
        "camille",
        "professor_wendell",
    )

    def _get_stage_slots(count):
        if count <= 4:
            return [pos_4_1, pos_4_2, pos_4_3, pos_4_4]
        elif count == 5:
            return [pos_5_1, pos_5_2, pos_5_3, pos_5_4, pos_5_5]
        else:
            return [pos_6_1, pos_6_2, pos_6_3, pos_6_4, pos_6_5, pos_6_6]

    def make_ambient_callback():
        def _ambient_callback(event, interact=True, **kwargs):
            if event != "begin" or not interact:
                return
            play_speaker_or_ambient_music(None)
        return _ambient_callback

    def make_stage_callback(tag):
        def _stage_callback(event, interact=True, **kwargs):
            if event != "begin" or not interact:
                return
            play_speaker_or_ambient_music(tag)
            try:
                showing_now = renpy.get_showing_tags("master")
                showing_chars = [t for t in showing_now if t in STAGE_CHARACTER_TAGS]

                # 1. Se a personagem que vai falar não estiver visível, exibe automaticamente
                if not renpy.showing(tag, layer="master"):
                    new_chars = showing_chars + [tag]
                    n = len(new_chars)
                    if n == 1:
                        renpy.show(f"{tag} neutral", at_list=[center], layer="master")
                    elif n == 2:
                        existing_at = renpy.get_at_list(showing_chars[0], layer="master")
                        slot = left if (right in existing_at) else right
                        renpy.show(f"{tag} neutral", at_list=[slot], layer="master")
                    elif n == 3:
                        used = set()
                        for t in showing_chars:
                            for s in renpy.get_at_list(t, layer="master"):
                                used.add(s)
                        slot = next((s for s in (left, center, right) if s not in used), right)
                        renpy.show(f"{tag} neutral", at_list=[slot], layer="master")
                    else:
                        slots = _get_stage_slots(n)
                        for idx, t in enumerate(new_chars):
                            s = slots[idx % len(slots)]
                            if t == tag:
                                renpy.show(f"{t} neutral", at_list=[s], layer="master")
                            else:
                                renpy.show(t, at_list=[s], layer="master")
                    showing_chars = new_chars

                # 2. Se houver 4+ personagens visíveis e alguma sobreposição de slot, redistribui
                n = len(showing_chars)
                if n >= 4:
                    seen_at = set()
                    has_overlap = False
                    for t in showing_chars:
                        at_tuple = tuple(renpy.get_at_list(t, layer="master"))
                        if at_tuple in seen_at:
                            has_overlap = True
                            break
                        seen_at.add(at_tuple)
                    if has_overlap:
                        slots = _get_stage_slots(n)
                        for idx, t in enumerate(showing_chars):
                            renpy.show(t, at_list=[slots[idx % len(slots)]], layer="master")

                # 3. Quem fala fica na frente (zorder=20) das demais personagens visíveis (zorder=0)
                final_tags = renpy.get_showing_tags("master")
                for t in showing_chars:
                    if t in final_tags:
                        renpy.change_zorder("master", t, 20 if t == tag else 0)
            except Exception:
                pass
        return _stage_callback

# Definição dos personagens
define narrator = Character(None, callback=make_ambient_callback())  # Narrador sem nome
define nicole = Character("Nicole", color="#FF69B4", callback=make_stage_callback("nicole"))  # Cor opcional para o nome
define katia = Character("Katia", color="#8A2BE2", callback=make_stage_callback("katia"))
define larissa = Character("Larissa", color="#FFD700", callback=make_stage_callback("larissa"))
define huey = Character("Aline (Hu Wei)", color="#00CED1", callback=make_stage_callback("huey"))
define samantha = Character("Samantha", color="#FF4500", callback=make_stage_callback("samantha"))
define camille = Character("Camille", color="#32CD32", callback=make_stage_callback("camille"))
define professor_wendell = Character("Professor Wendell", color="#6202bbff", callback=make_stage_callback("professor_wendell"))
define wendell = professor_wendell
define reitor = Character("Reitor", color="#A52A2A", callback=make_ambient_callback())
define ex_camille = Character("Ex de Camille", color="#6A5ACD", callback=make_ambient_callback())
define ex_samantha = Character("Ex de Samantha", color="#FFD700", callback=make_ambient_callback())
define ex_nicole = Character("Ex de Nicole", color="#00CED1", callback=make_ambient_callback())
define ex_katia = Character("Ex de Katia", color="#FF4500", callback=make_ambient_callback())
define ex_huey = Character("Ex de Hu Wei", color="#32CD32", callback=make_ambient_callback())
define ex_larissa = Character("Ex de Larissa", color="#FF5733", callback=make_ambient_callback())
# Imagem de sombra genérica para emoções ausentes
image shadow = "images/characters/shadow.png"

# Personagens e emoções
image samantha happy = "images/characters/samantha/Samantha_happy.png" if renpy.exists("images/characters/samantha/Samantha_happy.png") else "images/characters/shadow.png"
image samantha neutral = "images/characters/samantha/Samantha_Neutral.png" if renpy.exists("images/characters/samantha/Samantha_Neutral.png") else "images/characters/shadow.png"
image samantha angry = "images/characters/samantha/samantha_angry.png" if renpy.exists("images/characters/samantha/samantha_angry.png") else "images/characters/shadow.png"
image samantha sad = "images/characters/samantha/Samantha_Sad.png" if renpy.exists("images/characters/samantha/Samantha_Sad.png") else "images/characters/shadow.png"
image samantha blush = "images/characters/samantha/samantha_blush.png" if renpy.exists("images/characters/samantha/samantha_blush.png") else "images/characters/shadow.png"
image samantha determined = "images/characters/samantha/Samantha_happy.png" if renpy.exists("images/characters/samantha/Samantha_happy.png") else "images/characters/shadow.png"
image samantha laugh = "images/characters/samantha/Samantha_happy.png" if renpy.exists("images/characters/samantha/Samantha_happy.png") else "images/characters/shadow.png"
image samantha bikini = "images/characters/samantha/samantha_bikini.png" if renpy.exists("images/characters/samantha/samantha_bikini.png") else "images/characters/shadow.png"

image nicole neutral = "images/characters/nicole/nicole_neutral.png" if renpy.exists("images/characters/nicole/nicole_neutral.png") else "images/characters/shadow.png"
image nicole happy = "images/characters/nicole/nicole_happy.png" if renpy.exists("images/characters/nicole/nicole_happy.png") else "images/characters/shadow.png"
image nicole angry = "images/characters/nicole/nicole_angry.png" if renpy.exists("images/characters/nicole/nicole_angry.png") else "images/characters/shadow.png"
image nicole sad = "images/characters/nicole/nicole_sad.png" if renpy.exists("images/characters/nicole/nicole_sad.png") else "images/characters/shadow.png"
image nicole blush = "images/characters/nicole/nicole_blush.png" if renpy.exists("images/characters/nicole/nicole_blush.png") else "images/characters/shadow.png"
image nicole bikini = "images/characters/nicole/nicole_bikini.png" if renpy.exists("images/characters/nicole/nicole_bikini.png") else "images/characters/shadow.png"

image katia neutral = "images/characters/katia/Katia_neutral.png" if renpy.exists("images/characters/katia/Katia_neutral.png") else "images/characters/shadow.png"
image katia blush = "images/characters/katia/katia_blush.png" if renpy.exists("images/characters/katia/katia_blush.png") else "images/characters/katia/katia_happy.png"
image katia angry = "images/characters/katia/katia_angry.png" if renpy.exists("images/characters/katia/katia_angry.png") else "images/characters/shadow.png"
image katia sad = "images/characters/katia/katia_sad.png" if renpy.exists("images/characters/katia/katia_sad.png") else "images/characters/katia/katia_angry.png"
image katia happy = "images/characters/katia/katia_happy.png" if renpy.exists("images/characters/katia/katia_happy.png") else "images/characters/shadow.png"
image katia bikini = "images/characters/katia/katia_bikini.png" if renpy.exists("images/characters/katia/katia_bikini.png") else "images/characters/shadow.png"

image larissa neutral = "images/characters/larissa/larissa_neutral.png" if renpy.exists("images/characters/larissa/larissa_neutral.png") else "images/characters/shadow.png"
image larissa happy = "images/characters/larissa/larissa_happy.png" if renpy.exists("images/characters/larissa/larissa_happy.png") else "images/characters/shadow.png"
image larissa voley = "images/characters/larissa/larissa_volei.png" if renpy.exists("images/characters/larissa/larissa_volei.png") else "images/characters/shadow.png"
image larissa angry = "images/characters/larissa/larissa_angry.png" if renpy.exists("images/characters/larissa/larissa_angry.png") else "images/characters/shadow.png"
image larissa sad = "images/characters/larissa/larissa_sad.png" if renpy.exists("images/characters/larissa/larissa_sad.png") else "images/characters/shadow.png"
image larissa blush = "images/characters/larissa/larissa_happy.png" if renpy.exists("images/characters/larissa/larissa_happy.png") else "images/characters/shadow.png"
image larissa laugh = "images/characters/larissa/larissa_happy.png" if renpy.exists("images/characters/larissa/larissa_happy.png") else "images/characters/shadow.png"
image larissa bikini = "images/characters/larissa/larissa_bikini.png" if renpy.exists("images/characters/larissa/larissa_bikini.png") else "images/characters/shadow.png"

image huey neutral = "images/characters/hu_wei/hu_wei_neutral.png" if renpy.exists("images/characters/hu_wei/hu_wei_neutral.png") else "images/characters/shadow.png"
image huey happy = "images/characters/hu_wei/hu_wei_happy.png" if renpy.exists("images/characters/hu_wei/hu_wei_happy.png") else "images/characters/shadow.png"
image huey angry = "images/characters/hu_wei/hu_wei_neutral.png" if renpy.exists("images/characters/hu_wei/hu_wei_neutral.png") else "images/characters/shadow.png"
image huey sad = "images/characters/hu_wei/hu_wei_blush.png" if renpy.exists("images/characters/hu_wei/hu_wei_blush.png") else "images/characters/shadow.png"
image huey voley = "images/characters/hu_wei/hu_wei_volei.png" if renpy.exists("images/characters/hu_wei/hu_wei_volei.png") else "images/characters/shadow.png"
image huey blush = "images/characters/hu_wei/hu_wei_blush.png" if renpy.exists("images/characters/hu_wei/hu_wei_blush.png") else "images/characters/shadow.png"
image huey gentle = "images/characters/hu_wei/hu_wei_neutral.png" if renpy.exists("images/characters/hu_wei/hu_wei_neutral.png") else "images/characters/shadow.png"
image huey bikini = "images/characters/hu_wei/hu_wei_bikini.png" if renpy.exists("images/characters/hu_wei/hu_wei_bikini.png") else "images/characters/shadow.png" 

image camille neutral = "images/characters/camille/camille_neutral.png" if renpy.exists("images/characters/camille/camille_neutral.png") else "images/characters/shadow.png"
image camille happy = "images/characters/camille/camille_happy.png" if renpy.exists("images/characters/camille/camille_happy.png") else "images/characters/shadow.png"
image camille angry = "images/characters/camille/camille_angry.png" if renpy.exists("images/characters/camille/camille_angry.png") else "images/characters/shadow.png"
image camille sad = "images/characters/camille/camille_sad.png" if renpy.exists("images/characters/camille/camille_sad.png") else "images/characters/shadow.png"
image camille blush = "images/characters/camille/camille_happy.png" if renpy.exists("images/characters/camille/camille_happy.png") else "images/characters/shadow.png"
image camille gentle = "images/characters/camille/camille_happy.png" if renpy.exists("images/characters/camille/camille_happy.png") else "images/characters/shadow.png"
image camille bikini = "images/characters/camille/camille_bikini.png" if renpy.exists("images/characters/camille/camille_bikini.png") else "images/characters/shadow.png"
image camille praia = "images/characters/camille/camille_praia.png" if renpy.exists("images/characters/camille/camille_praia.png") else "images/characters/shadow.png"

image professor_wendell neutral = "images/characters/professor_wendell/professor_wendell.png" if renpy.exists("images/characters/professor_wendell/professor_wendell.png") else "images/characters/shadow.png"
image professor_wendell happy = "images/characters/professor_wendell/wendel rindo.png" if renpy.exists("images/characters/professor_wendell/wendel rindo.png") else "images/characters/shadow.png"
image professor_wendell angry = "images/characters/professor_wendell/surpreso.png" if renpy.exists("images/characters/professor_wendell/surpreso.png") else "images/characters/shadow.png"
image professor_wendell sad = "images/characters/professor_wendell/professor_wendell.png" if renpy.exists("images/characters/professor_wendell/professor_wendell.png") else "images/characters/shadow.png"
image professor_wendell surprised = "images/characters/professor_wendell/surpreso.png" if renpy.exists("images/characters/professor_wendell/surpreso.png") else "images/characters/shadow.png"

# Imagens para personagens ex (mapeadas para shadow já que são personagens secundários)
image ex_nicole confident = "images/characters/shadow.png"
image ex_huey confident = "images/characters/shadow.png"
image ex_camille neutral = "images/characters/shadow.png"
image ex_samantha neutral = "images/characters/shadow.png"
image ex_katia neutral = "images/characters/shadow.png"
image ex_larissa neutral = "images/characters/shadow.png"

# Imagens para personagem "p" usado em cenas
image p happy = "images/characters/shadow.png"
image p neutral = "images/characters/shadow.png"

# Adicione esta linha no seu personagens.rpy
default nome = "Protagonista"
define mc = Character("[nome]", color="#ffffff", callback=make_ambient_callback())