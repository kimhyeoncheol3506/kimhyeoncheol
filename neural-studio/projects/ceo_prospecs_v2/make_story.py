#!/usr/bin/env python3
"""프로스펙스 v2 스토리보드 (CEO 시리즈 33편 · 패턴4 '몰락의 전말' 20~25분형).
구조: 전성기 → 결정적 사건(그룹 해체) → 숫자 붕괴(부도·법정관리·적자) → 지금(증권사를 품은 LS네트웍스).
앞 1/3 흑백 → 뒤로 갈수록 컬러는 vpattern.py skin 이 입힌다.
실존 인물(양정모·도석구 등)은 닮게 그리지 않는 일반 퍼펫 + 이름표만. 로고·제품 사진 없음. 정권 인물은 퍼펫으로 그리지 않는다."""
import json, os
P = os.path.dirname(os.path.abspath(__file__)); X = []
def sh(kind, s, **k):
    d = {"kind": kind}
    if s is not None: d["s"] = s if isinstance(s, list) else [s]
    d.update(k); X.append(d)
def lab(text, at, color="lime", **k): return dict(text=text, at=at, color=color, **k)
def ch(id, x, emotion="neutral", pose="idle", **k): return dict(id=id, x=x, emotion=emotion, pose=pose, **k)
def chap(t, n): sh("title", None, text=t, sub=n, hold=1.6)

# ── 인트로 · 질문 (첫 장면은 세트·인물·글자가 0프레임부터 보이는 world 샷)
sh("wide", [0, 1], set="office", era="modern", wall="cream", time="night", tag="2026년 · 서울",
   chars=[ch("m1", 760, "thinking", "think", beats=[{"at": "주식시장", "pose": "point", "emotion": "shocked"}])],
   props=[{"icon": "phone", "x": 1450, "y": 760, "s": 0.8, "at": "+0"}],
   labels=[lab("국민 운동화는 어디로?", "+0", "red", x=1350, y=260, size=95)])
sh("crowd", 2, count=24, emotion="happy", set="street", tag="1980년대 운동회",
   labels=[lab("운동장의 그 운동화", "+0.3", "gold", size=100)])
sh("icon", [3, 4], icons=[{"name": "trophy", "label": "프로스펙스", "at": "+0.2"}, {"name": "heart", "label": "아시안게임·올림픽 후원 (보도)", "at": "아시안게임과"}])
sh("skyline", 5, time="day", tag="1980년대", labels=[lab("재계 6~7위 대그룹 (보도)", "재계", size=110)])
sh("closeup", 6, who="m1", side="left", set="home", time="night", emotion="shocked", pose="facepalm",
   labels=[lab("그룹이 통째로 사라진다", "통째로", "red", x=1350, y=860, size=95)])
sh("icon", 7, icons=[{"name": "handshake", "text": "3번", "label": "주인이 세 번 바뀐다", "at": "+0.2"}])
sh("skyline", 8, time="dusk", labels=[lab("LS네트웍스", "LS네트웍스", size=140), lab("코스피 상장사", "코스피", "cream", y=420)])
sh("versus", 9, colors=["#E6E6E6", "#D8E8F6"], left={"who": "stu", "title": "운동화", "emotion": "sad", "pose": "shrug", "at": "+0.3"},
   right={"who": "sec", "title": "증권사", "emotion": "confident", "pose": "present", "at": "증권사에서"})
sh("closeup", 10, who="m1", side="right", set="home", time="night", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "어쩌다?", "at": "어쩌다", "thought": True})
sh("list", 11, number=4, text="전성기 → 사건 → 붕괴 → 지금", who="m1", emotion="confident", badge="red")
sh("icon", 12, icons=[{"name": "chart_up", "label": "지금 주가에 걸린 변수", "at": "+0.2"}, {"name": "target", "label": "숫자로 정리", "at": "숫자로"}])

# ── 1장 · 고무신 공장의 꿈
chap("고무신 공장의 꿈", "1장")
sh("walk", [13, 14], set="street", time="day", tag="광복 직후 · 부산", chars=[ch("yjm", 0, "confident", "idle")],
   labels=[lab("작은 고무 공장", "고무", "gold", x=1350, y=260)],
   lower_third={"name": "양정모", "sub": "창업자", "at": "양정모입니다"})
sh("icon", [15, 16], icons=[{"name": "gift", "label": "고무신", "at": "+0.2"}, {"name": "trophy", "label": "왕자표 고무신 (보도)", "at": "왕자표"}])
sh("wide", [17, 18], set="office", era="old", wall="brick", time="night", tag="1960년 3월",
   chars=[ch("yjm", 960, "sad", "stressed")],
   props=[{"icon": "warning", "x": 1450, "y": 760, "s": 0.8, "at": "+0.3"}],
   labels=[lab("공장 화재 · 62명 사망 (보도)", "62명이", "red", x=960, y=230, size=85)])
sh("wide", [19, 20], set="office", era="old", wall="sand", time="day",
   chars=[ch("yjm", 760, "calm", "present", beats=[{"at": "다시", "pose": "hold", "emotion": "confident"}])],
   props=[{"icon": "factory", "x": 1400, "y": 760, "s": 0.8, "at": "+0.3"}],
   labels=[lab("국제화학 · 운동화로", "국제화학으로", "gold", x=1300, y=250, size=90)])
