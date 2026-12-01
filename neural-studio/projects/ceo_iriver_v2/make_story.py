#!/usr/bin/env python3
"""아이리버 v2 스토리보드 (CEO 시리즈 32편 · 패턴4 '몰락의 전말' 20~25분형).
구조: 전성기 → 결정적 실수 → 숫자 붕괴 → 지금. 앞 1/3 흑백 → 뒤로 갈수록 컬러는 vpattern.py skin 이 입힌다.
실존 인물(양덕준·이기영)은 닮게 그리지 않는 일반 퍼펫 + 이름표만. 로고·제품 사진 없음."""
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
   labels=[lab("MP3 1위 그 회사는 어디로?", "+0", "red", x=1350, y=260, size=95)])
sh("crowd", 2, count=22, emotion="happy", set="street", tag="2000년대 초",
   labels=[lab("교복 주머니 속 음악", "+0.3", "gold", size=100)])
sh("icon", [3, 4], icons=[{"name": "heart", "label": "그 시절 MP3", "at": "+0.2"}, {"name": "trophy", "label": "아이리버", "at": "아이리버입니다"}])
sh("closeup", 5, who="stu", side="left", set="home", time="day", emotion="happy", pose="celebrate",
   bubble={"who": "stu", "text": "한쪽씩 듣자!", "icon": "heart", "at": "이어폰"})
sh("counter", 6, value={"from": 0, "to": 70, "suffix": "%", "at": "+0.3"}, caption="국내 MP3 시장 점유율, 한때 70%까지 (보도)", icon="trophy")
sh("versus", 7, colors=["#E6E6E6", "#D8E8F6"], left={"who": "inv", "title": "상장 날 줄 선 투자자", "emotion": "excited", "pose": "celebrate", "at": "+0.3"},
   right={"who": "ydj", "title": "미국에서도 1위 (보도)", "emotion": "confident", "pose": "present", "at": "미국에서도"})
sh("closeup", 8, who="m1", side="left", set="home", time="night", emotion="shocked", pose="facepalm",
   labels=[lab("그 이름은 이제 없다", "남아", "red", x=1350, y=860, size=100)])
sh("skyline", [9, 10], time="dusk", labels=[lab("드림어스컴퍼니", "드림어스컴퍼니입니다", size=140), lab("음악 앱 '플로' · 코스닥", "플로를", "cream", y=420)])
sh("closeup", 11, who="m1", side="right", set="home", time="night", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "어쩌다?", "at": "어쩌다", "thought": True})
sh("list", 12, number=4, text="전성기 → 실수 → 붕괴 → 지금", who="m1", emotion="confident", badge="red")
sh("icon", 13, icons=[{"name": "chart_up", "label": "지금 주가에 걸린 변수", "at": "+0.2"}, {"name": "target", "label": "숫자로 정리", "at": "숫자로"}])

# ── 1장 · 삼성맨 일곱 명의 작은 회사
chap("삼성맨 일곱 명의 작은 회사", "1장")
sh("walk", [14, 15], set="street", time="day", tag="1999년", chars=[ch("ydj", 0, "confident", "idle")],
   labels=[lab("회사를 세우다", "세웁니다", "gold", x=1350, y=260)],
   lower_third={"name": "양덕준", "sub": "창업자 · 삼성전자 20년 (보도)", "at": "양덕준이"})
sh("table", 16, hand="ydj", items=[{"type": "letter", "title": "1978년 삼성전자 입사 (보도)", "text": "반도체 홍콩지사장 · 수출 담당 이사", "at": "+0.2", "ring_at": "반도체"}])
sh("closeup", 17, who="ydj", side="left", set="office", time="day", emotion="smug", pose="point",
   bubble={"who": "ydj", "text": "직접 만들자!", "icon": "bulb", "at": "기계를"})
sh("table", [18, 19], items=[{"type": "receipt", "title": "레인콤 (보도)", "rows": [["자본금", "3억 원"], ["직원", "7명"]], "text": "1999년 출발", "at": "+0.2", "ring_at": "7명이었다고"}])
sh("wide", [20, 21], set="office", era="old", wall="sand", time="day", tag="2000년",
   chars=[ch("ydj", 760, "happy", "present", beats=[{"at": "세계에서", "pose": "celebrate", "emotion": "excited"}])],
   props=[{"icon": "gift", "x": 1400, "y": 760, "s": 0.8, "at": "세계에서"}],
   labels=[lab("MP3 CD 플레이어 세계 첫 출시 (보도)", "세계에서", "gold", x=1300, y=250, size=75)])
sh("icon", 22, icons=[{"name": "trophy", "text": "1위", "label": "2001년 MP3 CD 플레이어 세계 점유율 (보도)", "at": "+0.2"}])
sh("closeup", 23, who="m1", side="right", set="home", time="day", emotion="excited", pose="point",
   stamp={"text": "아이리버", "at": "아이리버였습니다", "color": "red"})
sh("map", [24, 25], places=[{"name": "서울 본사", "x": 1350, "y": 480}, {"name": "홍콩 법인 (2002.12)", "x": 760, "y": 760}], vehicle="ship", at="+0.3",
   labels=[lab("디자인과 기술로 승부", "디자인과", "gold")])
