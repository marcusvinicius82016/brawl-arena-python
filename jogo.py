import random

vida_corvo = 100
vida_chefao = 150
super_carga = 0

print("=== BRAWL ARENA: CORVO VS ROBÔ CHEFÃO ===")

while vida_corvo > 0 and vida_chefao > 0:
    print(f"\nCorvo: {vida_corvo} HP | Super: {super_carga}% | Chefão: {vida_chefao} HP")
    ataque = input("Escolha (1 - Adagas [30] / 2 - Salto Super [60]): ")

    if ataque == "1":
        vida_chefao -= 30
        super_carga = min(100, super_carga + 50)
        print("Você acertou as Adagas! Super carregou para", super_carga, "%")
    elif ataque == "2":
        if super_carga == 100:
            vida_chefao -= 60
            super_carga = 0
            print("SALTO SUPER! Dano crítico de 60!")
        else:
            print("Super ainda não está carregado! Você perdeu o turno!")
    else:
        print("Comando inválido! Perdeu a vez!")

    if vida_chefao > 0:
        esquiva = random.choice([True, False])
        if esquiva:
            print("O Robô atirou, mas o Corvo DESVIOU com agilidade!")
        else:
            vida_corvo -= 35
            print("O laser acertou! Você perdeu 35 HP.")

if vida_corvo > 0:
    print("\nVITÓRIA! O Corvo derrotou o Robô Chefão! 🏆")
else:
    print("\nGAME OVER! O Robô Chefão venceu a batalha. 💀")
