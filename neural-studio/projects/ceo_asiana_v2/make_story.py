"""아시아나 통합 '11조를 떠안았는데, 아시아나 주주는 왜?' v2 스토리보드 (CEO 시리즈 41편, 질문형 제목, 36편 엔씨 방식 + 모션 강화).
구조: 11조 원의 짐 → 3주가 1주로(2020 감자) → 4년의 심사·1조 5,000억 → 0.2736 → 7,030원 매수청구 → 전환사채 소각 → 팔 수 없는 3주 → 12/17 새 대한항공 → 변수.
실존 인물은 등장시키지 않는다(일반 퍼펫). 로고·상표·실제 기체 도색 재현 없음."""
import json, os, sys
P = os.path.dirname(os.path.abspath(__file__)); X = []
sys.path.insert(0, "/home/user/kimhyeoncheol/.claude/skills/reachmora-2d-longform")
from engine.timing import sentences
SS = sentences(open(os.path.join(P, "script.txt"), encoding="utf-8").read())
CUR = [0]
def A(key):   # 앞 장면 다음부터 처음 나오는 문장(겹치는 낱말도 순서대로 찾는다)
    hit = [i for i, s in enumerate(SS) if key in s and i >= CUR[0]]
    assert hit, (key, CUR[0]); return hit[0]
def sh(kind, s, **k):
    d = {"kind": kind}
    if s is not None:
        s = s if isinstance(s, list) else [s]
        a = A(s[0]) if isinstance(s[0], str) else s[0]; b = A(s[-1]) if isinstance(s[-1], str) else s[-1]
        assert b >= a, (s, a, b); d["s"] = list(range(a, b + 1)); CUR[0] = b + 1
    d.update(k); X.append(d)
def lab(text, at, color="lime", **k): return dict(text=text, at=at, color=color, **k)
def ch(id, x, emotion="neutral", pose="idle", **k): return dict(id=id, x=x, emotion=emotion, pose=pose, **k)
def chap(t, n): sh("title", None, text=t, sub=n, hold=1.6)
def hok(n, anchor): sh("title", anchor, text=f"{n} '혹'", stamp={"text": "혹", "at": "+0.3", "color": "red"})



# ── 인트로
sh("skyline", [0, 1], time="night", tag="2026년 12월 · 아시아나항공", labels=[lab("11조를 떠안았는데?", "+0", "gold", size=130)])
sh("counter", [2, 4], value={"from": 7860, "to": 8610, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="12월 11일 종가 · 마지막 거래일 (거래소)", icon="lock",
   stamp={"text": "거래 정지", "at": "사고팔", "color": "red"})
sh("counter", [5, 6], value={"from": 33050, "to": 29650, "suffix": "원", "at": "+0.3", "color": "red"}, caption="대한항공 12/14 → 12/21 종가 (거래소)", icon="chart_down",
   compare={"text": "-10.3% (계산)", "icon": "warning", "at": "10.3%"}, stamp={"text": "-10.3%", "at": "10.3%", "color": "red"})
sh("versus", [7, 8], colors=["#E6E6E6", "#FFE0E0"], left={"who": "m1", "title": "팔 수 없다", "emotion": "sad", "pose": "idle", "at": "+0.3"},
   right={"who": "emp", "title": "받을 주식 값은 움직인다", "emotion": "thinking", "pose": "point", "at": "받을"})
sh("closeup", 9, who="m1", side="right", set="home", time="night", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "도대체 무슨 계산이지?", "at": "+0.2", "thought": True})
sh("list", 10, number=1, text="빚 · 감자 · 심사 · 0.2736 · 7,030원 · 3주", who="m1", emotion="confident", badge="red")
sh("icon", 11, icons=[{"name": "target", "label": "지금 주가에 걸린 변수", "at": "+0.2"}, {"name": "chart_up", "label": "숫자로 정리", "at": "숫자로"}])

# ── 1장
chap("11조 원의 짐", "1장")
sh("wide", [12, 13], set="office", era="modern", wall="cream", time="day", chars=[ch("an1", 760, "confident", "point")],
   labels=[lab("합병 공시 · 아시아나 재무", "+0.3", "gold", x=1350, y=240, size=90)])