sh("wide", [26, 27], set="board", time="day", tag="2002년 9월",
   chars=[ch("ydj", 760, "confident", "present", beats=[{"at": "플래시", "pose": "hold", "emotion": "excited"}])],
   props=[{"icon": "phone", "x": 1400, "y": 760, "s": 0.6, "at": "플래시"}],
   labels=[lab("플래시 메모리 MP3", "플래시", "gold", x=1300, y=250, size=95)])
sh("icon", [28, 29], icons=[{"name": "heart", "label": "CD도 하드디스크도 없이", "at": "+0.2"}, {"name": "gift", "label": "손가락만 한 크기", "at": "흔들려도"}])
sh("crowd", 30, count=24, emotion="excited", set="street", labels=[lab("갖고 싶은 물건 1순위", "1순위가", "gold", size=110)])
sh("closeup", 31, who="m1", side="left", set="home", time="day", emotion="excited", pose="celebrate",
   labels=[lab("매출 폭발", "폭발합니다", "green", x=1350, y=860, size=120)])
sh("chart", [32, 33], board="chalk", chart={"type": "bar", "values": [80, 534, 800, 2259], "labels": ["2000", "2001", "2002", "2003"], "suffix": "억", "title": "레인콤 매출 (보도)", "show_values": True, "highlight": 3, "trend": "up", "at": "+0.3"})
sh("counter", 34, value={"from": 80, "to": 2259, "suffix": "억 원", "at": "+0.3", "color": "green"}, caption="매출 2000년 80억 → 2003년 2,259억 원 (보도)", icon="chart_up",
   compare={"text": "3년 만에 30배 가까이 (계산)", "icon": "trophy", "at": "30배"})

# ── 2장 · 480대 1의 상장 날
chap("480대 1의 상장 날", "2장")
sh("skyline", 35, time="day", tag="2003년 12월", labels=[lab("코스닥 상장", "코스닥에", size=140)])
sh("title", 36, text="첫 번째 '혹'")
sh("counter", 37, value={"from": 0, "to": 480, "suffix": " 대 1", "at": "+0.3", "color": "gold"}, caption="공모 청약 경쟁률 (보도)", icon="trophy")
sh("crowd", 38, count=30, emotion="excited", set="street", labels=[lab("청약 자금 3조 원 육박 (보도)", "3조", "gold", size=95)])
sh("table", [39, 40], items=[{"type": "receipt", "title": "상장 첫날 (보도)", "rows": [["공모가", "4만 7천 원"], ["시초가", "9만 4천 원"]], "text": "공모가의 두 배", "at": "+0.2", "ring_at": "시초가는"}])
sh("chart", [41, 42], board="white", chart={"type": "bar", "values": [47000, 94000, 120000], "labels": ["공모가", "첫날 시초가", "한 달 뒤 (12만 원대)"], "suffix": "원", "title": "레인콤 주가 (보도)", "show_values": False, "highlight": 2, "trend": "up", "at": "+0.3"},
   labels=[lab("12만 원대 (보도)", "12만", "green")])
sh("map", [43, 44], places=[{"name": "한국", "x": 1400, "y": 520}, {"name": "미국 시장", "x": 480, "y": 520}], vehicle="ship", at="+0.3",
   labels=[lab("바다를 건너다", "바다를", "gold")])
sh("title", 45, text="두 번째 '혹'")
sh("wide", 46, set="street", shop="전자 매장", time="day", tag="미국",
   chars=[ch("ydj", 760, "excited", "celebrate"), ch("m1", 1250, "shocked", "idle")],
   labels=[lab("진출 6개월 만에 점유율 1위 (보도)", "6개월", "gold", x=960, y=230, size=85)])
sh("counter", 47, value={"from": 0, "to": 100, "suffix": "만 대+", "at": "+0.3"}, caption="베스트바이에서 한 제품 판매량 (보도)", icon="shopping")
sh("closeup", [48, 49], who="stu", side="right", set="home", time="day", emotion="excited", pose="point",
   bubble={"who": "stu", "text": "사 주세요!", "icon": "gift", "at": "조르는"})
sh("counter", 50, value={"from": 0, "to": 70, "suffix": "%", "at": "+0.3", "color": "gold"}, caption="국내 시장 점유율, 70%까지 (보도)", icon="trophy")
sh("table", [51, 52], hand="ydj", items=[{"type": "receipt", "title": "2004년 실적 (보도)", "rows": [["매출", "4,540억 원"], ["순이익", "435억 원"]], "text": "전성기의 정점", "at": "+0.2"}])
sh("versus", 53, colors=["#E6E6E6", "#D8F0D8"], left={"who": "ydj", "title": "1999년 · 직원 7명", "emotion": "calm", "pose": "idle", "at": "+0.3"},
   right={"who": "ydj", "title": "2004년 · 매출 4,540억", "emotion": "excited", "pose": "celebrate", "at": "4,540억"})
sh("icon", 54, icons=[{"name": "lock", "label": "창업 이후 적자 0번 (보도)", "at": "+0.2"}])
sh("closeup", 55, who="ydj", side="left", set="office", time="day", emotion="smug", pose="hips",
   stamp={"text": "한국의 잡스", "at": "스티브", "color": "red"})
sh("closeup", [56, 57], who="m1", side="right", set="home", time="night", emotion="worried", pose="think",
   labels=[lab("진짜 잡스가 같은 시장에", "진짜", "red", x=600, y=860, size=95)])
