import random

print("=== BRAWL ARENA v2.0 ===")

# 1. Escolha do Brawler
escolha_brawler = input("Escolha seu Brawler (1 - Corvo / 2 - Kenji): ")

if escolha_brawler == "2":
    nome_heroi = "Kenji"
    vida_heroi = 120
    vida_maxima = 120
    ataque_normal_nome = "Corte Duplo"
    dano_normal = 35
    super_nome = "Investida Fatiadora"
    dano_super = 65
    chance_esquiva = 0.35
else:
    nome_heroi = "Corvo"
    vida_heroi = 100
    vida_maxima = 100
    ataque_normal_nome = "Adagas Venenosas"
    dano_normal = 30
    super_nome = "Salto Super"
    dano_super = 60
    chance_esquiva = 0.50

# 2. Escolha da Dificuldade
dificuldade = input("Dificuldade (1 - Normal [150 HP] / 2 - Difícil [200 HP]): ")
if dificuldade == "2":
    vida_chefao = 200
    dano_chefao = 40
else:
    vida_chefao = 150
    dano_chefao = 35

super_carga = 0
acessorios = 2

print(f"\nBATALHA INICIADA: {nome_heroi} vs Robô Chefão!")

while vida_heroi > 0 and vida_chefao > 0:
    print(f"\n{nome_heroi}: {vida_heroi}/{vida_maxima} HP | Super: {super_carga}% | Acessórios: {acessorios} | Chefão: {vida_chefao} HP")
    acao = input(f"Escolha (1 - {ataque_normal_nome} [{dano_normal}] / 2 - {super_nome} [{dano_super}] / 3 - Acessório Cura [+30 HP]): ")

    if acao == "1":
        vida_chefao -= dano_normal
        super_carga = min(100, super_carga + 50)
        print(f"Você usou {ataque_normal_nome}! Super em {super_carga}%.")
    elif acao == "2":
        if super_carga == 100:
            vida_chefao -= dano_super
            super_carga = 0
            print(f"{super_nome.upper()}! Dano crítico de {dano_super}!")
        else:
            print("Super ainda não está carregado! Perdeu o turno!")
    elif acao == "3":
        if acessorios > 0:
            acessorios -= 1
            vida_heroi = min(vida_maxima, vida_heroi + 30)
            print(f"Acessório ativado! {nome_heroi} recuperou vida e agora tem {vida_heroi} HP.")
        else:
            print("Sem cargas de Acessório! Perdeu o turno!")
    else:
        print("Comando inválido! Perdeu a vez!")

    if vida_chefao > 0:
        if random.random() < chance_esquiva:
            print(f"O Robô atirou, mas {nome_heroi} DESVIOU com agilidade!")
        else:
            vida_heroi -= dano_chefao
            print(f"O laser acertou! Você perdeu {dano_chefao} HP.")

if vida_heroi > 0:
    print(f"\nVITÓRIA! {nome_heroi} derrotou o Robô Chefão! 🏆")
else:
    print(f"\nGAME OVER! O Robô Chefão derrotou {nome_heroi}. 💀")