sh("map", [21, 22], places=[{"name": "부산", "x": 1400, "y": 520}, {"name": "미국", "x": 480, "y": 520}], vehicle="ship", at="+0.3",
   labels=[lab("국내 최초 미국 수출 (보도)", "최초로", "gold")])
sh("closeup", 23, who="m1", side="left", set="home", time="day", emotion="excited", pose="point",
   labels=[lab("고무신 → 운동화 수출", "+0.3", "green", x=1350, y=860, size=95)])
sh("skyline", 24, time="day", tag="1973년", labels=[lab("국제상사 상장", "국제상사로", size=130)])
sh("table", [25, 26], items=[{"type": "letter", "title": "1975년 11월 (보도)", "text": "네 번째 종합무역상사", "at": "+0.2", "ring_at": "네"}])
sh("table", [27, 28], items=[{"type": "receipt", "title": "대출 이자 (보도)", "rows": [["종합상사", "7%"], ["일반 기업", "15%"]], "text": "특급", "at": "+0.2", "ring_at": "7%였고"}])
sh("wide", [29, 30], set="board", time="day", tag="1980년",
   chars=[ch("yjm", 760, "smug", "hips")],
   labels=[lab("국제그룹 탄생", "국제그룹이라는", "gold", x=1300, y=250, size=110)])
sh("closeup", [31, 32], who="yjm", side="left", set="office", time="day", emotion="thinking", pose="think",
   bubble={"who": "yjm", "text": "우리 이름으로!", "icon": "bulb", "at": "이름을"})
sh("icon", 33, icons=[{"name": "bulb", "label": "직접 브랜드를 만든다", "at": "+0.2"}])

# ── 2장 · 롯데쇼핑센터 1호 매장
chap("롯데쇼핑센터 1호 매장", "2장")
sh("wide", [34, 35], set="board", time="day", tag="1981년",
   chars=[ch("yjm", 760, "confident", "present", beats=[{"at": "프로를", "pose": "celebrate", "emotion": "excited"}])],
   props=[{"icon": "gift", "x": 1400, "y": 760, "s": 0.7, "at": "+0.3"}],
   labels=[lab("스펙스 + 프로 (보도)", "프로를", "gold", x=1300, y=250, size=95)])
sh("wide", 36, set="street", shop="1호 매장", time="day", tag="1981년 11월",
   chars=[ch("stu", 760, "excited", "point"), ch("m1", 1250, "happy", "wave")],
   labels=[lab("롯데쇼핑센터 첫 매장 (보도)", "롯데쇼핑센터에", "gold", x=960, y=230, size=85)])
sh("icon", [37, 38], icons=[{"name": "trophy", "text": "★5", "label": "러너스월드 별 다섯 개 (보도)", "at": "+0.2"}, {"name": "lock", "text": "Q", "label": "1983년 업계 최초 큐마크 (보도)", "at": "1983년에는"}])
sh("versus", 39, colors=["#D8E8F6", "#E6E6E6"], left={"who": "yjm", "title": "국산 운동화", "emotion": "confident", "pose": "point", "at": "+0.3"},
   right={"who": "m1", "title": "외국 브랜드", "emotion": "smug", "pose": "arms_crossed", "at": "외국"})
sh("skyline", [40, 41], time="dusk", tag="1986 · 1988", labels=[lab("서울 아시안게임 · 올림픽", "아시안게임", size=110)])
sh("crowd", [42, 43], count=30, emotion="excited", set="street", labels=[lab("두 대회 공식 후원 (보도)", "공식", "gold", size=100)])
sh("closeup", 44, who="stu", side="right", set="home", time="day", emotion="happy", pose="celebrate",
   bubble={"who": "stu", "text": "올림픽이다!", "icon": "heart", "at": "올림픽을"})
sh("crowd", [45, 46], count=22, emotion="happy", set="street", tag="운동회 날", labels=[lab("갖고 싶은 운동화", "갖고", "gold", size=110)])
sh("closeup", 47, who="m1", side="left", set="home", time="day", emotion="happy", pose="hold",
   labels=[lab("명절 선물의 기억", "명절에", "cream", x=1350, y=860, size=100)])
sh("skyline", [48, 49], time="day", tag="1984년 · 용산", labels=[lab("28층 국제센터빌딩", "28층짜리", size=120)])
sh("icon", 50, icons=[{"name": "building", "label": "별명 '천의 얼굴' (보도)", "at": "+0.2"}])
sh("table", 51, items=[{"type": "receipt", "title": "1984년 (보도)", "rows": [["그룹 매출", "2조 원"], ["수출액", "9억 달러"]], "text": "정점", "at": "+0.2"}])
sh("versus", 52, colors=["#E6E6E6", "#FFF3D6"], left={"who": "yjm", "title": "부산 고무 공장", "emotion": "calm", "pose": "idle", "at": "+0.3"},
   right={"who": "yjm", "title": "용산 28층 빌딩", "emotion": "excited", "pose": "celebrate", "at": "28층"})
sh("closeup", [53, 54], who="m1", side="right", set="home", time="night", emotion="worried", pose="think",
   labels=[lab("이 빌딩을 기억하세요", "열쇠가", "red", x=600, y=860, size=95)])
