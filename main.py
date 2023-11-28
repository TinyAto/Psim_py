# 파칭코 시뮬레이터
import random as rd


def firstatari(denominator):
    roll_count = 0  # 첫 당첨까지 회전 수 카운터
    tama_count = 0  # 첫 당첨까지 쏜 구슬 수 카운터
    while True:  # 첫 당첨까지 무한반복
        tama_count += 1  # 쏜 구슬 수 +1
        start = rd.randint(1, 16)  # 구슬이 헤소에 들어갔는지 추첨 (1/16)
        if start != 1:  # 안들어갔을때
            continue
        roll_count += 1  # 회전수 +1
        raffle = rd.randint(1, denominator)  # 첫 당첨 확률에 따른 추첨
        if raffle == 1:  # 당첨되었을 경우
            break
    return tama_count, roll_count


def afteratari_rezero_onigakari():
    dedama = 0  # 출옥수 카운터
    rush_atari = 0  # 러시 돌입 여부
    gotorush_raffle = rd.randint(1, 100)  # 첫 당첨 후 ST/확변 돌입 추첨
    if gotorush_raffle <= 45:  # rush 비돌입
        print("10R")
        dedama += 1500
    else:  # rush 돌입
        print("10R x 2 + ST 144")
        dedama += 3000  # 출옥 3000발
        rush_atari = rushraffle(144, 99)  # ST 144회전
    while rush_atari:  # ST중 당첨시
        rushatari = rd.randint(1, 100)
        if rushatari <= 25:
            print("10R x 2 + ST 144")
            dedama += 3000
            rush_atari = rushraffle(144, 99)
        elif rushatari <= 80:
            print("10R + ST 144")
            dedama += 1500
            rush_atari = rushraffle(144, 99)
        elif rushatari <= 86:
            print("2R + ST 144")
            dedama += 300
            rush_atari = rushraffle(144, 99)
        else:
            print("Re:Start")
            rush_atari = rushraffle(144, 99)
    return dedama


def afteratari_gundam_seed():
    dedama = 0  # 출옥수 카운터
    rush_atari = 0  # 러시 돌입 여부
    gotorush_raffle = rd.randint(1, 100)  # 첫 당첨 후 ST/확변 돌입 추첨
    if gotorush_raffle <= 20:
        print("10R x 2 + ST 120")
        dedama += 3000
        rush_atari = rushraffle(120, 84)
    elif gotorush_raffle <= 60:
        print("2R + ST 120")
        dedama += 300
        rush_atari = rushraffle(120, 84)
    else:
        print("2R + 시단 100")
        dedama += 300
        rush_atari = rushraffle(100, 601)
    while rush_atari:  # ST중 당첨시
        rushatari = rd.randint(1, 100)
        if rushatari <= 15:
            print("10R x 2 + ST 120")
            dedama += 3000
            rush_atari = rushraffle(120, 84)
        elif rushatari <= 20:
            print("10R + ST 10000")
            dedama += 1500
            rush_atari = rushraffle(10000, 84)
        else:
            print("2R + ST 120")
            dedama += 300
            rush_atari = rushraffle(120, 84)
    return dedama


def afteratari_eva():
    dedama = 0  # 출옥수 카운터
    rush_atari = 0  # 러시 돌입 여부
    gotorush_raffle = rd.randint(1, 100)  # 첫 당첨 후 ST/확변 돌입 추첨
    if gotorush_raffle <= 3:
        print("10R + ST 163")
        dedama += 1500
        rush_atari = rushraffle(163, 99)
    elif gotorush_raffle <= 59:
        print("3R + ST 163")
        dedama += 450
        rush_atari = rushraffle(163, 99)
    else:
        print("3R + 시단 100")
        dedama += 450
        rush_atari = rushraffle(100, 342)  # 정보가 없어서 시드건담 확률+연장률 가지고 역산
    while rush_atari:  # ST중 당첨시
        print("10R + ST 163")
        dedama += 1500
        rush_atari = rushraffle(163, 99)
    return dedama