sh("closeup", [58, 59], who="m1", side="left", set="home", time="night", emotion="thinking", pose="point",
   bubble={"who": "m1", "text": "1년 만에 적자?", "at": "1년", "thought": True})

# ── 3장 · 사과 한 알이 떨어진 날
chap("사과 한 알이 떨어진 날", "3장")
sh("wide", [60, 61], set="board", time="day", tag="경쟁자 등장",
   chars=[ch("apl", 760, "confident", "present"), ch("ydj", 1300, "nervous", "idle")],
   labels=[lab("애플 아이팟", "아이팟입니다", "cream", x=960, y=230, size=110)])
sh("icon", [62, 63], icons=[{"name": "house", "label": "작은 플래시 시장 = 레인콤의 무대", "at": "+0.2"}, {"name": "warning", "label": "애플이 내려온다", "at": "내려옵니다"}])
sh("wide", [64, 65], set="office", era="modern", wall="grey", time="day", tag="2005년 9월",
   chars=[ch("apl", 960, "smug", "present", beats=[{"at": "쌌습니다", "pose": "point", "emotion": "confident"}])],
   props=[{"icon": "phone", "x": 1400, "y": 760, "s": 0.5, "at": "나노를"}],
   labels=[lab("아이팟 나노 발표", "나노를", "cream", x=960, y=230, size=100)])
sh("table", [66, 67], items=[{"type": "receipt", "title": "국내 가격 (보도)", "rows": [["2기가바이트", "23만 원"], ["4기가바이트", "29만 원"]], "text": "아이팟 나노", "at": "+0.2", "ring_at": "29만"}])
sh("counter", 68, value={"from": 0, "to": 30, "suffix": "%+", "at": "+0.3", "color": "red"}, caption="기존 제품보다 싸다는 평가 (보도)", icon="chart_down")
sh("crowd", 69, count=28, emotion="excited", set="street", labels=[lab("첫날 예약 250만 대 (보도)", "250만", "gold", size=100)])
sh("title", 70, text="세 번째 '혹'")
sh("versus", 71, colors=["#D8E8F6", "#E6E6E6"], left={"who": "smg", "title": "메모리 대량 공급 (보도)", "emotion": "confident", "pose": "hold", "at": "+0.3"},
   right={"who": "apl", "title": "아이팟 나노", "emotion": "happy", "pose": "celebrate", "at": "삼성전자였다고"})
sh("table", [72, 73], items=[{"type": "newspaper", "title": "2005년 9월 (보도)", "text": "30~40% 싼 값 공급 '의혹'", "at": "+0.2", "stamp": {"text": "확인 안 됨", "at": "확인된"}}])
sh("closeup", [74, 75], who="m1", side="right", set="home", time="day", emotion="calm", pose="explain",
   labels=[lab("핵심 부품 = 메모리", "핵심", "cream", x=600, y=860, size=110)])
sh("icon", 76, icons=[{"name": "coins", "label": "싸게, 많이 사는 쪽이 유리", "at": "+0.2"}])
sh("wide", [77, 79], set="street", time="dusk",
   chars=[ch("apl", 420, "confident", "point"), ch("ydj", 960, "nervous", "stressed", beats=[{"at": "협공을", "pose": "facepalm", "emotion": "shocked"}]), ch("smg", 1500, "confident", "point")],
   labels=[lab("밖에선 애플, 안에선 삼성", "밖에서는", "red", x=960, y=230, size=95)])
sh("closeup", [80, 81], who="ydj", side="left", set="office", time="night", emotion="worried", pose="think",
   labels=[lab("디자인도 가격도 밀린다", "디자인도", "red", x=1350, y=860, size=95)])
sh("chart", [82, 83], board="chalk", chart={"type": "bar", "values": [70, 40], "labels": ["한때", "2005년"], "suffix": "%대", "title": "레인콤 국내 점유율 (보도)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"})
sh("chart", 84, board="white", chart={"type": "bar", "values": [3, 10], "labels": ["2005년 1월", "그 뒤"], "suffix": "%", "title": "애플 국내 점유율 (보도)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"})
sh("table", [85, 86], hand="ydj", items=[{"type": "receipt", "title": "2005년 (보도)", "rows": [["마케팅비", "3배 이상"], ["제품 가격", "약 20% 하락"]], "text": "쓰는 돈은 늘고, 받는 값은 줄고", "at": "+0.2"}])
sh("skyline", 87, time="night", tag="2005년", labels=[lab("성적표", "결과가", "red", size=140)])
sh("title", 88, text="네 번째 '혹'")
sh("versus", [89, 91], colors=["#D8F0D8", "#F6C7B6"], left={"who": "ydj", "title": "2004년 순이익 435억", "emotion": "happy", "pose": "celebrate", "at": "+0.3"},
   right={"who": "ydj", "title": "2005년 순손실 356억", "emotion": "shocked", "pose": "facepalm", "at": "356억"},
   stamp={"text": "영업적자 117억", "at": "117억", "color": "red"})
sh("closeup", [92, 93], who="m1", side="left", set="home", time="night", emotion="shocked", pose="facepalm",
   stamp={"text": "1년 만에 적자", "at": "1위", "color": "red"})