sh("closeup", [55, 56], who="m1", side="left", set="home", time="night", emotion="thinking", pose="point",
   bubble={"who": "m1", "text": "며칠 만에?", "at": "며칠", "thought": True})

# ── 3장 · 제삿날 떠난 유세장
chap("제삿날 떠난 유세장", "3장")
sh("table", [57, 58], items=[{"type": "newspaper", "title": "1983년 12월", "text": "일해재단 설립 · 600억 원 모금 (보도)", "at": "+0.2", "ring_at": "600억"}])
sh("chart", [59, 60], board="chalk", chart={"type": "bar", "values": [51, 45, 5], "labels": ["현대", "삼성", "국제"], "suffix": "억", "title": "일해재단 출연금 (보도)", "show_values": True, "highlight": 2, "trend": "down", "at": "+0.3"})
sh("closeup", [61, 62], who="m1", side="right", set="home", time="day", emotion="thinking", pose="explain",
   labels=[lab("눈에 띄게 적은 금액", "적은", "red", x=600, y=860, size=95)])
sh("skyline", 63, time="day", tag="1985년 2월", labels=[lab("국회의원 총선거", "총선거가", size=130)])
sh("wide", [64, 65], set="street", time="day", tag="부산",
   chars=[ch("yjm", 960, "sad", "idle")],
   labels=[lab("유세 지원 요청 (보도)", "유세", "cream", x=960, y=230, size=90)],
   stamp={"text": "49재", "at": "49재와", "color": "red"})
sh("walk", 66, set="street", time="dusk", chars=[ch("yjm", 0, "sad", "idle")],
   labels=[lab("유세장을 떠나다 (보도)", "떠났다고", "red", x=1350, y=260, size=95)])
sh("icon", 67, icons=[{"name": "target", "label": "부산 의석 모두 신민당 (보도)", "at": "+0.2"}])
sh("table", 68, items=[{"type": "phone", "messages": ["총선 9일 뒤", "어음 부도 (보도)"], "at": "+0.2"}])
sh("wide", [69, 70], set="office", era="old", wall="grey", time="day", tag="1985년 2월",
   chars=[ch("bank", 960, "calm", "explain", enter="right")],
   lower_third={"name": "주거래은행", "sub": "제일은행", "at": "제일은행이"},
   labels=[lab("그룹 전체 정리 발표", "정리한다고", "red", x=960, y=230, size=95)])
sh("counter", 71, value={"from": 0, "to": 9, "suffix": "배+", "at": "+0.3", "color": "red"}, caption="부채 / 자본금 (보도)", icon="chart_down")
sh("icon", 72, icons=[{"name": "building", "label": "용산 빌딩 자금난 (보도)", "at": "+0.2"}, {"name": "warning", "label": "건설 적자", "at": "건설"}])
sh("closeup", 73, who="m1", side="left", set="home", time="night", emotion="worried", pose="think",
   labels=[lab("정권에 밉보였다는 해석 (보도)", "밉보인", "red", x=1350, y=860, size=80)])
sh("title", 74, text="첫 번째 '혹'")
sh("counter", 75, value={"from": 0, "to": 30, "suffix": "분 전", "at": "+0.3", "color": "red"}, caption="해체 발표를 안 시점 (보도)", icon="clock")
sh("closeup", [76, 77], who="yjm", side="right", set="office", time="night", emotion="shocked", pose="facepalm",
   stamp={"text": "30분", "at": "30분", "color": "red"})
sh("map", [78, 79], places=[{"name": "국제상사·프로스펙스", "x": 560, "y": 600}, {"name": "한일합섬", "x": 1350, "y": 520}], vehicle="car", at="+0.3",
   labels=[lab("조각조각 흩어지다", "조각조각", "red")])
sh("table", [80, 81], items=[{"type": "receipt", "title": "계열사 (보도)", "rows": [["연합철강", "동국제강"], ["건설·증권", "극동건설"]], "text": "해체", "at": "+0.2"}])
sh("closeup", 82, who="m1", side="left", set="home", time="dusk", emotion="sad", pose="shrug",
   labels=[lab("하루아침에 바뀐 주인", "하루아침에", "red", x=1350, y=860, size=95)])

# ── 4장 · 8년 뒤의 위헌 결정
chap("8년 뒤의 위헌 결정", "4장")
sh("walk", [83, 84], set="street", time="day", tag="1987년", chars=[ch("yjm", 0, "confident", "idle")],
   labels=[lab("복권추진위원회 · 소송 (보도)", "복권추진위원회를", "gold", x=1350, y=260, size=85)])
sh("wide", [85, 86], set="office", era="modern", wall="blue", time="day", tag="1993년 7월 29일",
   chars=[ch("jdg", 960, "calm", "present")],
   labels=[lab("헌법재판소: 위헌", "위헌이라고", "gold", x=960, y=230, size=110)],
   stamp={"text": "위헌", "at": "위헌이라고", "color": "red"})
sh("closeup", [87, 88], who="m1", side="right", set="home", time="day", emotion="calm", pose="explain",
   labels=[lab("8년 만의 판단", "8년", "cream", x=600, y=860, size=110)])
