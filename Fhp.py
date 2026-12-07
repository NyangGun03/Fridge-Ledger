from collections import deque

c = "===== 냉파가계부 =====\n1. 기존 식재료 등록\n2. 현재 냉장고 재료 조회\n3. 종류별 요리 탐색\n4. 요리 추천\n5. 식재료 구매\n6. 요리 시작\n7. 요리 취소\n8. 구매 내역, 잔액 조회\n9. 프로그램 종료\n"
q = deque()
mt = {
    "1. 밥류" : ["김치볶음밥", "계란볶음밥"],
    "2. 반찬류" : ["계란말이", "두부조림"],
    "3. 국/찌개류" : ["계란국", "감자국"]
}
rp = {
    "김치볶음밥": {"밥": 1, "김치": 1},
    "계란볶음밥": {"밥": 1, "계란": 2},
    "계란말이": {"계란": 3},
    "두부조림": {"두부": 1},
    "계란국": {"계란": 1},
    "감자국": {"감자": 1, "양파": 1}
}
mn = 200000
b = []
cs = []

while True:
    print(c)
    m = input("메뉴를 선택하세요 : ")

    if m == "1":
        print("===== 기존 식재료 등록 =====")
        inn = input("재료명 : ").strip()
        inam = int(input("수량 : "))

        if not inn or inam <= 0:
            print("잘못된 입력입니다. 재료명과 수량을 확인해주세요.")
        else:
            q.append((inn, inam))
            print(f"{inn} {inam}개가 등록되었습니다.")

    elif m == "2":
        print("===== 현재 냉장고 재료 조회 =====")
        stk = {}
        for inn, inam in q:
            stk[inn] = stk.get(inn, 0) + inam

        if not stk:
            print("냉장고에 재료가 없습니다.")
        for inn, inam in stk.items():
            print(f"{inn}: {inam}개")

    elif m == "3":
        print("===== 종류별 요리 탐색 =====")
        st = int(input("요리 종류를 선택하세요 (1. 밥류, 2. 반찬류, 3. 국/찌개류) : ").strip())

        if st == 1:
            print("[밥류]")
            for dish in mt["1. 밥류"]:
                ins = ", ".join([f"{a} {b}개" for a, b in rp[dish].items()])
                print(f"- {dish}({ins})")

        elif st == 2:
            print("[반찬류]")
            for dish in mt["2. 반찬류"]:
                ins = ", ".join([f"{a} {b}개" for a, b in rp[dish].items()])
                print(f"- {dish}({ins})")

        elif st == 3:
            print("[국/찌개류]")
            for dish in mt["3. 국/찌개류"]:
                ins = ", ".join([f"{a} {b}개" for a, b in rp[dish].items()])
                print(f"- {dish}({ins})")

        else:
            print("잘못된 입력입니다. 1, 2, 3 중에서 선택해주세요.")

    elif m == "4":
        print("===== 지금 만들 수 있는 요리 =====")
        avd = []
        stk = {}

        for inn, inam in q:
            stk[inn] = stk.get(inn, 0) + inam

        for dish, nin in rp.items():
            for inn, nam in nin.items():
                if stk.get(inn, 0) < nam:
                    break
            else:
                avd.append(dish)

        if avd:
            for dish in avd:
                print(f"- {dish}")
        else:
            print("지금 만들 수 있는 요리가 없습니다.")
        
    elif m == "5":
        print("===== 식재료 구매 =====")
        bign = input("구매 상품명 : ").strip()
        bigp = int(input("상품 1개 가격 : "))
        bigam = int(input("구매 상품 수량 : "))

        if not bign or bigp <= 0 or bigam <= 0:
            print("상품명, 가격, 수량을 확인해주세요.")
        else:
            t = bigp * bigam

            if t > mn:
                print(f"잔액이 {t - mn:,}원 부족합니다.")
            else:
                mn -= t
                q.append((bign, bigam))
                b.append((bign, bigam, t))

                print(f"{bign} {bigam}개를 {t:,}원에 구매했습니다.")

    elif m == "6":
        print("===== 요리 시작 =====")
        dish = input("요리 선택 : ").strip()

        if dish not in rp:
            print("등록되지 않은 요리입니다.")
            continue
        nd = rp[dish].copy()
        for inn, nam in nd.items():
            count = sum(amount for name, amount in q if name == inn)
            if count < nam:
                print(f"{inn} {nam - count}개 부족! 재료를 확인해주세요.")
                break
        else:
            before = q.copy()
            for _ in range(len(q)):
                name, amount = q.popleft()
                if name in nd:
                    used = min(amount, nd[name])
                    amount -= used
                    nd[name] -= used
                if amount > 0:
                    q.append((name, amount))

            cs.append((dish, before, len(q)))
            print(f"{dish} 요리 완료!")

    elif m == "7":
        print("===== 요리 취소 =====")
        if not cs:
            print("취소할 요리가 없습니다.")
        else:
            dish, bf, rm = cs.pop()

            for _ in range(rm):
                q.popleft()

            bf.extend(q)
            q = bf
            print(f"{dish} 요리를 취소하고 사용한 재료를 복구했습니다.")

    elif m == "8":
        print("===== 구매 내역, 잔액 조회 =====")
        if not b:
            print("구매 내역이 없습니다.")
        else:
            for bign, bigam, t in b:
                print(f"- {bign} {bigam}개: {t:,}원")

        print(f"총구매액: {200000 - mn:,}원")
        print(f"남은 잔액: {mn:,}원")

    elif m == "9":
        print("프로그램을 종료합니다.")
        break

    else:
        print("잘못된 입력입니다. 다시 선택해주세요.")

    print()