sh("counter", 14, value={"from": 0, "to": 113586, "suffix": "억 원", "at": "+0.3", "color": "red"}, caption="아시아나 부채 · 2025년 말 연결 (공시)", icon="moneybag",
   stamp={"text": "11조", "at": "+1.4", "color": "red"})
sh("chart", [15, 17], board="white", chart={"type": "bar", "values": [113586, 8290], "labels": ["부채", "자본"], "suffix": "억", "title": "아시아나 2025년 말 연결 (공시)", "show_values": True, "highlight": 0, "at": "+0.3"},
   stamp={"text": "1,370.2%", "at": "1,370.2%", "color": "red"})
sh("closeup", 18, who="an1", side="left", set="office", time="day", emotion="shocked", pose="explain",
   labels=[lab("9월 말 2,427.4% (보도·연결)", "+0.3", "red", x=1350, y=860, size=80)])
sh("table", 19, items=[{"type": "receipt", "title": "아시아나 2025년 (공시)", "rows": [["매출", "7조 2,668억"], ["영업손실", "3,452억"]], "text": "연결", "at": "+0.2"}])
sh("table", 20, items=[{"type": "contract", "title": "합병 = 포괄 승계", "text": "빚과 계약 전부 → 대한항공", "at": "+0.2", "stamp": {"text": "승계", "at": "+1.0"}}])
sh("chart", [21, 22], board="chalk", chart={"type": "bar", "values": [209.6, 358.8], "labels": ["2023년", "2026년 9월 말"], "suffix": "%", "title": "대한항공 연결 부채비율 (보도)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"})
sh("counter", 23, value={"from": 47720, "to": 182691, "suffix": "억 원", "at": "+0.3", "color": "red"}, caption="대한항공 순차입금 · 인수 전 → 9월 말 (보도)", icon="money",
   compare={"text": "3.8배 (보도)", "icon": "warning", "at": "3.8배"})
hok("첫 번째", 24)
sh("chart", [25, 27], board="white", chart={"type": "bar", "values": [48.9, 9.5], "labels": ["대한항공 1/2→12/14", "아시아나 1/2→12/11"], "suffix": "%", "title": "올해 상승률 (거래소 종가·계산)", "show_values": True, "highlight": 0, "trend": "up", "at": "+0.3"},
   labels=[lab("2만 2,200 → 3만 3,050원", "2만 2,200원", "gold")])
sh("versus", 28, colors=["#D8F0D8", "#E6E6E6"], left={"who": "emp", "title": "짐을 진 쪽 +48.9%", "emotion": "happy", "pose": "celebrate", "at": "+0.3"},
   right={"who": "m1", "title": "아시아나 +9.5%", "emotion": "calm", "pose": "idle", "at": "+0.8"})
sh("walk", 29, set="street", time="dusk", chars=[ch("m1", 0, "thinking", "idle")], labels=[lab("6년 전으로", "+0.3", "gold", x=1350, y=260, size=110)])

# ── 2장
chap("3주가 1주로", "2장")
sh("table", [30, 31], items=[{"type": "newspaper", "title": "2020년 11월 (보도)", "text": "대한항공, 아시아나 인수 공시", "at": "+0.2", "ring_at": "인수"}])
sh("counter", [32, 33], value={"from": 3, "to": 1, "suffix": "주", "at": "+0.3", "color": "red", "short": True}, caption="3대 1 무상감자 · 보상 없음 (보도)", icon="warning",
   stamp={"text": "3 → 1", "at": "3주를", "color": "red"})
sh("icon", [34, 35], icons=[{"name": "calendar", "text": "2020.12", "label": "임시 주총 통과", "at": "+0.2"}, {"name": "clock", "text": "2021.1.15", "label": "거래 재개 (보도)", "at": "2021년"}])
sh("closeup", [36, 37], who="an1", side="right", set="office", time="day", emotion="thinking", pose="explain",
   labels=[lab("재무는 깔끔 · 주식 수는 1/3", "+0.3", "red", x=560, y=860, size=80)])
