# 파칭코 시뮬레이터
import random as rd

tama_stack = 0
atari_prob = 0
gotorush_stack = 0


def firstatari(denominator):
    global gotorush_stack, atari_prob
    roll_count = 0  # 첫 당첨까지 회전 수 카운터
    tama_count = 0  # 첫 당첨까지 쏜 구슬 수 카운터
    while True:  # 첫 당첨까지 무한반복
        tama_count += 1  # 쏜 구슬 수 +1
        start = rd.random()  # 구슬이 헤소에 들어갔는지 추첨 (1/16)
        if start >= 0.0625:  # 안들어갔을때
            continue
        roll_count += 1  # 회전수 +1
        raffle = rd.random()  # 첫 당첨 확률에 따른 추첨
        if raffle < (1 / denominator):  # 당첨되었을 경우
            if atari_prob == 0:
                atari_prob = 1 / roll_count
            else:
                atari_prob = (atari_prob + (1 / roll_count)) / 2
            break
    return tama_count, roll_count


def afteratari_rezero_onigakari():
    global gotorush_stack
    st_roll = 144
    st_denominator = 99.6
    dedama = 0  # 출옥수 카운터
    rush_atari = 0  # 러시 돌입 여부
    gotorush_raffle = rd.random()  # 첫 당첨 후 ST/확변 돌입 추첨
    if gotorush_raffle > (45 / 100):  # rush 비돌입
        print("10R")
        dedama += 1500
    else:  # rush 돌입
        gotorush_stack += 1
        print("10R x 2 + ST 144")
        dedama += 3000  # 출옥 3000발
        rush_atari = rushraffle(st_roll, st_denominator)  # ST 144회전
    while rush_atari:  # ST중 당첨시
        rushatari = rd.random()
        if rushatari < 0.25:
            print("10R x 2 + ST 144")
            dedama += 3000
            rush_atari = rushraffle(st_roll, st_denominator)
        elif rushatari < 0.8:
            print("10R + ST 144")
            dedama += 1500
            rush_atari = rushraffle(st_roll, st_denominator)
        elif rushatari < 0.86:
            print("3R + ST 144")
            dedama += 300
            rush_atari = rushraffle(st_roll, st_denominator)
        else:
            print("Re:Start")
            rush_atari = rushraffle(st_roll, st_denominator)
    if dedama > 95000:  # 컴플리트
        print("###########################################\n"
              "#################컴플리트###################\n"
              "##########################################")
        dedama = 95000
        return dedama
    return dedama


def afteratari_gundam_seed():
    dedama = 0  # 출옥수 카운터
    st_roll = 120
    st_denominator = 84
    jidan_roll = 100
    jidan_denominator = 601.3
    gotorush_raffle = rd.random()  # 첫 당첨 후 ST/확변 돌입 추첨
    if gotorush_raffle < 0.2:
        print("10R x 2 + ST 120")
        dedama += 3000
        rush_atari = rushraffle(st_roll, st_denominator)
    elif gotorush_raffle < 0.6:
        print("2R + ST 120")
        dedama += 300
        rush_atari = rushraffle(st_roll, st_denominator)
    else:
        print("2R + 시단 100")
        dedama += 300
        rush_atari = rushraffle(jidan_roll, jidan_denominator)
    while rush_atari:  # ST중 당첨시
        rushatari = rd.random()
        if rushatari < 0.15:
            print("10R x 2 + ST 120")
            dedama += 3000
            rush_atari = rushraffle(st_roll, st_denominator)
        elif rushatari < 0.2:
            print("10R + ST 10000")
            dedama += 1500
            rush_atari = rushraffle(10000, st_denominator)
        else:
            print("10R + ST 120")
            dedama += 1500
            rush_atari = rushraffle(st_roll, st_denominator)
    return dedama


def afteratari_eva_mirai():
    dedama = 0  # 출옥수 카운터
    st_roll = 163
    st_denominator = 99.4
    jidan_roll = 100
    jidan_denominator = 342  # 정보가 없어서 시드건담 연장률 가지고 역산
    gotorush_raffle = rd.random()  # 첫 당첨 후 ST/확변 돌입 추첨
    if gotorush_raffle <= 0.03:
        print("10R + ST 163")
        dedama += 1500
        rush_atari = rushraffle(st_roll, st_denominator)
    elif gotorush_raffle <= 0.59:
        print("3R + ST 163")
        dedama += 450
        rush_atari = rushraffle(st_roll, st_denominator)
    else:
        print("3R + 시단 100")
        dedama += 450
        rush_atari = rushraffle(jidan_roll, jidan_denominator)
    while rush_atari:  # ST중 당첨시
        print("10R + ST 163")
        dedama += 1500
        rush_atari = rushraffle(st_roll, st_denominator)
    return dedama


