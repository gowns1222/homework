import random
import time

hp = 100
damage = 5
locate = 1

def show_status():
    print(f"[ HP: {hp} ]   [ ATK: {damage} ]   [ LOC: {locate} ]")
    print("=" * 50)


def tprint(text, delay=0.01):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()


def attack_with_crit(base_damage):
    if random.randint(1, 100) <= 20:
        tprint("치명타 발생!")
        return base_damage * 2
    return base_damage


def event():
    global locate

    if locate == 15:
        mid_boss()
        return
    elif locate == 30:
        final_boss()
        return

    num = random.randint(1, 100)

    if num <= 50:
        monster()
    elif num <= 80:
        reward()
    else:
        trap()


def monster():
    global hp, damage, locate

    m_hp = random.randint(10, 30)
    m_dmg = random.randint(3, 10)

    while m_hp > 0 and hp > 0:
         
        show_status()

        tprint("몬스터를 만났습니다.\n")
        print(f"몬스터 체력: {m_hp} / 공격력: {m_dmg}\n")

        ans = input("행동 선택 (1: 공격, 2: 도망): ")

        if ans == "1":
            dmg = attack_with_crit(damage)
            m_hp -= dmg

            tprint(f"\n공격했습니다. 몬스터 체력: {m_hp}")

            if m_hp > 0:
                hp -= m_dmg
                tprint(f"몬스터가 반격했습니다. 내 체력: {hp}")

            input("\n엔터를 누르면 계속...")

        elif ans == "2":
            locate -= 1
            tprint("\n도망쳤습니다. 진행도 -1")
            input("\n엔터를 누르면 계속...")
            return

    if hp > 0:
        locate += 1
        tprint("\n몬스터를 처치했습니다. 진행도 +1")
        input("\n엔터를 누르면 계속...")


def mid_boss():
    global hp, damage, locate

    m_hp = 50
    m_dmg = 12

    while m_hp > 0 and hp > 0:
         
        show_status()

        tprint("중간 보스를 만났습니다.\n")
        print(f"보스 체력: {m_hp} / 공격력: {m_dmg}\n")

        input("공격하려면 엔터를 누르세요.\n")

        dmg = attack_with_crit(damage)
        m_hp -= dmg
        tprint(f"공격했습니다. 보스 체력: {m_hp}")

        if m_hp > 0:
            hp -= m_dmg
            tprint(f"보스가 반격했습니다. 내 체력: {hp}")

        input("\n엔터를 누르면 계속...")

    if hp > 0:
        locate += 1
        tprint("\n중간 보스를 처치했습니다.")
        input("\n엔터를 누르면 계속...")


def final_boss():
    global hp, damage, locate

    m_hp = 80
    m_dmg = 18

    while m_hp > 0 and hp > 0:
         
        show_status()

        tprint("최종 보스를 만났습니다.\n")
        print(f"보스 체력: {m_hp} / 공격력: {m_dmg}\n")

        input("공격하려면 엔터를 누르세요.\n")

        dmg = attack_with_crit(damage)
        m_hp -= dmg
        tprint(f"공격했습니다. 보스 체력: {m_hp}")

        if m_hp > 0:
            hp -= m_dmg
            tprint(f"보스가 반격했습니다. 내 체력: {hp}")

        input("\n엔터를 누르면 계속...")

    if hp > 0:
        locate += 1
        tprint("\n최종 보스를 처치했습니다.")
        input("\n엔터를 누르면 계속...")


def reward():
    global hp, damage, locate

     
    show_status()

    tprint("보상을 발견했습니다.\n")
    print("1. 체력 회복")
    print("2. 공격력 증가\n")

    while True:
        choice = input("선택하세요 (1 또는 2): ")
        if choice == "1" or choice == "2":
            break

    if choice == "1":
        heal = random.randint(15, 30)
        hp += heal
        tprint(f"\n체력을 {heal} 회복했습니다. 현재 체력: {hp}")
    else:
        up = random.randint(1, 5)
        damage += up
        tprint(f"\n공격력이 {up} 증가했습니다. 현재 공격력: {damage}")

    locate += 1
    input("\n엔터를 누르면 계속...")


def trap():
    global hp, locate

     
    show_status()

    tprint("함정에 걸렸습니다.\n")

    dmg = random.randint(5, 20)
    hp -= dmg

    tprint(f"{dmg}의 피해를 입었습니다. 현재 체력: {hp}")

    locate += 1
    input("\n엔터를 누르면 계속...")


 
tprint("던전 탐험을 시작합니다.\n")

while hp > 0:
     
    show_status()

    if locate == 31:
        tprint("\n던전 최심부에 도달했습니다. 클리어.\n")
        break

    cmd = input("앞으로 이동할까요? (y/n): ")

    if cmd == "n":
        tprint("\n탐험을 종료합니다.\n")
        break

    event()

    if hp <= 0:
        
        show_status()
        tprint("\n체력이 0이 되어 쓰러졌습니다. 게임 오버.\n")
        break

tprint("게임 종료")