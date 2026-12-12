label capitulo11_huey:
    scene bg planetario with fade
    
    narrator "Huey reservou o planetário municipal para nós dois. Uma sessão exclusiva sobre o alinhamento planetário de fim de ano — a nova inspiração para as telas dela."
    
    show huey happy at center
    
    huey "Olha essas cores, [nome]... O azul profundo com o dourado das estrelas parece uma aquarela viva. Nunca imaginei que a gente estaria aqui sozinhos."
    mc "Então foi o destino."
    
    show huey neutral at center
    huey "O destino é bonito demais pra ser só acaso. Foi... uma escolha."
    
    narrator "Ela apontou para o painel do projetor central, segurando o caderno de esboços."
    huey "Eu quero desenhar o momento exato em que os planetas se alinham, mas o projetor saiu do lugar. Você me ajuda a ajustar as órbitas?"
    
    $ init_orbits()
label loop_orbits_huey:
    call screen minigame_orbits
    
    if _return == "lose":
        huey "Os astros se perderam no céu... Vamos tentar alinhar de novo."
        $ init_orbits()
        jump loop_orbits_huey
        
    narrator "O projetor zumbiu e, de repente, todo o teto foi preenchido por um mar perfeito de estrelas e planetas perfeitamente alinhados."
    
    show huey blush at center
    huey "As órbitas... estão em harmonia. Exatamente como eu queria pintar."
    
    mc "Igual a gente."
    
    narrator "Ela olhou para as estrelas, e depois para mim. Fechou o caderno de esboços e deixou o lápis de lado."
    
    huey "Hoje, eu não quero desenhar. Só quero guardar esse momento na memória."
    
    scene bg planetario with dissolve
    narrator "Nos beijamos sob o universo projetado. Foi suave, vibrante, e mais bonito do que qualquer quadro que ela já tivesse pintado."
    
    call end_of_chapter_validation("capitulo12") from _call_end_of_chapter_validation_18