def afteratari_hana():
    dedama = 0  # 출옥수 카운터
    rush_atari = 0  # 러시 돌입 여부
    st_roll = 120
    st_denominator = 99.9
    gotorush_raffle = rd.random()  # 첫 당첨 후 ST/확변 돌입 추첨
    if gotorush_raffle < 0.55:
        print("10R x 2 + ST 120")
        dedama += 3000
        rush_atari = rushraffle(st_roll, st_denominator)
    else:
        print("10R")
        dedama += 1500
    while rush_atari:  # ST중 당첨시
        rushatari = rd.random()
        if rushatari < 0.325:
            print("10R x 2 + ST 120")
            dedama += 3000
            rush_atari = rushraffle(st_roll, st_denominator)
        else:
            print("10R + ST 120")
            dedama += 1500
            rush_atari = rushraffle(st_roll, st_denominator)
    return dedama


def afteratari_gifu():
    dedama = 0  # 출옥수 카운터
    rush_atari = 0  # 러시 돌입 여부
    gotorush_raffle = rd.random()  # 첫 당첨 후 ST/확변 돌입 추첨
    if gotorush_raffle < 0.2:
        print("10R X 2 + RUSH")
        dedama += 3000
        rush_atari = 1
    elif gotorush_raffle < 0.55:
        print("10R + RUSH")
        dedama += 1500
        rush_atari = 1
    else:
        print("10R")
        dedama += 1500
    while rush_atari:  # ST중 당첨시
        rushatari = rd.random()
        if rushatari < 0.695:
            print("10R x 2 + RUSH")
            dedama += 3000
        else:
            print("2R")
            dedama += 300
            rush_atari = 0
    return dedama

#TODO : 뭔가 이상함 버그 있음 수지가 +로 늘어남
def afteratari_rezero_2ndseason():
    dedama = 0  # 출옥수 카운터
    rush_atari = 0  # 러시 돌입 여부
    st_roll = 145
    st_denominator = 99.9
    gotorush_raffle = rd.random() # 첫 당첨 후 ST/확변 돌입 추첨
    if gotorush_raffle < 0.45:  # rush 비돌입
        print("10R")
        dedama += 1500
    else:  # rush 돌입
        print("10R x 2 + ST 144", end='')
        dedama += 3000  # 출옥 3000발
        uenose = rd.randint(0, 3)
        if uenose == 0:
            while uenose == 0:
                dedama += 1500  # 추가출옥 1500발
                print(" + 1500", end='')
                uenose = rd.randint(0, 3)
        rush_atari = rushraffle(st_roll, st_denominator)  # ST 144회전
        print()
    while rush_atari:  # ST중 당첨시
        rushatari = rd.random()
        if rushatari < 0.25:
            print("10R x 2 + ST 144", end='')
            dedama += 3000
            uenose = rd.randint(0, 3)
            if uenose == 0:
                while uenose == 0:
                    dedama += 1500  # 추가출옥 1500발
                    print(" + 1500", end='')
                    uenose = rd.randint(0, 3)
            rush_atari = rushraffle(st_roll, st_denominator)
            print()
        elif rushatari <= 0.8:
            print("10R + ST 144")
            dedama += 1500
            rush_atari = rushraffle(st_roll, st_denominator)
        else:
            print("2R + ST 144")
            dedama += 300
            rush_atari = rushraffle(st_roll, st_denominator)
    if dedama > 95000:  # 컴플리트
        print("###########################################\n"
              "#################컴플리트###################\n"
              "##########################################")
        dedama = 95000
        return dedama
    return dedama

def afteratari_konosuba():
    dedama = 0  # 출옥수 카운터
    rush_atari = 0  # 러시 돌입 여부
    st_roll = 77
    st_denominator = 67.3
    # gotorush_raffle = 1  # 첫 당첨 후 ST/확변 돌입 추첨
    joui_rush = False
    print("7R + ST 77", end='')
    dedama += 420  # 초당 출옥
    rush_atari = rushraffle(st_roll, st_denominator)  # ST
    print()
    while rush_atari: # ST중 당첨시
        if joui_rush:
            rushatari = rd.random()
            if rushatari < 0.5:
                print("10R + 상위러시 계속")
                dedama += 1500
            elif rushatari < 0.886:
                print("4R + 상위러시 계속")
                dedama += 330
            else:
                print("4R + 전락")
                dedama += 330
                joui_rush = False
        else:
            rushatari = rd.random()
            if rushatari < 0.005:
                print("\n             10R\n"
                      "################################\n"
                      "###########상위러시 진입##########\n"
                      "################################")
                dedama += 1500
                joui_rush = True
                print()
            elif rushatari <= 0.5:
                print("10R + ST 77")
                dedama += 1500
                rush_atari = rushraffle(st_roll, st_denominator)
            else:
                print("4R + ST 77")
                dedama += 330
                rush_atari = rushraffle(st_roll, st_denominator)
            # 잔보류 소화
            if rush_atari == 0:
                joui_rush = rushraffle(4, st_denominator)
            if joui_rush:
                if rush_atari == 0:
                    rush_atari = 1
                    print("######잔보류 부활######")
    if dedama > 95000:  # 컴플리트
        print("###########################################\n"
              "#################컴플리트###################\n"
              "##########################################")
        dedama = 95000
        return dedama
    return dedama