sh("title", 89, text="두 번째 '혹'")
sh("counter", [90, 91], value={"from": 0, "to": 568.7, "suffix": "%", "at": "+0.3", "color": "green"}, caption="해체 뒤 국제상사 주가 상승률 (보도)", icon="chart_up",
   compare={"text": "환산 1,600원 → 1만 700원 (보도)", "icon": "coins", "at": "1,600원이"})
sh("versus", [92, 93], colors=["#D8F0D8", "#F6C7B6"], left={"who": "yjm", "title": "돌려 달라", "emotion": "confident", "pose": "point", "at": "+0.3"},
   right={"who": "hanil", "title": "늘어난 지분은 못 준다", "emotion": "angry", "pose": "arms_crossed", "at": "인정할"})
sh("table", [94, 95], hand="yjm", items=[{"type": "contract", "title": "1994년 소송 (보도)", "text": "국제상사 반환 청구 → 1996년 대법원 패소", "at": "+0.2", "stamp": {"text": "패소", "at": "패소했다고"}}])
sh("closeup", 96, who="yjm", side="left", set="office", time="night", emotion="sad", pose="idle",
   labels=[lab("회사는 돌아오지 않았다", "돌아오지", "red", x=1350, y=860, size=90)])
sh("walk", [97, 98], set="street", time="dusk", tag="2009년", chars=[ch("yjm", 0, "calm", "idle")],
   labels=[lab("끝내 재건되지 못한 그룹", "끝내", "cream", x=1350, y=260, size=90)])
sh("closeup", 99, who="m1", side="right", set="home", time="day", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "새 주인 밑에서는?", "at": "새", "thought": True})

# ── 5장 · 외환위기가 삼킨 두 번째 주인
chap("외환위기가 삼킨 두 번째 주인", "5장")
sh("wide", [100, 101], set="office", era="modern", wall="teal", time="day", tag="한일그룹",
   chars=[ch("hanil", 960, "smug", "hips", beats=[{"at": "빚이", "pose": "stressed", "emotion": "nervous"}])],
   lower_third={"name": "한일그룹", "sub": "두 번째 주인", "at": "한일그룹은"})
sh("closeup", [102, 103], who="stu", side="left", set="home", time="day", emotion="sad", pose="shrug",
   labels=[lab("농구화 최대 275mm (보도)", "275밀리미터라", "red", x=1350, y=860, size=90)])
sh("table", 104, items=[{"type": "receipt", "title": "빚 (보도)", "rows": [["부채비율", "1,039%"], ["국제상사", "약 1조 원"]], "text": "위험", "at": "+0.2"}])
sh("skyline", 105, time="night", tag="1997년", labels=[lab("외환위기", "외환위기가", "red", size=150)])
sh("table", [106, 107], items=[{"type": "newspaper", "title": "1998년 9월 (보도)", "text": "국제상사 최종 부도 → 1999년 1월 법정관리", "at": "+0.2", "stamp": {"text": "법정관리", "at": "법정관리가"}}])
sh("closeup", 108, who="m1", side="left", set="home", time="night", emotion="shocked", pose="facepalm",
   stamp={"text": "법원 관리", "at": "법원의", "color": "red"})
sh("icon", [109, 110], icons=[{"name": "lock", "label": "프로스펙스·아티스만 남기고 (보도)", "at": "+0.2"}])
sh("chart", 111, board="white", chart={"type": "bar", "values": [3, 2], "labels": ["전", "후"], "title": "직원 3분의 1이 떠났다 (보도)", "show_values": False, "highlight": 1, "trend": "down", "at": "+0.3"})
sh("icon", 112, icons=[{"name": "building", "text": "2,000억+", "label": "국제센터빌딩 자산 (보도)", "at": "+0.2"}])
sh("closeup", 113, who="m1", side="right", set="home", time="day", emotion="excited", pose="point",
   labels=[lab("반전", "반전이", "green", x=600, y=860, size=140)])
sh("wide", [114, 115], set="board", time="day", tag="광고 촬영장",
   chars=[ch("emp", 760, "excited", "present")],
   props=[{"icon": "money", "x": 1400, "y": 760, "s": 0.7, "at": "+0.3"}],
   labels=[lab("스타 모델 · 모델료 17억 원 (보도)", "17억", "gold", x=1300, y=250, size=80)])
sh("crowd", [116, 117], count=26, emotion="excited", set="street", labels=[lab("광고 성공 (보도)", "성공했다고", "green", size=110)])
sh("title", 118, text="세 번째 '혹'")
sh("table", [119, 120], items=[{"type": "receipt", "title": "2001년 (보도)", "rows": [["영업이익", "414억 원"], ["순이익", "146억 원"]], "text": "흑자", "at": "+0.2", "ring_at": "414억"}])
sh("versus", 121, colors=["#D8E8F6", "#E6E6E6"], left={"who": "emp", "title": "국제상사 450억", "emotion": "confident", "pose": "point", "at": "+0.3"},
   right={"who": "m1", "title": "나이키와 비슷", "emotion": "shocked", "pose": "idle", "at": "나이키와"},
   stamp={"text": "2002년 1분기", "at": "1분기", "color": "red"})