sh("chart", [94, 96], board="white", chart={"type": "line", "values": [60000, 10000], "labels": ["2004년 (6만 원대)", "2005년 6월 (1만 원대)"], "title": "레인콤 주가 (무상증자 뒤 · 보도)", "show_values": False, "trend": "down", "at": "+0.3"},
   labels=[lab("무상증자 뒤 기준", "무상증자로", "cream")])
sh("chart", [97, 98], board="chalk", chart={"type": "bar", "values": [1424, 379], "labels": ["2004년 3분기", "2006년 1분기"], "suffix": "억", "title": "분기 매출 (보도)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"},
   labels=[lab("3분의 1도 안 된다", "3분의", "red")])
sh("table", [99, 100], items=[{"type": "receipt", "title": "2006년 1분기 (보도)", "rows": [["영업손실", "136억 원"], ["감원", "80여 명"]], "text": "구조조정", "at": "+0.2"}])
sh("counter", 101, value={"from": 0, "to": 6080, "suffix": "원", "at": "+0.3", "color": "red"}, caption="2006년 7월 7일 주가 6,080원 (보도)", icon="chart_down")

# ── 4장 · 펀드에 넘어간 창업자의 회사
chap("펀드에 넘어간 창업자의 회사", "4장")
sh("closeup", 102, who="ydj", side="right", set="office", time="night", emotion="worried", pose="stressed",
   bubble={"who": "ydj", "text": "돈이 필요해", "icon": "moneybag", "at": "돈이"})
sh("wide", 103, set="office", era="modern", wall="blue", time="day", tag="2006년 12월",
   chars=[ch("bogo", 960, "confident", "present", enter="right")],
   lower_third={"name": "보고펀드", "sub": "사모펀드", "at": "보고펀드의"})
sh("counter", 104, value={"from": 0, "to": 430, "suffix": "억 원", "at": "+0.3"}, caption="보고펀드 유상증자 투자 (보도)", icon="moneybag")
sh("table", [105, 107], hand="bogo", items=[{"type": "contract", "title": "2007년 2월 최대주주 변경", "text": "양덕준 → 보고펀드 쪽", "at": "+0.2", "stamp": {"text": "주인 교체", "at": "펀드의"}}],
   labels=[lab("창업자는 2대 주주로", "2대", "red")])
sh("icon", [108, 109], icons=[{"name": "book", "label": "전자사전", "at": "+0.2"}, {"name": "laptop", "label": "멀티미디어 기기", "at": "멀티미디어"}, {"name": "phone", "label": "와이브로 단말기", "at": "와이브로"}])
sh("skyline", [110, 111], time="dusk", labels=[lab("더 큰 파도", "파도를", "red", size=130), lab("스마트폰", "스마트폰입니다", "cream", y=420)])
sh("closeup", [112, 113], who="m1", side="left", set="home", time="day", emotion="thinking", pose="hold",
   labels=[lab("전화기 하나면 끝", "전화기", "red", x=1350, y=860, size=100)])
sh("versus", [114, 115], colors=["#E6E6E6", "#F6C7B6"], left={"who": "ydj", "title": "작은 기계 싸움: 승리", "emotion": "smug", "pose": "hips", "at": "+0.3"},
   right={"who": "m1", "title": "전화기 안 싸움", "emotion": "confident", "pose": "point", "at": "전화기"})
sh("walk", [116, 117], set="street", time="dusk", tag="2008년", chars=[ch("ydj", 0, "sad", "idle")],
   labels=[lab("창업자, 회사를 떠나다", "떠납니다", "red", x=1350, y=260, size=95)])
sh("wide", [118, 119], set="office", era="modern", wall="teal", time="day", tag="2009년",
   chars=[ch("m1", 960, "thinking", "present")],
   labels=[lab("레인콤 → 아이리버", "아이리버로", "gold", x=960, y=230, size=110)])
sh("icon", 120, icons=[{"name": "phone", "label": "2011년 스마트폰 출시", "at": "+0.2"}])
sh("title", 121, text="다섯 번째 '혹'")
sh("chart", 122, board="white", chart={"type": "bar", "values": [2000, 100], "labels": ["한때 (2,000명+)", "그 뒤 (100명 이하)"], "suffix": "명", "title": "직원 수 (보도)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"})
sh("icon", 123, icons=[{"name": "calendar", "top": "적자", "text": "13", "label": "13분기 연속 적자 (보도)", "at": "+0.2"}])
sh("chart", [124, 125], board="chalk", chart={"type": "bar", "values": [4540, 540], "labels": ["2004년", "2013년"], "suffix": "억", "title": "매출 (보도)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"},
   labels=[lab("8분의 1도 안 된다 (계산)", "8분의", "red")])
sh("closeup", [126, 128], who="m1", side="right", set="home", time="night", emotion="worried", pose="think",
   bubble={"who": "m1", "text": "마지막 한 수?", "at": "마지막으로", "thought": True})

# ── 5장 · 70만 원짜리 마지막 승부
chap("70만 원짜리 마지막 승부", "5장")
sh("wide", [129, 130], set="board", time="day", tag="2012년 10월",
   chars=[ch("m1", 760, "confident", "present", beats=[{"at": "아스텔앤컨입니다", "pose": "celebrate", "emotion": "excited"}])],
   props=[{"icon": "trophy", "x": 1400, "y": 760, "s": 0.7, "at": "아스텔앤컨입니다"}],
   labels=[lab("새 브랜드 '아스텔앤컨'", "아스텔앤컨입니다", "gold", x=1300, y=250, size=90)])