hok("두 번째", 38)
sh("closeup", 39, who="m1", side="left", set="home", time="night", emotion="sad", pose="think",
   bubble={"who": "m1", "text": "내 주식이 줄었네...", "at": "+0.2", "thought": True})
sh("skyline", 40, time="dusk", tag="2021 → 2024", labels=[lab("생각보다 오래 걸린다", "+0.2", "gold", size=110)])

# ── 3장
chap("4년의 심사, 1조 5,000억", "3장")
sh("map", [41, 44], places=[{"name": "필수 신고국 14곳 (보도)", "x": 520, "y": 480}, {"name": "유럽연합 최종 승인 2024.11.28 (보도)", "x": 1400, "y": 560}], vehicle="plane", at="+0.3")
sh("table", [45, 48], items=[{"type": "contract", "title": "조건: 화물 사업 매각 (보도 · 2024.8.7)", "text": "에어인천 · 4,700억 원", "at": "+0.2", "stamp": {"text": "매각", "at": "4,700억"}}])
sh("icon", 49, icons=[{"name": "handshake", "label": "겹치는 노선 운항 권리 이전", "at": "+0.2"}])
sh("counter", [50, 52], value={"from": 0, "to": 15000, "suffix": "억 원", "at": "+0.3", "color": "gold"}, caption="제3자 배정 유상증자 · 2024년 12월 (보도)", icon="moneybag",
   compare={"text": "1억 3,157만 8,947주 · 주당 1만 1,400원 (계산)", "icon": "coins", "at": "1만 1,400원"})
sh("counter", 53, value={"from": 0, "to": 63.88, "suffix": "%", "at": "+0.3", "color": "gold", "short": True}, caption="대한항공의 아시아나 지분 (공시)", icon="trophy",
   stamp={"text": "최대주주", "at": "+1.2", "color": "gold"})
hok("세 번째", 54)
sh("chart", 55, board="chalk", chart={"type": "bar", "values": [63.88, 36.12], "labels": ["대한항공", "나머지 주주"], "suffix": "%", "title": "아시아나 지분 (공시·계산)", "show_values": True, "highlight": 1, "at": "+0.3"})
sh("closeup", [56, 57], who="m1", side="right", set="home", time="day", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "나는 몇 주 받지?", "at": "+0.4", "thought": True})

# ── 4장
chap("0.2736이라는 숫자", "4장")
sh("wide", [58, 59], set="board", time="day", chars=[ch("emp", 760, "confident", "present")], labels=[lab("5/13 합병 결정 · 12/17 출범", "+0.3", "gold", x=1350, y=240, size=90)])
sh("icon", [60, 61], icons=[{"name": "target", "text": "0.2736432주", "label": "아시아나 1주당 대한항공 주식 (공시)", "at": "+0.2"}],
   stamp={"text": "합병 비율", "at": "0.2736432", "color": "gold"})
sh("table", [62, 64], items=[{"type": "letter", "title": "합병 비율 = 법이 정한 공식 (공시)", "text": "기준시가 · 기준일 5월 12일", "at": "+0.2", "ring_at": "5월 12일"}])
sh("chart", [65, 66], board="white", chart={"type": "bar", "values": [25409, 6953], "labels": ["대한항공", "아시아나"], "suffix": "원", "title": "합병가액 (공시)", "show_values": True, "highlight": 1, "at": "+0.3"},
   labels=[lab("6,953 ÷ 25,409 = 0.2736", "나누면", "gold")])
sh("icon", [67, 68], icons=[{"name": "coins", "text": "약 3.65주", "label": "= 대한항공 1주 (계산)", "at": "+0.2"}, {"name": "money", "label": "1주 미만 = 현금", "at": "현금"}])
hok("네 번째", 69)
sh("closeup", 70, who="an1", side="left", set="office", time="day", emotion="confident", pose="point",
   labels=[lab("아시아나 = 대한항공 × 0.2736", "+0.3", "gold", x=1350, y=860, size=80)])
sh("chart", [71, 72], board="chalk", chart={"type": "bar", "values": [6.0, 16.9], "labels": ["대한항공", "아시아나"], "suffix": "%", "title": "5월 14일 하루 상승률 (거래소)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"},
   stamp={"text": "+16.9%", "at": "16.9%", "color": "green"})