def afteratari_hana():
    dedama = 0  # 출옥수 카운터
    rush_atari = 0  # 러시 돌입 여부
    gotorush_raffle = rd.randint(1, 100)  # 첫 당첨 후 ST/확변 돌입 추첨
    if gotorush_raffle <= 55:
        print("10R x 2 + ST 120")
        dedama += 3000
        rush_atari = rushraffle(120, 100)
    else:
        print("10R")
        dedama += 1500
    while rush_atari:  # ST중 당첨시
        rushatari = rd.randint(1, 100)
        if rushatari <= 32:
            print("10R x 2 + ST 120")
            dedama += 3000
            rush_atari = rushraffle(120, 100)
        else:
            print("10R + ST 120")
            dedama += 1500
            rush_atari = rushraffle(120, 100)
    return dedama


def afteratari_gifu():
    dedama = 0  # 출옥수 카운터
    rush_atari = 0  # 러시 돌입 여부
    gotorush_raffle = rd.randint(1, 100)  # 첫 당첨 후 ST/확변 돌입 추첨
    if gotorush_raffle <= 20:
        print("10R X 2 + RUSH")
        dedama += 3000
        rush_atari = 1
    elif gotorush_raffle <= 55:
        print("10R + RUSH")
        dedama += 1500
        rush_atari = 1
    else:
        print("10R")
        dedama += 1500
    while rush_atari:  # ST중 당첨시
        rushatari = rd.randint(1, 100)
        if rushatari <= 69:
            print("10R x 2 + RUSH")
            dedama += 3000
            rush_atari = rushraffle(100, 142)
        else:
            print("2R")
            dedama += 300
            rush_atari = 0
    return dedama


def afteratari_rezero_2ndseason():
    dedama = 0  # 출옥수 카운터
    rush_atari = 0  # 러시 돌입 여부
    gotorush_raffle = rd.randint(1, 100)  # 첫 당첨 후 ST/확변 돌입 추첨
    if gotorush_raffle <= 45:  # rush 비돌입
        print("10R")
        dedama += 1500
    else:  # rush 돌입
        print("10R x 2 + ST 144", end='')
        dedama += 3000  # 출옥 3000발
        uenose = rd.randint(0, 3)
        if uenose == 0:
            while uenose == 0:
                dedama += 1500 # 추가출옥 1500발
                print(" + 1500", end='')
                uenose = rd.randint(0, 3)
        rush_atari = rushraffle(145, 99)  # ST 144회전
        print()
    while rush_atari:  # ST중 당첨시
        rushatari = rd.randint(1, 100)
        if rushatari <= 25:
            print("10R x 2 + ST 144", end='')
            dedama += 3000
            uenose = rd.randint(0, 3)
            if uenose == 0:
                while uenose == 0:
                    dedama += 1500  # 추가출옥 1500발
                    print(" + 1500", end='')
                    uenose = rd.randint(0, 3)
            rush_atari = rushraffle(145, 99)
            print()
        elif rushatari <= 80:
            print("10R + ST 144")
            dedama += 1500
            rush_atari = rushraffle(145, 99)
        else:
            print("2R + ST 144")
            dedama += 300
            rush_atari = rushraffle(145, 99)
    return dedama


def rushraffle(count, denominator):
    atari = 0
    for i in range(count):
        raffle = rd.randint(1, denominator)
        if raffle == 1:
            atari = 1
            break
    return atari