sh("icon", 131, icons=[{"name": "heart", "label": "음악만 듣는 고급 기계", "at": "+0.2"}])
sh("counter", 132, value={"from": 0, "to": 70, "suffix": "만 원대", "at": "+0.3", "color": "gold"}, caption="첫 제품 가격 (2012년 · 보도)", icon="moneybag")
sh("versus", 133, colors=["#F6C7B6", "#FFF3D6"], left={"who": "ydj", "title": "싸게 많이 → 패배", "emotion": "sad", "pose": "shrug", "at": "+0.3"},
   right={"who": "m1", "title": "비싸게 조금", "emotion": "confident", "pose": "point", "at": "비싸게"})
sh("table", [134, 135], items=[{"type": "receipt", "title": "아스텔앤컨 (보도)", "rows": [["연구개발", "1년"], ["비싼 제품", "300만 원 수준"]], "text": "명품 전략", "at": "+0.2"}])
sh("crowd", [136, 137], count=16, emotion="happy", set="street", labels=[lab("의외로 통했다", "통합니다", "green", size=120)])
sh("closeup", [138, 139], who="m1", side="left", set="home", time="day", emotion="happy", pose="celebrate",
   stamp={"text": "명품", "at": "명품이", "color": "red"})
sh("counter", 140, value={"from": 0, "to": 54, "suffix": "%", "at": "+0.3", "color": "green"}, caption="2014년 아스텔앤컨 매출 비중 (보도)", icon="chart_up")
sh("counter", 141, value={"from": 0, "to": 15, "suffix": "억 원", "at": "+0.3", "color": "green"}, caption="2014년 영업이익, 흑자 전환 (보도)", icon="trophy")
sh("wide", [142, 144], set="office", era="modern", wall="blue", time="day", tag="2014년",
   chars=[ch("skt", 960, "confident", "present", enter="right")],
   lower_third={"name": "SK텔레콤", "sub": "새 주인", "at": "SK텔레콤입니다"})
sh("title", 145, text="여섯 번째 '혹'")
sh("table", 146, hand="skt", items=[{"type": "contract", "title": "2014년 6월 지분 인수 (보도)", "text": "보고펀드 지분 39.57% → 약 295억 원", "at": "+0.2", "stamp": {"text": "39.57%", "at": "295억"}}])
sh("versus", 147, colors=["#D8F0D8", "#F6C7B6"], left={"who": "ydj", "title": "한때 매출 4,540억", "emotion": "happy", "pose": "present", "at": "+0.3"},
   right={"who": "skt", "title": "경영권 값 약 295억", "emotion": "calm", "pose": "hold", "at": "300억"})
sh("table", [148, 149], items=[{"type": "letter", "title": "2014년 12월 (보도)", "text": "SK텔레콤 대상 유상증자 250억 원", "at": "+0.2", "ring_at": "시설과"}])
sh("skyline", 150, time="day", tag="2017년", labels=[lab("또 한 번 큰 판", "판이", "gold", size=130)])
sh("chart", [151, 152], board="white", chart={"type": "bar", "values": [250, 400], "labels": ["SK텔레콤", "SM엔터테인먼트"], "suffix": "억", "title": "2017년 유상증자 650억 원 (보도)", "show_values": True, "highlight": 1, "at": "+0.3"})
sh("versus", 153, colors=["#D8E8F6", "#F6E0F0"], left={"who": "skt", "title": "최대주주", "emotion": "confident", "pose": "arms_crossed", "at": "+0.3"},
   right={"who": "smr", "title": "2대 주주", "emotion": "happy", "pose": "present", "at": "2대"})
sh("map", [154, 155], places=[{"name": "아이리버", "x": 1350, "y": 520}, {"name": "SM 계열 회사 두 곳", "x": 560, "y": 600}], vehicle="car", at="+0.3",
   labels=[lab("기계 → 음악·연예 콘텐츠", "기계", "gold")])
sh("closeup", [156, 157], who="m1", side="right", set="home", time="dusk", emotion="worried", pose="think",
   labels=[lab("그 이름도 오래가지 않는다", "오래가지", "red", x=600, y=860, size=90)])

# ── 6장 · 간판에서 내린 이름
chap("간판에서 내린 이름", "6장")
sh("wide", [158, 159], set="board", time="day", tag="2018년 12월",
   chars=[ch("skt", 760, "happy", "present", beats=[{"at": "플로입니다", "pose": "celebrate"}])],
   props=[{"icon": "phone", "x": 1400, "y": 760, "s": 0.7, "at": "플로입니다"}],
   labels=[lab("음악 스트리밍 '플로'", "플로입니다", "gold", x=1300, y=250, size=95)])
sh("wide", [160, 161], set="office", era="modern", wall="teal", time="day", tag="2019년 3월",
   chars=[ch("m1", 960, "shocked", "idle", beats=[{"at": "간판에서", "pose": "facepalm"}])],
   labels=[lab("아이리버 → 드림어스컴퍼니", "드림어스컴퍼니로", "gold", x=960, y=230, size=90)],
   stamp={"text": "간판 교체", "at": "간판에서", "color": "red"})