sh("versus", 73, colors=["#E6E6E6", "#D8F0D8"], left={"who": "m1", "title": "아시아나 적자", "emotion": "calm", "pose": "idle", "at": "+0.3"},
   right={"who": "emp", "title": "대한항공 주가", "emotion": "excited", "pose": "point", "at": "대한항공의"})

# ── 5장
chap("7,030원을 고르지 않은 사람들", "5장")
sh("wide", [74, 75], set="street", time="day", chars=[ch("m1", 640, "thinking", "think"), ch("cust", 1250, "smile", "explain")],
   labels=[lab("주식매수청구권", "주식매수청구권", "gold", x=960, y=230, size=110)])
sh("counter", [76, 77], value={"from": 0, "to": 7030, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="매수청구 가격 · 기산일 5월 12일 (공시)", icon="coins")
sh("icon", [78, 79], icons=[{"name": "calendar", "text": "8월 12일", "label": "임시 주총 합병 통과 (공시)", "at": "+0.2"}, {"name": "clock", "text": "9월 1일", "label": "청구 마감 (공시)", "at": "9월 1일"}])
sh("chart", [80, 82], board="white", chart={"type": "bar", "values": [7030, 7710], "labels": ["청구 가격", "9/1 종가"], "suffix": "원", "title": "어느 쪽이 더 받나 (공시·거래소)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"},
   stamp={"text": "+9.7%", "at": "9.7%", "color": "green"})
sh("counter", [83, 84], value={"from": 0, "to": 62187, "suffix": "주", "at": "+0.3", "color": "gold"}, caption="실제 청구 · 680명 (보도)", icon="book",
   compare={"text": "약 4억 3,717만 원 (계산)", "icon": "moneybag", "at": "4억"})
sh("table", 85, items=[{"type": "contract", "title": "합병 계약 조항 (공시)", "text": "청구 1조 원 넘으면 계약 해제 가능", "at": "+0.2", "ring_at": "1조"}])
hok("다섯 번째", 86)
sh("closeup", [87, 89], who="m1", side="left", set="home", time="day", emotion="confident", pose="point",
   labels=[lab("대한항공 주식을 받는다", "+0.3", "gold", x=1350, y=860, size=90)])

# ── 6장
chap("대한항공이 쥐고 있던 아시아나의 빚", "6장")
sh("closeup", [90, 92], who="an1", side="right", set="office", time="night", emotion="thinking", pose="explain",
   labels=[lab("전환사채 = 주식으로 바꿀 수 있는 빚", "+0.3", "gold", x=560, y=860, size=70)])
sh("table", [93, 94], items=[{"type": "letter", "title": "아시아나 전환사채 (공시)", "rows": [["발행", "2025년 11월"], ["금액", "3,000억"], ["전환 가격", "8,860원"]], "text": "", "at": "+0.2"}])
sh("counter", [95, 96], value={"from": 8860, "to": 32378, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="합병 뒤 전환 가격 · 926만 5,550주 (공시)", icon="calendar")
sh("versus", 97, colors=["#FFE0E0", "#E6E6E6"], left={"who": "cust", "title": "남의 손에 넘어가면", "emotion": "thinking", "pose": "point", "at": "+0.3"},
   right={"who": "m1", "title": "내 몫 ↓", "emotion": "sad", "pose": "idle", "at": "기존"})
sh("table", 98, items=[{"type": "contract", "title": "대한항공 이사회 (공시 · 12월 2일)", "text": "승계 후 지체 없이 소각", "at": "+0.2", "stamp": {"text": "소각", "at": "+1.0"}}])
hok("여섯 번째", 99)
sh("icon", [100, 101], icons=[{"name": "lock", "label": "희석 길 하나 차단", "at": "+0.2"}, {"name": "warning", "label": "남은 것: 합병 신주", "at": "남은"}])

# ── 7장
chap("팔 수 없는 3주", "7장")
sh("map", [102, 105], places=[{"name": "12/14 매매 거래 정지", "x": 420, "y": 640}, {"name": "1/3 정지 끝", "x": 960, "y": 460}, {"name": "1/4 신주 상장 예정 (공시)", "x": 1500, "y": 600}], vehicle="plane", at="+0.3")
sh("chart", [106, 109], board="white", chart={"type": "bar", "values": [8610, 8784], "labels": ["아시아나 종가", "대한항공 3만 2,100 × 0.2736"], "suffix": "원", "title": "12월 11일 · 마지막 거래일 (거래소·계산)", "show_values": True, "highlight": 0, "at": "+0.3"},
   stamp={"text": "-2.0%", "at": "2.0%", "color": "red"})
sh("counter", [110, 111], value={"from": 32100, "to": 33050, "suffix": "원", "at": "+0.3", "color": "green"}, caption="12월 14일 · 올해 최고 종가 (거래소)", icon="trophy",
   compare={"text": "아시아나 1주 몫 약 9,044원 (계산)", "icon": "coins", "at": "9,044원"})
sh("counter", [112, 113], value={"from": 33050, "to": 30700, "suffix": "원", "at": "+0.3", "color": "red"}, caption="12월 15일 종가 (거래소)", icon="chart_down",
   compare={"text": "외국인 122만 주 순매도 (보도)", "icon": "warning", "at": "122만"})
sh("counter", [114, 116], value={"from": 8610, "to": 8114, "suffix": "원", "at": "+0.3", "color": "red"}, caption="아시아나 1주 몫 · 대한항공 12/21 종가 2만 9,650원 기준 (계산)", icon="chart_down",
   stamp={"text": "-5.8%", "at": "5.8%", "color": "red"})
hok("일곱 번째", 117)
sh("counter", 118, value={"from": 29650, "to": 31464, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="본전 대한항공 주가 = 8,610 ÷ 0.2736432 (계산)", icon="target")
sh("closeup", 119, who="m1", side="right", set="home", time="night", emotion="sad", pose="think",
   bubble={"who": "m1", "text": "기다리는 것뿐...", "at": "+0.3", "thought": True})

# ── 8장
chap("12월 17일, 새 대한항공", "8장")
sh("skyline", 120, time="day", tag="2026년 12월 17일", labels=[lab("통합 대한항공 출범", "+0.2", "gold", size=110)])
sh("chart", [121, 123], board="chalk", chart={"type": "bar", "values": [36822, 38854], "labels": ["합병 전", "합병 뒤"], "suffix": "만 주", "title": "대한항공 보통주 (공시)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"},
   labels=[lab("새 주식 2,032만 1,549주 · 약 5.2% (계산)", "2,032만", "gold")])
sh("counter", 124, value={"from": 26.13, "to": 24.76, "suffix": "%", "at": "+0.3", "color": "red", "short": True}, caption="한진칼 보유 지분 (공시)", icon="chart_down")
sh("table", [125, 127], items=[{"type": "receipt", "title": "합병 뒤 덩치 · 9월 말 추정 (보도)", "rows": [["자산", "52조 4,086억"], ["부채", "40조 8,533억"], ["통합 비용", "9,000억~1조"], ["아시아나 1~9월", "영업손실 5,755억"]], "text": "", "at": "+0.2"}])
hok("여덟 번째", 128)
sh("versus", [129, 130], colors=["#E6E6E6", "#D8F0D8"], left={"who": "m1", "title": "적자 회사 주주", "emotion": "sad", "pose": "idle", "at": "+0.3"},
   right={"who": "m1", "title": "대한항공 주주", "emotion": "thinking", "pose": "point", "at": "큰"})

# ── 9장
chap("지금 주가에 걸린 변수", "9장")
sh("counter", [131, 133], value={"from": 33050, "to": 29650, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="대한항공 12월 21일 종가 (거래소)", icon="calendar",
   compare={"text": "올해 최고 종가 대비 -10.3% (계산)", "icon": "chart_down", "at": "10.3%"})
sh("list", [134, 136], number=1, text="1월 4일 · 새 주식 2,032만 주", who="m1", emotion="confident", badge="red")
sh("list", [137, 138], number=2, text="통합 비용 9,000억~1조", who="m1", emotion="confident", badge="red")
sh("list", [139, 140], number=3, text="부채비율 358.8%", who="m1", emotion="confident", badge="red")
sh("list", [141, 143], number=4, text="마일리지 · 저비용 항공사 통합", who="m1", emotion="confident", badge="red")
sh("title", 144, text="체크할 숫자 3")
sh("table", [145, 147], items=[{"type": "receipt", "title": "체크 (공시·계산)", "rows": [["교환 비율", "0.2736432"], ["본전 주가", "약 3만 1,464원"], ["신주 상장", "1월 4일"]], "text": "", "at": "+0.2"}])
sh("closeup", [148, 149], who="m1", side="left", set="home", time="night", emotion="thinking", pose="think",
   labels=[lab("11조의 무게를 매일 재는 사람들", "+0.3", "red", x=1350, y=860, size=80)])
sh("wide", [150, 152], set="office", era="modern", wall="cream", time="day",
   chars=[ch("cust", 600, "smile", "wave"), ch("m1", 960, "happy", "wave"), ch("emp", 1320, "smile", "celebrate")],
   labels=[lab("구독 · 좋아요", "구독과", "lime", x=960, y=230, size=130), lab("출처는 설명란", "출처는", "cream", x=960, y=420)],
   polaroid={"at": "출처는", "who": "m1", "caption": "8,610원 → 0.2736 → ?"})

# 빈 화면 방지: 그래픽 장면의 첫 요소는 장면 시작 직후
for d in X:
    k = d.get("kind")
    if k == "icon" and d.get("icons"): d["icons"][0]["at"] = "+0.2"
    if k == "table" and d.get("items"): d["items"][0]["at"] = "+0.2"
    if k == "chart" and d.get("chart"): d["chart"]["at"] = "+0.3"
    if k == "counter" and d.get("value"): d["value"]["at"] = "+0.3"

# ── 모션 강화 패스(12/15): 모든 장면에 카메라 움직임, 그래픽 장면 두 개 중 하나는 whip 전환
GFX = {"icon", "list", "counter", "chart", "versus", "table", "title"}
for i, d in enumerate(X):
    k = d["kind"]; sgn = 1 if i % 2 else -1
    if k in ("walk", "map"): continue
    if "cam" not in d:
        if k in GFX:
            d["cam"] = {"zoom": [1.0, 1.11], "focus": [[960 - 50 * sgn, 560], [960 + 50 * sgn, 530]], "rot": 1.2 * sgn}
        else:
            d["cam"] = {"zoom": [1.04, 1.2], "focus": [[960 + 80 * sgn, 560], [960 - 60 * sgn, 520]], "rot": 1.6 * sgn}
    if k in GFX and i % 2 == 0 and not d.get("polaroid"): d.setdefault("whip", True)

story = {"title": "아시아나_11조와주주_v2", "mood": "dramatic", "pattern": 4,
  "pattern_info": {"name": "아시아나항공", "question": "대한항공이 11조를 떠안았는데, 아시아나 주주는 왜?"},
  "cast": {
    "an1": {"skin": "fair", "outfit": "suit", "color": "#5A4A3A", "shirt": "#E8E8E8", "tie": "#C8A040", "hair": "bun", "hair_col": "#2A2420", "glasses": True},
    "m1": {"skin": "fair", "outfit": "hoodie", "color": "#5E8C6A", "hair": "curly", "hair_col": "#3A2C22"},
    "cust": {"skin": "fair", "outfit": "hoodie", "color": "#E39A3B", "hair": "long", "hair_col": "#2A2420"},
    "emp": {"skin": "light", "outfit": "suit", "color": "#1F4E8C", "shirt": "#F2F2F2", "tie": "#7FA7D9", "hair": "short", "hair_col": "#3A2C22"}},
  "shots": X}
for d in X:
    if d.get("kind") == "walk":
        for c in d.get("chars", []): c.pop("x", None)
# 문장 빠짐·겹침 점검
cov = sorted(i for d in X for i in d.get("s", []))
miss = sorted(set(range(len(SS))) - set(cov)); dup = sorted({i for i in cov if cov.count(i) > 1})
assert not dup, ("겹침", dup)
print("빠진 문장:", miss)
json.dump(story, open(os.path.join(P, "story.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(X), "shots,", len(SS), "sentences")
