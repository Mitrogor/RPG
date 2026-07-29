from  myClasses  import *
import time
import random

def battle(player, enemy):
    print("-" * 30)
    print("--- 🔔 БОЙ НАЧИНАЕТСЯ! ---")
    while player.is_alive() and enemy.is_alive(): 
        time.sleep(2.0)  # Пауза для драматизма

        # --- Ход Игрока ---
        # Нам не важно, Воин это или Маг. Метод attack() сам разберется, что делать.
        player.attack(enemy)

        # Проверка победы сразу после удара
        if not enemy.is_alive():
            print(f"\n🏆 {player.name} ОДЕРЖАЛ ПОБЕДУ!")
            break
        time.sleep(2.0)
        # --- Ход Врага ---
        enemy.attack(player)
        print()
        # Проверка поражения
        if not player.is_alive():
            print(f"\n💀 {player.name} пал в бою... Game Over.")
            break

        # --- Дополнительная логика (Фишка ООП) ---
        # Если герой сильно побит, он может попытаться полечиться
        # Проверяем: если здоровье меньше 30% и повезло с рандомом
        if player.health < player.max_health/2:
            print(" 🚑 Герой пытается найти зелье в сумке...")
            for i in range(3):
                print('.', end='')
                time.sleep(1.0)
            print(" 🍾 Герой выпивает найденное зелье...")
            potion = random.choice(range(10, 100))
            if potion >= 10  and potion <= 30:
                potion_name = "малое зелье здоровья"
            elif potion >= 40  and potion <= 60:
                potion_name = "Среднее зелье здоровья"
            else:
                potion_name = "Больщое зелье здоровья"
            player.heal(potion_name,potion)  # Этот метод есть только у Hero и его наследников!
    print("-" * 30)
    return 