sh("chart", 122, board="chalk", chart={"type": "bar", "values": [610, 200], "labels": ["2000년 (610%+)", "2002년 (200%대)"], "suffix": "%", "title": "부채비율 (보도)", "show_values": False, "highlight": 1, "trend": "down", "at": "+0.3"})
sh("walk", [123, 124], set="street", time="day", chars=[ch("emp", 0, "happy", "idle")],
   labels=[lab("다시 뛰기 시작하다", "다시", "green", x=1350, y=260, size=100)])

# ── 6장 · 주주 97%가 반대한 매각
chap("주주 97%가 반대한 매각", "6장")
sh("wide", [125, 126], set="office", era="modern", wall="cream", time="day", tag="2002년 6월",
   chars=[ch("eland", 960, "confident", "present", enter="right")],
   lower_third={"name": "이랜드", "sub": "공개입찰 참여", "at": "이랜드가"},
   labels=[lab("500억 원에 인수 (보도)", "500억", "gold", x=960, y=230, size=95)])
sh("versus", [127, 128], colors=["#E6E6E6", "#D8F0D8"], left={"who": "m1", "title": "예상 2,000억", "emotion": "thinking", "pose": "think", "at": "+0.3"},
   right={"who": "eland", "title": "실제 500억", "emotion": "smug", "pose": "hips", "at": "4분의"})
sh("icon", 129, icons=[{"name": "trophy", "label": "과반 지분 최대주주 (보도)", "at": "+0.2"}])
sh("closeup", 130, who="eland", side="left", set="office", time="day", emotion="excited", pose="present",
   bubble={"who": "eland", "text": "매출 3조, 세계 5위!", "icon": "trophy", "at": "3조"})
sh("crowd", [131, 132], count=20, emotion="angry", set="street", labels=[lab("검은 리본: 매각 반대 (보도)", "검은", "red", size=95)])
sh("closeup", 133, who="emp", side="right", set="office", time="day", emotion="angry", pose="point",
   bubble={"who": "emp", "text": "불투명한 입찰!", "at": "투명하지"})
sh("table", [134, 135], items=[{"type": "newspaper", "title": "2003년 1월", "text": "기업 매각 공고 (보도)", "at": "+0.2", "stamp": {"text": "매각 공고", "at": "공고를"}}])
sh("closeup", [136, 137], who="m1", side="left", set="home", time="day", emotion="shocked", pose="facepalm",
   labels=[lab("이상한 싸움", "이상한", "red", x=1350, y=860, size=120)])
sh("wide", 138, set="office", era="modern", wall="blue", time="day", tag="우선협상 대상자",
   chars=[ch("e1", 960, "confident", "present", enter="right")],
   lower_third={"name": "E1", "sub": "LS그룹 에너지 회사", "at": "E1입니다"})
sh("chart", 139, board="white", chart={"type": "bar", "values": [51.8, 25.9], "labels": ["지금", "신주 발행 뒤"], "suffix": "%", "title": "이랜드 지분 (보도)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"})
sh("title", 140, text="네 번째 '혹'")
sh("counter", 141, value={"from": 0, "to": 97.37, "suffix": "%", "at": "+0.3", "color": "red"}, caption="2006년 7월 관계인 집회 · 주주 반대 (보도)", icon="warning")
sh("table", 142, items=[{"type": "receipt", "title": "찬성률 (보도)", "rows": [["담보권자", "100%"], ["채권자", "97.86%"], ["주주", "반대"]], "text": "엇갈림", "at": "+0.2"}])
sh("closeup", [143, 144], who="eland", side="right", set="office", time="day", emotion="worried", pose="explain",
   bubble={"who": "eland", "text": "함께 경영하자", "icon": "handshake", "at": "함께"})
sh("wide", [145, 146], set="office", era="modern", wall="grey", time="day", tag="2006년 7월 18일",
   chars=[ch("jdg", 760, "calm", "present"), ch("e1", 1300, "happy", "celebrate")],
   labels=[lab("법원, E1 인수 인가 (결정문)", "인가했습니다", "gold", x=960, y=230, size=95)],
   stamp={"text": "항고 기각", "at": "기각했습니다", "color": "red"})
sh("closeup", 147, who="m1", side="left", set="home", time="dusk", emotion="shocked", pose="idle",
   labels=[lab("반대해도 진행된 매각", "그대로", "red", x=1350, y=860, size=95)])
sh("wide", [148, 149], set="office", era="modern", wall="teal", time="day", tag="2008년 1월",
   chars=[ch("ls", 960, "confident", "present", beats=[{"at": "LS네트웍스였습니다", "pose": "celebrate"}])],
   labels=[lab("국제상사 → LS네트웍스", "LS네트웍스였습니다", "gold", x=960, y=230, size=95)],
   stamp={"text": "간판 교체", "at": "사라집니다", "color": "red"})
sh("skyline", [150, 151], time="day", tag="2010년", labels=[lab("국제센터빌딩 → LS용산타워 (보도)", "LS용산타워로", size=90), lab("새 주인의 가장 큰 재산", "재산이", "cream", y=420)])

# ── 7장 · 걷는 사람들의 운동화
chap("걷는 사람들의 운동화", "7장")
sh("walk", [152, 153], set="street", time="day", chars=[ch("stu", 0, "happy", "idle")],
   labels=[lab("달리기 대신 걷기", "걷는", "gold", x=1350, y=260, size=100)])