def afteratari_sympho199():
    dedama = 0  # 출옥수 카운터
    rush_atari = 0  # 러시 돌입 여부
    st_roll = 1
    lt_roll = 1
    st_denominator = 1.8
    lt_denominator = 1.2
    st_ataricount = 0
    joui_rush = False
    gotorush_raffle = rd.random() # 첫 당첨 후 ST/확변 돌입 추첨
    if gotorush_raffle < 0.005:
        print("10R + LT + V STOCK")
        dedama += 1500
        joui_rush = True
        rush_atari = True  # ST 추첨
        print()
    elif gotorush_raffle < 0.512:
        print("3R + ST")
        dedama += 900
        rush_atari = rushraffle(st_roll, st_denominator)  # ST 추첨
        print()
    else:
        print("3R")
        dedama += 900
        print()
    while rush_atari:  # ST중 당첨시
        if joui_rush == False and st_ataricount > 2:
            joui_rush = True
        if joui_rush:
            rushatari = rd.random()
            if rushatari < 0.15:
                print("10R + V STOCK")
                dedama += 1500
                rush_atari = True  # LT 추첨
            else:
                print("10R + LT 1")
                dedama += 1500
                rush_atari = rushraffle(lt_roll, lt_denominator)  # LT 추첨
        else:
            rushatari = rd.random()  # ST 내부 추첨
            if rushatari < 0.03:
                print("10R + LT + V 스톡")
                dedama += 1500
                rush_atari = True
                joui_rush = True
                print()
            elif rushatari <= 0.2:
                print("10R + LT")
                dedama += 1500
                joui_rush = True
                rush_atari = rushraffle(lt_roll, lt_denominator)
            else:
                print("10R + ST")
                dedama += 1500
                st_ataricount += 1
                rush_atari = rushraffle(st_roll, st_denominator) if st_ataricount != 2 else rushraffle(lt_roll, lt_denominator)
                print("LT 진입") if st_ataricount == 2 else 0
    if dedama > 95000:  # 컴플리트
        print("###########################################\n"
              "#################컴플리트###################\n"
              "##########################################")
        dedama = 95000
        return dedama
    return dedama

def afteratari_baki():
    dedama = 0  # 출옥수 카운터
    rush_atari = 0  # 러시 돌입 여부
    st_roll = 1
    lt_roll = 1
    st_denominator = 1.8
    lt_denominator = 1.25
    st_ataricount = 0
    joui_rush = False
    gotorush_raffle = rd.random()  # 첫 당첨 후 ST/확변 돌입 추첨
    if gotorush_raffle < 0.5:
        print("10R X 2 + LT")
        dedama += 3000
        joui_rush = True
        rush_atari = rushraffle(lt_roll, lt_denominator)
        print()
    else:
        print("10R")
        dedama += 1500
        print()
    while rush_atari:  # ST중 당첨시, 여기서는 LT
        rushatari = rd.random()  # ST 내부 추첨
        if rushatari < 0.8:
            print("10R X 2 + LT")
            dedama += 3000
            rush_atari = rushraffle(lt_roll, lt_denominator)
        else:
            print("10R + LT")
            dedama += 1500
            rush_atari = rushraffle(lt_roll, lt_denominator)
    if dedama > 95000:  # 컴플리트
        print("###########################################\n"
              "#################컴플리트###################\n"
              "##########################################")
        dedama = 95000
        return dedama
    return dedama

def rushraffle(count, denominator):
    atari = 0
    for i in range(count):
        # raffle = rd.randint(1, denominator)
        raffle = rd.random()
        if raffle < 1 / denominator:
            atari = 1
            break
    return atari


def select_dai(simuldai, tama_count):
    if simuldai == 1:
        dedama = afteratari_rezero_onigakari()
        print_dedama(dedama, tama_count)
        return dedama
    elif simuldai == 2:
        dedama = afteratari_gundam_seed()
        print_dedama(dedama, tama_count)
        return dedama
    elif simuldai == 3:
        dedama = afteratari_eva_mirai()
        print_dedama(dedama, tama_count)
        return dedama
    elif simuldai == 4:
        dedama = afteratari_hana()
        print_dedama(dedama, tama_count)
        return dedama
    elif simuldai == 5:
        dedama = afteratari_gifu()
        print_dedama(dedama, tama_count)
        return dedama
    elif simuldai == 6:
        dedama = afteratari_rezero_2ndseason()
        print_dedama(dedama, tama_count)
        return dedama
    elif simuldai == 7:
        dedama = afteratari_konosuba()
        print_dedama(dedama, tama_count)
        return dedama
    elif simuldai == 8:
        dedama = afteratari_sympho199()
        print_dedama(dedama, tama_count)
        return dedama
    elif simuldai == 9:
        dedama = afteratari_baki()
        print_dedama(dedama, tama_count)
        return dedama