def select_dai(simuldai, tama_count):
    if simuldai == 1:
        dedama = afteratari_rezero_onigakari()
        print(f"\n출옥수: {dedama}\n"
              # f"4엔 파칭코: {dedama * 4}엔\n"
              # f"1엔 파칭코: {dedama}엔\n"
              # f"0.25엔 파칭코: {dedama / 4}엔\n"
              f"수지: \n"
              f"4엔 파칭코: {(dedama - tama_count) * 4}엔\n"
              f"1엔 파칭코: {(dedama - tama_count)}엔\n"
              f"0.25엔 파칭코: {(dedama - tama_count) / 4}엔\n")
    elif simuldai == 2:
        dedama = afteratari_gundam_seed()
        print(f"\n출옥수: {dedama}\n"
              f"수지: \n"
              f"4엔 파칭코: {(dedama - tama_count) * 4}엔\n"
              f"1엔 파칭코: {(dedama - tama_count)}엔\n"
              f"0.25엔 파칭코: {(dedama - tama_count) / 4}엔\n")
    elif simuldai == 3:
        dedama = afteratari_eva()
        print(f"\n출옥수: {dedama}\n"
              f"수지: \n"
              f"4엔 파칭코: {(dedama - tama_count) * 4}엔\n"
              f"1엔 파칭코: {(dedama - tama_count)}엔\n"
              f"0.25엔 파칭코: {(dedama - tama_count) / 4}엔\n")
    elif simuldai == 4:
        dedama = afteratari_hana()
        print(f"\n출옥수: {dedama}\n"
              f"수지: \n"
              f"4엔 파칭코: {(dedama - tama_count) * 4}엔\n"
              f"1엔 파칭코: {(dedama - tama_count)}엔\n"
              f"0.25엔 파칭코: {(dedama - tama_count) / 4}엔\n")
    elif simuldai == 5:
        dedama = afteratari_gifu()
        print(f"\n출옥수: {dedama}\n"
              f"수지: \n"
              f"4엔 파칭코: {(dedama - tama_count) * 4}엔\n"
              f"1엔 파칭코: {(dedama - tama_count)}엔\n"
              f"0.25엔 파칭코: {(dedama - tama_count) / 4}엔\n")
    elif simuldai == 6:
        dedama = afteratari_rezero_2ndseason()
        print(f"\n출옥수: {dedama}\n"
              f"수지: \n"
              f"4엔 파칭코: {(dedama - tama_count) * 4}엔\n"
              f"1엔 파칭코: {(dedama - tama_count)}엔\n"
              f"0.25엔 파칭코: {(dedama - tama_count) / 4}엔\n")


def print_dedama(tama_count, roll_count):
    print(f'첫당첨까지 {tama_count}발 쏘았습니다\n'
          f'회전수: {roll_count}\n'
          f'사용금액\n'
          f'4엔 파칭코: {tama_count * 4}엔\n'
          f'0.25엔 파칭코: {tama_count / 4}엔\n'
          f'1엔 파칭코: {tama_count}엔\n')



print("★★★★★★★★★★★★★★★★★★★★★★★★★\n"
      "★★★★★★★PACHINKO SIMULATOR★★★★★★★\n"
      "★★★★★★★★★★★★★★★★★★★★★★★★★\n")
percent = int(input("확률을 입력해주세요(예: 1/319의 경우 319): "))
# numerator = 분자, denominator = 분모
# numerator, denominator = percent.split("/")
tama_count, roll_count = firstatari(percent)
print_dedama(tama_count, roll_count)
yesno = input("첫 당첨 이후 시뮬레이션을 하시겠습니까? (Y/N): ")
if yesno == 'n' or yesno == 'N':
    exit()

simuldai = int(input("어떤 기종을 시뮬레이션 하시겠습니까?\n"
                     "1. P Re:ゼロから始める異世界生活 鬼がかりver.\n"
                     "2. Pフィーバー機動戦士ガンダムSEED\n"
                     "3. 新世紀エヴァンゲリオン〜未来への咆哮〜\n"
                     "4. e花の慶次 裂 一刀両断\n"
                     "5. e義風堂々!!〜兼続と慶次〜3\n"
                     "6. e Re:ゼロから始める異世界生活 season2"
                     "입력: "))
select_dai(simuldai, tama_count)  # 첫 당첨 이후 시뮬레이션

repeat = input("위 조건으로 반복 추첨 하겠습니까? (Y/N): ")
if repeat == 'n' or repeat == 'N':
    exit()
times = int(input("반복 횟수를 입력해주세요: "))
for i in range(times):
    print("----------------------------------------------")
    tama_count, roll_count = firstatari(percent)
    print_dedama(tama_count, roll_count)
    select_dai(simuldai, tama_count)
    input("다음 결과를 보려면 엔터를 눌러주세요.\n")