sh("map", 162, places=[{"name": "SK텔레콤", "x": 560, "y": 520}, {"name": "드림어스컴퍼니", "x": 1350, "y": 560}], vehicle="car", at="+0.3",
   labels=[lab("플로 사업을 붙이다 (보도)", "플로", "gold")])
sh("versus", [163, 164], colors=["#E6E6E6", "#D8F0D8"], left={"who": "ydj", "title": "기계 한 번 팔기", "emotion": "calm", "pose": "hold", "at": "+0.3"},
   right={"who": "m1", "title": "매달 받는 구독", "emotion": "happy", "pose": "celebrate", "at": "매달"})
sh("closeup", 165, who="m1", side="left", set="home", time="day", emotion="smug", pose="point",
   bubble={"who": "m1", "text": "그럴듯한데?", "at": "그럴듯해", "thought": True})
sh("table", [166, 167], items=[{"type": "newspaper", "title": "2021년 SK텔레콤 분할", "text": "SK스퀘어의 자회사로 · 2022년 '6년 만에 흑자' (보도)", "at": "+0.2", "ring_at": "6년"}])
sh("crowd", [168, 169], count=26, emotion="angry", set="void", labels=[lab("거대한 경쟁자들", "거대한", "red", size=110)])
sh("closeup", [170, 171], who="m1", side="right", set="home", time="night", emotion="worried", pose="explain",
   labels=[lab("틀 때마다 나가는 권리료", "권리자에게", "red", x=600, y=860, size=85)])
sh("counter", [172, 173], value={"from": 0, "to": 2703, "suffix": "억 원", "at": "+0.3"}, caption="2023년 연결 매출 (DART)", icon="chart_down",
   compare={"text": "그런데 영업손실", "icon": "warning", "at": "영업손실이"})
sh("table", [174, 175], items=[{"type": "receipt", "title": "2024년 연결 (DART)", "rows": [["매출 (아이리버 제외)", "2,251억 원"], ["영업손실", "약 32억 원"], ["당기순손실", "약 178억 원"]], "text": "다시 적자", "at": "+0.2"}])
sh("walk", 176, set="street", time="night", chars=[ch("m1", 0, "worried", "idle")],
   labels=[lab("마지막 남은 옛 이름", "옛", "red", x=1350, y=260, size=100)])

# ── 7장 · 부동산 회사로 간 국민 브랜드
chap("부동산 회사로 간 국민 브랜드", "7장")
sh("table", 177, items=[{"type": "phone", "messages": ["2024.12.30 공시", "영업양도 결정"], "at": "+0.2"}],
   labels=[lab("2024년 12월 30일", "2024년", "red")])
sh("title", 178, text="일곱 번째 '혹'")
sh("counter", 179, value={"from": 0, "to": 50, "suffix": "억 원", "at": "+0.3", "color": "red"}, caption="아이리버 사업부문 일체 양도가액 (DART)", icon="moneybag")
sh("wide", [180, 181], set="street", shop="부동산", time="day",
   chars=[ch("mw", 760, "calm", "hold"), ch("m1", 1300, "shocked", "facepalm")],
   labels=[lab("사는 곳: 미왕 (부동산 임대업 · DART)", "부동산", "red", x=960, y=230, size=80)])
sh("table", [182, 183], hand="mw", items=[{"type": "contract", "title": "넘어간 것 (보도)", "text": "아이리버 · 아스텔앤컨 · 홍콩 법인 · 중국 법인 2곳", "at": "+0.2", "stamp": {"text": "양도", "at": "넘어갔다고"}}])
sh("counter", [184, 185], value={"from": 0, "to": 413, "suffix": "억 원", "at": "+0.3"}, caption="이 사업부 2023년 매출 · 전체의 15.29% (DART)", icon="chart_down")
sh("versus", 186, colors=["#FFF3D6", "#F6C7B6"], left={"who": "ydj", "title": "한때 매출 4,540억", "emotion": "happy", "pose": "celebrate", "at": "+0.3"},
   right={"who": "mw", "title": "양도가 50억", "emotion": "calm", "pose": "hold", "at": "50억"},
   stamp={"text": "국민 브랜드", "at": "국민", "color": "red"})
sh("closeup", 187, who="lee", side="left", set="office", time="day", emotion="calm", pose="explain",
   labels=[lab("음악·엔터에 집중 (회사 설명)", "집중하기", "cream", x=1350, y=860, size=85)])
sh("icon", [188, 189], icons=[{"name": "coins", "text": "1,699", "label": "반대 주주 매수청구가 1,699원 (DART)", "at": "+0.2"}, {"name": "handshake", "label": "2025.2.6 주총 가결 (DART)", "at": "주주총회를"}])
sh("counter", [190, 191], value={"from": -32, "to": 5.9, "suffix": "억 원", "at": "+0.3", "color": "green"}, caption="2025년 연결 영업이익 약 5억 9천만 원 · 매출 2,250억 (DART)", icon="chart_up")
sh("table", [192, 193], items=[{"type": "letter", "title": "2025년 9월 공시 (DART)", "text": "음악 투자회사 지분 220억 원 처분", "at": "+0.2", "ring_at": "220억"}])
sh("walk", 194, set="street", time="dusk", chars=[ch("skt", 0, "calm", "idle")],
   labels=[lab("이번엔 SK가 떠난다", "떠납니다", "red", x=1350, y=260, size=100)])