def print_first_dedama(tama_count, roll_count):
    print(f'첫당첨까지 {tama_count}발 쏘았습니다\n'
          f'회전수: {roll_count}\n'
          f'사용금액\n'
          f'4엔 파칭코: {-tama_count * 4}엔\n'
          f'0.25엔 파칭코: {-tama_count / 4}엔\n'
          f'1엔 파칭코: {-tama_count}엔\n')


def print_dedama(dedama, tama_count):
    print(f"\n출옥수: {dedama}\n\n"
          f"수지: \n"
          f"4엔 파칭코: {(dedama - tama_count) * 4}엔\n"
          f"1엔 파칭코: {(dedama - tama_count)}엔\n"
          f"0.25엔 파칭코: {(dedama - tama_count) / 4}엔\n")


print("★★★★★★★★★★★★★★★★★★★★★★★★★\n"
      "★★★★★★★PACHINKO SIMULATOR★★★★★★★\n"
      "★★★★★★★★★★★★★★★★★★★★★★★★★\n")
denominator = float(input("확률을 입력해주세요(예: 1/319의 경우 319)\n"
                          "0을 입력할 경우 시뮬레이션 할 기종의 원래 확률을 가져옵니다: "))
denominator_default = {1: 319.6, 2: 319.7, 3: 319.7, 4: 348.59, 5: 348.59, 6: 349.9, 7: 199.8, 8: 199.9, 9: 499.9}
# numerator = 분자, denominator = 분모
# numerator, denominator = percent.split("/")
##############첫당첨 시뮬레이션만 돌릴때#################
# tama_count, roll_count = firstatari(percent)
# print_first_dedama(tama_count, roll_count)
# yesno = input("첫 당첨 이후 시뮬레이션을 하시겠습니까? (Y/N): ")
# if yesno == 'n' or yesno == 'N':
#     exit()
#############################################

simuldai = int(input("어떤 기종을 시뮬레이션 하시겠습니까?\n"
                     "1. P Re:ゼロから始める異世界生活 鬼がかりver.\n"
                     "2. Pフィーバー機動戦士ガンダムSEED\n"
                     "3. 新世紀エヴァンゲリオン〜未来への咆哮〜\n"
                     "4. e花の慶次 裂 一刀両断\n"
                     "5. e義風堂々!!〜兼続と慶次〜3\n"
                     "6. e Re:ゼロから始める異世界生活 season2\n"
                     "7. Pこの素晴らしい世界に祝福を！199LT「このラッキートリガーに祝福を！」\n"
                     "8. Pフィーバー戦姫絶唱シンフォギア4 199ver.\n"
                     "9. e範馬刃牙\n"
                     "입력: "))

# _ = select_dai(simuldai, tama_count)  # 첫 당첨 이후 시뮬레이션
# repeat = input("위 조건으로 반복 추첨 하겠습니까? (Y/N): ")
# if repeat == 'n' or repeat == 'N':
#     exit()
times = int(input("반복 횟수를 입력해주세요: "))
times_left = 0
for i in range(times - 1 if times != 1 else times):
    print("----------------------------------------------")
    tama_count, roll_count = firstatari(denominator if denominator != 0 else denominator_default[simuldai])
    print_first_dedama(tama_count, roll_count)
    dedama = select_dai(simuldai, tama_count)
    tama_stack = tama_stack - tama_count + dedama
    print(f"누적 수지: {tama_stack}발")
    skip_indicator = input("다음 결과를 보려면 엔터를 눌러주세요.\n"
                           "스킵하려면 's' 혹은 'S'를 입력해주세요.\n")
    if skip_indicator == "s" or skip_indicator == 'S':
        times_left = times - i
        break
if times_left != 0:
    for i in range(times_left):
        print("----------------------------------------------")
        tama_count, roll_count = firstatari(denominator if denominator != 0 else denominator_default[simuldai])
        print_first_dedama(tama_count, roll_count)
        dedama = select_dai(simuldai, tama_count)
        tama_stack = tama_stack - tama_count + dedama
        print(f"누적 수지: {tama_stack}발")

if simuldai == 1:
    print(f"반복 횟수: {times}")
    print(f"러시 횟수: {gotorush_stack}")
    print(f"당첨 확률 {atari_prob}")
    print(f"러시 돌입 확률: {gotorush_stack / times}")

input("엔터 눌러 프로그램 종료")