sh("wide", [154, 155], set="board", time="day", tag="2009년 9월",
   chars=[ch("ls", 760, "confident", "present", beats=[{"at": "인기를", "pose": "celebrate", "emotion": "excited"}])],
   props=[{"icon": "gift", "x": 1400, "y": 760, "s": 0.7, "at": "+0.3"}],
   labels=[lab("워킹화 브랜드 W", "W를", "gold", x=1300, y=250, size=110)])
sh("chart", [156, 157], board="chalk", chart={"type": "bar", "values": [41, 17.5], "labels": ["프로스펙스", "나이키"], "suffix": "%", "title": "워킹화 하면 떠오르는 브랜드 (2010년 · 보도)", "show_values": True, "highlight": 0, "trend": "up", "at": "+0.3"})
sh("counter", 158, value={"from": 0, "to": 100, "suffix": "만 켤레", "at": "+0.3", "color": "gold"}, caption="2013년 김연아 라인 누적 판매 (보도)", icon="trophy")
sh("counter", 159, value={"from": 0, "to": 1250, "suffix": "만 켤레", "at": "+0.3", "color": "green"}, caption="워킹화 누적 판매 · 2022년 1월까지 (보도)", icon="chart_up")
sh("icon", [160, 161], icons=[{"name": "coins", "text": "200억", "label": "2010년대 초 연평균 영업이익 (보도)", "at": "+0.2"}, {"name": "heart", "label": "국민 워킹화", "at": "워킹화로"}])
sh("closeup", [162, 163], who="ls", side="left", set="office", time="day", emotion="smug", pose="point",
   bubble={"who": "ls", "text": "브랜드를 더!", "icon": "shopping", "at": "들여와"})
sh("crowd", [164, 165], count=22, emotion="happy", set="street", labels=[lab("몽벨 · 잭울프스킨 · 스케쳐스", "몽벨", "gold", size=90)])
sh("closeup", 166, who="m1", side="right", set="home", time="dusk", emotion="worried", pose="think",
   labels=[lab("붐이 꺼지자 짐이 됐다", "짐이", "red", x=600, y=860, size=95)])
sh("title", 167, text="다섯 번째 '혹'")
sh("chart", [168, 169], board="white", chart={"type": "bar", "values": [200, -680, -580], "labels": ["2010년대 초 평균", "2015년", "2016년"], "suffix": "억", "title": "영업이익 (보도)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"},
   labels=[lab("세 배가 넘는 손실 (계산)", "세", "red")])
sh("table", [170, 171], items=[{"type": "receipt", "title": "정리 (보도)", "rows": [["잭울프스킨", "철수"], ["스케쳐스", "270억 원"]], "text": "정리", "at": "+0.2"}])
sh("icon", [172, 173], icons=[{"name": "chart_up", "label": "2017~2018년 작은 흑자 (보도)", "at": "+0.2"}, {"name": "chart_down", "text": "-220억", "label": "2019년 영업손실 (보도)", "at": "2019년"}])
sh("counter", 174, value={"from": 0, "to": 4500, "suffix": "억 원", "at": "+0.3", "color": "red"}, caption="순차입금 약 4,500억 원 안팎 (보도)", icon="moneybag")
sh("closeup", 175, who="m1", side="left", set="home", time="night", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "다른 길?", "at": "다른", "thought": True})

# ── 8장 · 증권사가 된 운동화 회사
chap("증권사가 된 운동화 회사", "8장")
sh("table", [176, 177], hand="ls", items=[{"type": "contract", "title": "2024년 1월 공시 (DART)", "text": "이베스트투자증권 주식 60.98% 현물 분배", "at": "+0.2", "stamp": {"text": "60.98%", "at": "사모펀드가"}}])
sh("wide", [178, 179], set="office", era="modern", wall="blue", time="day", tag="LS증권",
   chars=[ch("ls", 640, "happy", "celebrate"), ch("sec", 1300, "confident", "present", enter="right")],
   labels=[lab("운동화 회사 = 증권사 최대주주", "최대주주가", "gold", x=960, y=230, size=85)])
sh("table", [180, 181], items=[{"type": "receipt", "title": "2024.7 (DART)", "rows": [["차입", "4,600억 원"], ["담보", "용산타워"]], "text": "차환", "at": "+0.2"}])
sh("icon", [182, 183], icons=[{"name": "building", "text": "4,289억", "label": "LS용산타워 장부가액 (DART)", "at": "+0.2"}, {"name": "lock", "label": "옛 국제센터빌딩 → 빚의 담보", "at": "담보가"}])
sh("icon", 184, icons=[{"name": "car", "label": "2024년 11월 바이클로 흡수합병 (DART)", "at": "+0.2"}])
sh("chart", [185, 187], board="chalk", chart={"type": "bar", "values": [3796, 26152], "labels": ["2023년", "2025년"], "suffix": "억", "title": "연결 매출 (DART)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"})
sh("chart", [188, 189], board="white", chart={"type": "bar", "values": [13092, 116854], "labels": ["2023년", "2025년"], "suffix": "억", "title": "자산총계 (DART)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"},
   labels=[lab("아홉 배 가까이 (계산)", "아홉", "gold")])