sh("title", 195, text="여덟 번째 '혹'")
sh("table", [196, 197], hand="skt", items=[{"type": "contract", "title": "2025.10.30 주식양수도 계약 (DART)", "text": "지분 31.3% · 1주 2,368원 · 약 550억 원", "at": "+0.2", "stamp": {"text": "매각", "at": "2,368원"}}])
sh("wide", [198, 199], set="office", era="modern", wall="cream", time="day",
   chars=[ch("bmf", 960, "confident", "present", enter="right")],
   lower_third={"name": "비마이프렌즈", "sub": "팬덤 플랫폼 회사", "at": "비마이프렌즈는"},
   labels=[lab("2024년 매출 133억 · 순손실 120억 (DART)", "133억", "cream", x=960, y=230, size=75)])
sh("closeup", [200, 202], who="m1", side="right", set="home", time="day", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "돈은 어디서?", "at": "마련했느냐입니다", "thought": True})
sh("chart", 203, board="chalk", chart={"type": "bar", "values": [220, 330], "labels": ["자기 돈", "빌린 돈"], "suffix": "억", "title": "인수 자금 약 550억 원 (DART)", "show_values": True, "highlight": 1, "at": "+0.3"})
sh("table", 204, hand="bmf", items=[{"type": "contract", "title": "주식 근질권 (DART)", "text": "산 주식 전부를 빚의 담보로", "at": "+0.2", "stamp": {"text": "담보", "at": "담보로"}}])
sh("wide", [205, 207], set="board", time="day", tag="2025년 11월 28일",
   chars=[ch("bmf", 640, "happy", "celebrate"), ch("lee", 1300, "confident", "present", enter="right")],
   lower_third={"name": "이기영", "sub": "대표이사 (2025.12.15 · DART)", "at": "이기영입니다"},
   labels=[lab("최대주주 변경", "최대주주가", "gold", x=960, y=230, size=100)])
sh("table", [208, 209], items=[{"type": "receipt", "title": "2026년 봄 가처분 (DART)", "rows": [["의결권 행사금지", "취하"], ["주총 개최금지", "각하"]], "text": "회사 공시 기준", "at": "+0.2"}])
sh("icon", 210, icons=[{"name": "coins", "text": "5→1", "label": "2026년 8월 주식병합 (DART)", "at": "+0.2"}])
sh("icon", [211, 212], icons=[{"name": "warning", "label": "투자주의 종목 지정 여러 번 (DART)", "at": "+0.2"}, {"name": "target", "label": "소수 계좌 거래 집중", "at": "소수"}])
sh("counter", [213, 214], value={"from": 0, "to": 1294, "suffix": "억 원", "at": "+0.3", "color": "red"}, caption="2026년 1~9월 연결 매출 · 1년 전보다 -21.1% (보도)", icon="chart_down",
   compare={"text": "같은 기간 영업이익 11억 원 (보도)", "icon": "coins", "at": "같은"})
sh("counter", 215, value={"from": 0, "to": 7680, "suffix": "만 원", "at": "+0.3"}, caption="2026년 3분기 연결 영업이익 (보도)", icon="chart_down")
sh("walk", [216, 217], set="street", time="dusk", tag="2020년 6월", chars=[ch("ydj", 0, "calm", "idle")],
   labels=[lab("이름은 남았지만", "남았지만", "cream", x=1350, y=260, size=100)])

# ── 8장 · 3,695원에 걸린 변수
chap("3,695원에 걸린 변수", "8장")
sh("title", 218, text="지금 주가에 걸린 변수")
sh("counter", [219, 220], value={"from": 0, "to": 3695, "suffix": "원", "at": "+0.3"}, caption="2026년 12월 1일 종가 (네이버 증권)", icon="calendar",
   compare={"text": "시가총액 약 548억 원 · PBR 0.38배", "icon": "building", "at": "시가총액은"})
sh("icon", 221, icons=[{"name": "book", "text": "-17", "label": "주당순이익 -17원 (2026.9 · 네이버)", "at": "+0.2"}])
sh("versus", [222, 223], colors=["#E6E6E6", "#F6C7B6"], left={"who": "bmf", "title": "인수가 환산 1만 1,840원 (계산)", "emotion": "calm", "pose": "hold", "at": "+0.3"},
   right={"who": "m1", "title": "지금 3,695원", "emotion": "worried", "pose": "idle", "at": "지금"},
   stamp={"text": "약 3분의 1", "at": "3분의", "color": "red"})
sh("list", 224, number=1, text="다음 실적", who="m1", emotion="thinking", badge="gold")
sh("icon", 225, icons=[{"name": "calendar", "top": "2027", "text": "미정", "label": "2026년 연간 실적 발표일 미공시", "at": "+0.2"}])
sh("closeup", 226, who="m1", side="right", set="home", time="day", emotion="calm", pose="explain",
   labels=[lab("지난 2년: 2월 12일 (DART)", "2월", "cream", x=600, y=860, size=90)])