sh("table", [190, 191], items=[{"type": "receipt", "title": "2025년 (DART)", "rows": [["영업이익", "223억 원"], ["순손실", "191억 원"]], "text": "적자", "at": "+0.2"}])
sh("closeup", 192, who="m1", side="right", set="home", time="day", emotion="calm", pose="explain",
   labels=[lab("채권 손상도 반영 (DART)", "채권", "cream", x=600, y=860, size=90)])
sh("title", 193, text="여섯 번째 '혹'")
sh("versus", [194, 196], colors=["#FFF3D6", "#D8E8F6"], left={"who": "ls", "title": "본사 별도 1,758억", "emotion": "worried", "pose": "idle", "at": "+0.3"},
   right={"who": "sec", "title": "연결 2조 6,152억", "emotion": "confident", "pose": "present", "at": "연결"},
   stamp={"text": "7% 미만", "at": "7%도", "color": "red"})
sh("closeup", 197, who="m1", side="left", set="home", time="day", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "프로스펙스는?", "at": "프로스펙스는", "thought": True})
sh("chart", [198, 199], board="chalk", chart={"type": "bar", "values": [1290, 952], "labels": ["2024년", "2025년"], "suffix": "억", "title": "프로스펙스 매출 (보도)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"},
   labels=[lab("4분의 1 넘게 감소 (계산)", "4분의", "red")])
sh("closeup", 200, who="ls", side="right", set="office", time="day", emotion="calm", pose="explain",
   labels=[lab("리브랜딩 준비 비용 (회사 설명)", "리브랜딩", "cream", x=600, y=860, size=85)])
sh("wide", [201, 202], set="street", time="day", tag="2026년 봄",
   chars=[ch("stu", 760, "happy", "celebrate"), ch("m1", 1250, "excited", "point")],
   labels=[lab("모두를 위한 스포츠 · 러닝", "러닝입니다", "gold", x=960, y=230, size=90)])
sh("icon", 203, icons=[{"name": "target", "label": "상품 라인 · 디자인 · 유통 손질 (보도)", "at": "+0.2"}])
sh("crowd", 204, count=30, emotion="angry", set="void", labels=[lab("꽉 찬 러닝화 시장 (보도)", "꽉", "red", size=100)])
sh("wide", [205, 206], set="office", era="modern", wall="cream", time="day", tag="2026년 3월",
   chars=[ch("ceo", 960, "confident", "present", enter="right")],
   lower_third={"name": "도석구", "sub": "새 대표이사 (DART)", "at": "도석구로"})
sh("title", 207, text="일곱 번째 '혹'")
sh("counter", [208, 209], value={"from": 0, "to": 911, "suffix": "억 원", "at": "+0.3", "color": "red"}, caption="2026년 8월 손해배상 청구 (DART)", icon="warning",
   compare={"text": "목재 펠릿 등 공급계약 관련", "icon": "factory", "at": "목재"})
sh("table", [210, 211], items=[{"type": "receipt", "title": "소송 (DART)", "rows": [["청구액", "911억 원"], ["자기자본", "7.13%"]], "text": "대응", "at": "+0.2"}])
sh("wide", [212, 213], set="office", era="modern", wall="grey", time="day", tag="서울중앙지법",
   chars=[ch("jdg", 960, "calm", "think")],
   labels=[lab("재판 진행 중", "진행", "cream", x=960, y=230, size=110)],
   stamp={"text": "결과 미정", "at": "알", "color": "red"})

# ── 9장 · 2,455원에 걸린 변수
chap("2,455원에 걸린 변수", "9장")
sh("title", 214, text="지금 주가에 걸린 변수")
sh("counter", [215, 216], value={"from": 0, "to": 2455, "suffix": "원", "at": "+0.3"}, caption="2026년 12월 1일 종가 (네이버 증권)", icon="calendar",
   compare={"text": "시가총액 약 1,935억 원 (계산)", "icon": "building", "at": "시가총액은"})
sh("chart", [217, 218], board="white", chart={"type": "bar", "values": [2030, 2455, 4965], "labels": ["52주 최저", "12월 1일", "52주 최고"], "suffix": "원", "title": "LS네트웍스 주가 (네이버 증권)", "show_values": True, "highlight": 1, "at": "+0.3"})
sh("icon", 219, icons=[{"name": "warning", "label": "3월 공매도 과열 종목 (DART)", "at": "+0.2"}, {"name": "clock", "label": "4월 단기과열 지정 예고 (DART)", "at": "4월에는"}])
sh("icon", [220, 221], icons=[{"name": "book", "text": "0.21배", "label": "PBR (계산 · BPS 1만 1,743원)", "at": "+0.2"}, {"name": "chart_down", "text": "-50", "label": "주당순이익 -50원 (2026.9 · 네이버)", "at": "주당순이익은"}])
sh("list", 222, number=1, text="다음 실적", who="m1", emotion="thinking", badge="gold")
sh("icon", [223, 224], icons=[{"name": "calendar", "top": "2027", "text": "미정", "label": "2026년 연간 실적 발표일 미공시", "at": "+0.2"}, {"name": "clock", "label": "지난 3년: 2월 6~11일 (DART)", "at": "지난"}])
sh("counter", [225, 227], value={"from": 0, "to": 80, "suffix": "억 원", "at": "+0.3"}, caption="2026년 3분기 연결 영업이익 (네이버 증권)", icon="chart_up",
   compare={"text": "1~9월 합계 1,144억 원 (계산)", "icon": "coins", "at": "1월부터"})
sh("list", [228, 229], number=2, text="본업 · 프로스펙스", who="m1", emotion="worried", badge="sky")
sh("list", [230, 231], number=3, text="911억 원 소송", who="m1", emotion="sad", badge="red")
sh("title", 232, text="체크할 숫자 3")
sh("counter", 233, value={"from": 0, "to": 952, "suffix": "억 원", "at": "+0.3", "color": "gold"}, caption="① 프로스펙스 매출 · 2025년 (보도)", icon="target")
sh("counter", 234, value={"from": 0, "to": 1758, "suffix": "억 원", "at": "+0.3", "color": "green"}, caption="② 본사 별도 매출 · 2025년 (DART)", icon="chart_up")
sh("icon", 235, icons=[{"name": "lock", "text": "911억", "label": "③ 손해배상 소송 진행 (DART)", "at": "+0.2"}])
sh("map", 236, places=[{"name": "부산 고무 공장", "x": 520, "y": 600}, {"name": "지금 · 증권사를 품은 회사", "x": 1350, "y": 520}], vehicle="car", at="+0.3")
sh("closeup", [237, 238], who="m1", side="left", set="home", time="dusk", emotion="calm", pose="explain",
   stamp={"text": "세 번의 파도", "at": "날벼락", "color": "red"})
sh("wide", [239, 242], set="office", era="modern", wall="cream", time="day",
   chars=[ch("stu", 600, "smile", "wave"), ch("m1", 960, "happy", "wave"), ch("emp", 1320, "smile", "celebrate")],
   labels=[lab("구독 · 좋아요", "구독과", "lime", x=960, y=230, size=130), lab("출처는 설명란", "출처는", "cream", x=960, y=420)],
   polaroid={"at": "출처는", "who": "stu", "caption": "운동회 날의 그 운동화"})

# 빈 화면 방지(2026-11-20 검수): 그래픽 장면의 첫 요소는 장면 시작 직후에 나오게 하고, 나머지만 대사 낱말에 맞춘다
for d in X:
    k = d.get("kind")
    if k == "icon" and d.get("icons"): d["icons"][0]["at"] = "+0.2"
    if k == "table" and d.get("items"): d["items"][0]["at"] = "+0.2"
    if k == "chart" and d.get("chart"): d["chart"]["at"] = "+0.3"
    if k == "counter" and d.get("value"): d["value"]["at"] = "+0.3"

story = {"title": "프로스펙스_v2", "mood": "dramatic", "pattern": 4,
  "pattern_info": {"name": "프로스펙스", "question": "누구나 신어 본 국민 운동화는 왜 사라졌고, 그 회사는 지금 어디에?"},
  "cast": {
    "yjm": {"skin": "light", "outfit": "suit", "color": "#33363D", "shirt": "#F2F2F2", "tie": "#B61917", "hair": "short", "hair_col": "#2A2420", "glasses": True},
    "stu": {"skin": "fair", "outfit": "hoodie", "color": "#2E6FB8", "hair": "long", "hair_col": "#2A2420"},
    "m1": {"skin": "fair", "outfit": "hoodie", "color": "#5E8C6A", "hair": "curly", "hair_col": "#3A2C22"},
    "bank": {"skin": "tan", "outfit": "suit", "color": "#4A4E5A", "shirt": "#E8E8E8", "tie": "#5E8CC8", "hair": "slick", "hair_col": "#1E1A18"},
    "hanil": {"skin": "olive", "outfit": "suit", "color": "#2A3F5F", "shirt": "#F2F2F2", "tie": "#E0C020", "hair": "short", "hair_col": "#1E1A18"},
    "jdg": {"skin": "light", "outfit": "suit", "color": "#1E1A18", "shirt": "#F2F2F2", "tie": "#1E1A18", "hair": "bald", "glasses": True},
    "emp": {"skin": "fair", "outfit": "sweater", "color": "#A8743A", "hair": "short", "hair_col": "#3A2C22"},
    "eland": {"skin": "light", "outfit": "suit", "color": "#6A4C8C", "shirt": "#F2F2F2", "tie": "#F2F2F2", "hair": "curly", "hair_col": "#2A2420"},
    "e1": {"skin": "tan", "outfit": "suit", "color": "#1F3A6B", "shirt": "#F2F2F2", "tie": "#E8485A", "hair": "short", "hair_col": "#1E1A18"},
    "ls": {"skin": "fair", "outfit": "suit", "color": "#003876", "shirt": "#F2F2F2", "tie": "#C71317", "hair": "short", "hair_col": "#2A2420"},
    "sec": {"skin": "light", "outfit": "suit", "color": "#3A3A44", "shirt": "#F2F2F2", "tie": "#22A06B", "hair": "bun", "hair_col": "#3A2C22"},
    "ceo": {"skin": "light", "outfit": "suit", "color": "#2B2B2B", "shirt": "#F2F2F2", "tie": "#003876", "hair": "short", "hair_col": "#8A8480", "glasses": True}},
  "shots": X}
for d in X:
    if d.get("kind") == "walk":
        for c in d.get("chars", []): c.pop("x", None)
json.dump(story, open(os.path.join(P, "story.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(X), "shots")