sh("list", 227, number=2, text="최대주주의 빚", who="m1", emotion="worried", badge="red")
sh("table", [228, 229], items=[{"type": "receipt", "title": "주식 담보 (DART)", "rows": [["대출", "330억 원"], ["만기", "2030.11.27"]], "text": "주가가 흔들릴 때 주목", "at": "+0.2"}])
sh("list", 230, number=3, text="줄어드는 매출", who="m1", emotion="sad", badge="sky")
sh("crowd", [231, 232], count=14, emotion="calm", set="street", labels=[lab("남은 무기: 음악 서비스 · 음악 사업", "남은", "cream", size=85)])
sh("title", 233, text="체크할 숫자 3")
sh("counter", [234, 235], value={"from": 0, "to": 7680, "suffix": "만 원", "at": "+0.3", "color": "green"}, caption="① 분기 영업이익 · 2026년 3분기 (보도)", icon="chart_up")
sh("counter", [236, 237], value={"from": 0, "to": -21.1, "suffix": "%", "at": "+0.3", "color": "red"}, caption="② 누적 매출 증감 · 2026년 1~9월 (보도)", icon="target")
sh("icon", 238, icons=[{"name": "lock", "text": "330억", "label": "③ 최대주주 담보 대출 (DART)", "at": "+0.2"}])
sh("map", 239, places=[{"name": "2004 · MP3 왕국", "x": 520, "y": 600}, {"name": "지금 · 음악 앱", "x": 1350, "y": 520}], vehicle="car", at="+0.3")
sh("closeup", [240, 241], who="m1", side="left", set="home", time="dusk", emotion="calm", pose="explain",
   stamp={"text": "메모리 · 스마트폰", "at": "메모리를", "color": "red"})
sh("wide", [242, 245], set="office", era="modern", wall="cream", time="day",
   chars=[ch("stu", 600, "smile", "wave"), ch("m1", 960, "happy", "wave"), ch("ydj", 1320, "smile", "celebrate")],
   labels=[lab("구독 · 좋아요", "구독과", "lime", x=960, y=230, size=130), lab("출처는 설명란", "출처는", "cream", x=960, y=420)],
   polaroid={"at": "출처는", "who": "stu", "caption": "주머니 속 MP3의 기억"})

# 빈 화면 방지(2026-11-20 검수): 그래픽 장면의 첫 요소는 장면 시작 직후에 나오게 하고, 나머지만 대사 낱말에 맞춘다
for d in X:
    k = d.get("kind")
    if k == "icon" and d.get("icons"): d["icons"][0]["at"] = "+0.2"
    if k == "table" and d.get("items"): d["items"][0]["at"] = "+0.2"
    if k == "chart" and d.get("chart"): d["chart"]["at"] = "+0.3"
    if k == "counter" and d.get("value"): d["value"]["at"] = "+0.3"

story = {"title": "아이리버_v2", "mood": "dramatic", "pattern": 4,
  "pattern_info": {"name": "아이리버", "question": "MP3 하면 떠올리던 그 회사는 왜 사라졌고, 지금 어디에?"},
  "cast": {
    "ydj": {"skin": "light", "outfit": "suit", "color": "#33363D", "shirt": "#F2F2F2", "tie": "#7A3FA0", "hair": "short", "hair_col": "#2A2420", "glasses": True},
    "apl": {"skin": "fair", "outfit": "sweater", "color": "#2B2B2B", "hair": "short", "hair_col": "#8A8480"},
    "smg": {"skin": "tan", "outfit": "suit", "color": "#1F3A6B", "shirt": "#F2F2F2", "tie": "#5E8CC8", "hair": "short", "hair_col": "#1E1A18"},
    "inv": {"skin": "olive", "outfit": "suit", "color": "#5A5A5A", "shirt": "#E8E8E8", "tie": "#E0C020", "hair": "curly", "hair_col": "#3A2C22"},
    "stu": {"skin": "fair", "outfit": "hoodie", "color": "#2E6FB8", "hair": "long", "hair_col": "#2A2420"},
    "bogo": {"skin": "light", "outfit": "suit", "color": "#2A3F5F", "shirt": "#F2F2F2", "tie": "#B61917", "hair": "slick", "hair_col": "#1E1A18"},
    "skt": {"skin": "fair", "outfit": "suit", "color": "#3A3A44", "shirt": "#F2F2F2", "tie": "#E8485A", "hair": "short", "hair_col": "#2A2420"},
    "smr": {"skin": "light", "outfit": "suit", "color": "#6A4C8C", "shirt": "#F2F2F2", "tie": "#F2F2F2", "hair": "bun", "hair_col": "#3A2C22"},
    "mw": {"skin": "tan", "outfit": "sweater", "color": "#A8743A", "hair": "bald", "glasses": True},
    "bmf": {"skin": "fair", "outfit": "hoodie", "color": "#E8A030", "hair": "curly", "hair_col": "#1E1A18"},
    "lee": {"skin": "light", "outfit": "suit", "color": "#272154", "shirt": "#F2F2F2", "tie": "#F2F2F2", "hair": "short", "hair_col": "#2A2420"},
    "m1": {"skin": "fair", "outfit": "hoodie", "color": "#5E8C6A", "hair": "curly", "hair_col": "#3A2C22"}},
  "shots": X}
for d in X:
    if d.get("kind") == "walk":
        for c in d.get("chars", []): c.pop("x", None)
json.dump(story, open(os.path.join(P, "story.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(X), "shots")
