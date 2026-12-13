#!/usr/bin/env python3
"""엔씨 '아이온2 그 뒤' v2 스토리보드 (CEO 시리즈 36편 · 18편 엔씨 후속, 20분형, 질문형 제목).
구조: 출시 직전(2025 3분기 적자·기대) → 출시일 -14.6% → 첫 성적표(아이온2 43일 774억) → 리니지 클래식(1998년의 귀환)
→ 모바일 캐주얼 인수(4,550억, 18편 7,741억 바로잡기) → 젠슨 황 랠리(6월 +14.4% / -14.3%) → 아이온2 글로벌·3분기
→ 2026 2조 8,000억·2027 3조 3,000억 약속 → 지금 주가 18만 6,500원에 걸린 변수.
실존 인물(김택진·박병무·젠슨 황)은 닮게 그리지 않는 일반 퍼펫 + 이름표만. 로고·게임 화면·캐릭터·제품 사진 재현 없음.
사람은 공시·보도된 사업 사실만. 사생활·소송·수사는 다루지 않는다."""
import json, os
P = os.path.dirname(os.path.abspath(__file__)); X = []
def M(i): return i
def sh(kind, s, **k):
    d = {"kind": kind}
    if s is not None:
        s = s if isinstance(s, list) else [s]
        d["s"] = list(range(M(s[0]), M(s[-1]) + 1))
    d.update(k); X.append(d)
def lab(text, at, color="lime", **k): return dict(text=text, at=at, color=color, **k)
def ch(id, x, emotion="neutral", pose="idle", **k): return dict(id=id, x=x, emotion=emotion, pose=pose, **k)
def chap(t, n): sh("title", None, text=t, sub=n, hold=1.6)

# ── 인트로 · 질문 (첫 장면은 세트·인물·글자가 0프레임부터 보이는 world 샷)
sh("wide", [0, 1], set="street", shop="PC방", time="night", tag="2025년 11월 19일",
   chars=[ch("m1", 760, "thinking", "think", beats=[{"at": "운명을", "pose": "point", "emotion": "excited"}])],
   props=[{"icon": "laptop", "x": 1450, "y": 760, "s": 0.7, "at": "+0"}],
   labels=[lab("아이온2", "+0", "gold", x=1350, y=240, size=110), lab("엔씨가 운명을 건 게임", "운명을", "cream", x=1350, y=400, size=75)])
sh("counter", [2, 3], value={"from": 224500, "to": 191700, "suffix": "원", "at": "+0.3", "color": "red"}, caption="출시일 종가 (네이버 증권)", icon="chart_down",
   compare={"text": "하루 -14.6% (계산)", "icon": "warning", "at": "종가는"})
sh("icon", [4, 5], icons=[{"name": "laptop", "top": "아이온2", "text": "3,386억", "label": "올해 9월까지 회계상 매출 (DART 계산)", "at": "+0.2"},
   {"name": "chart_up", "label": "1~9월 영업이익 4,068억 · 30배+ (DART)", "at": "영업이익은"}])
sh("chart", [6, 8], board="chalk", chart={"type": "bar", "values": [191700, 343500, 186500], "labels": ["출시일", "6월 장중 고점", "12월 11일"], "suffix": "원", "title": "엔씨 주가 (네이버 증권)", "show_values": True, "highlight": 2, "at": "+0.3"},
   labels=[lab("출시일보다 낮다", "나오던", "red")])
sh("closeup", 9, who="m1", side="right", set="home", time="night", emotion="shocked", pose="facepalm",
   bubble={"who": "m1", "text": "이익 30배, 주가는 제자리?", "at": "숫자만", "thought": True})
sh("list", [10, 11], number=1, text="출시일 → 1998년 → 인수 → 젠슨 황", who="m1", emotion="confident", badge="red")
sh("icon", 12, icons=[{"name": "target", "label": "지금 주가에 걸린 변수", "at": "+0.2"}, {"name": "chart_up", "label": "숫자로 정리", "at": "숫자로"}])

# ── 1장 · 운명을 건 게임
chap("운명을 건 게임", "1장")
sh("table", [13, 14], items=[{"type": "newspaper", "title": "18편 엔씨 (지난 편)", "text": "짧게 되짚기", "at": "+0.2", "ring_at": "짧게만"}])
sh("wide", [15, 16], set="office", era="old", wall="blue", time="day", tag="1997년",
   chars=[ch("kim", 960, "confident", "present", enter="left")],
   lower_third={"name": "김택진", "sub": "창업자 · 공동대표이사 (DART)", "at": "김택진"},
   labels=[lab("1998 리니지 · 2017 리니지M (DART)", "리니지M으로", "gold", x=960, y=230, size=80)])
sh("chart", [17, 19], board="white", chart={"type": "bar", "values": [25718, -1092], "labels": ["2022년 매출", "2024년 영업손익"], "suffix": "억", "title": "엔씨 연결 (DART)", "show_values": True, "highlight": 1, "at": "+0.3"},
   labels=[lab("상장 뒤 첫 연간 영업손실 (보도)", "처음으로", "red")])
sh("closeup", 20, who="kim", side="left", set="office", time="night", emotion="worried", pose="stressed",
   labels=[lab("흔들린 리니지 회사", "흔들린", "red", x=1350, y=860, size=100)])
sh("table", [21, 23], hand="kim", items=[{"type": "letter", "title": "회사 연혁 (DART)", "text": "2008년 11월 아이온 출시", "at": "+0.2", "ring_at": "아이온입니다"}])
sh("icon", 24, icons=[{"name": "gift", "label": "그 이름을 이은 새 게임: 아이온2", "at": "+0.2"}])
sh("table", [25, 27], items=[{"type": "receipt", "title": "2025년 3분기 (DART)", "rows": [["매출", "3,600억 -10.4%"], ["영업손익", "-75억"]], "text": "적자", "at": "+0.2", "ring_at": "영업손익은"}])
sh("counter", [28, 29], value={"from": 0, "to": 3474, "suffix": "억 원", "at": "+0.3", "color": "green"}, caption="3분기 순이익 (DART)", icon="house",
   compare={"text": "건물 매각 일회성 이익 (DART)", "icon": "warning", "at": "건물을"})
sh("closeup", 30, who="m1", side="left", set="home", time="dusk", emotion="worried", pose="think",
   labels=[lab("본업은 다시 적자", "본업만", "red", x=1350, y=860, size=110)])
sh("counter", [31, 32], value={"from": 0, "to": 242000, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="출시 일주일 전 11월 12일 종가 (네이버 증권)", icon="calendar")
sh("table", [33, 34], items=[{"type": "newspaper", "title": "증권가 컨센서스 (보도)", "text": "이듬해 아이온2 매출 3,000억~4,000억", "at": "+0.2", "stamp": {"text": "명운", "at": "명운이"}}])
sh("closeup", [35, 36], who="m1", side="right", set="home", time="night", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "기다린 게임, 왜 떨어졌나?", "at": "기다린", "thought": True})

# ── 2장 · 출시일의 마이너스 14.6%
chap("출시일의 마이너스 14.6%", "2장")
sh("skyline", [37, 38], time="night", tag="2025년 11월 19일 0시 · 한국·대만", labels=[lab("동시 출시", "동시에", "gold", size=130), lab("로그인 약 2시간 장애 (보도)", "로그인이", "red", y=420)])
sh("wide", [39, 40], set="board", time="day",
   chars=[ch("dev", 760, "nervous", "present"), ch("emp", 1250, "worried", "idle")],
   lower_third={"name": "개발진", "sub": "긴급 방송 (보도)", "at": "개발진은"},
   labels=[lab("보상 아이템 4종 판매 중단 (보도)", "4종은", "red", x=960, y=230, size=80)],
   stamp={"text": "사과", "at": "사과했다고", "color": "red"})
sh("table", [41, 42], items=[{"type": "receipt", "title": "첫날 보상 (보도)", "rows": [["강화 주문서", "100장"], ["영혼의 서", "50장"], ["소모품 값", "절반"]], "text": "전원 지급", "at": "+0.2", "ring_at": "절반으로"}])
sh("closeup", [43, 44], who="dev", side="left", set="office", time="day", emotion="embarrassed", pose="shrug",
   labels=[lab("값 내리고 선물 돌리고", "선물을", "cream", x=1350, y=860, size=95)])
sh("title", 45, text="첫 번째 '혹'")
sh("chart", [46, 47], board="chalk", chart={"type": "bar", "values": [224500, 191700], "labels": ["11월 18일", "11월 19일 출시일"], "suffix": "원", "title": "엔씨 종가 (네이버 증권)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"},
   labels=[lab("-14.6% (계산)", "14.6%", "red")])
sh("icon", 48, icons=[{"name": "warning", "label": "공매도 과열 종목 지정 (거래소 공시)", "at": "+0.2"}])
sh("versus", [49, 50], colors=["#FFF3D6", "#F6C7B6"], left={"who": "an1", "title": "기대가 먼저 반영 (보도)", "emotion": "calm", "pose": "explain", "at": "+0.3"},
   right={"who": "cust", "title": "이용자의 부정적 시선 (보도)", "emotion": "angry", "pose": "arms_crossed", "at": "부정적인"})
sh("walk", [51, 52], set="street", time="night", chars=[ch("dev", 0, "tired", "idle")],
   labels=[lab("7일간 사과 방송 3번 (보도)", "사과", "red", x=1350, y=260, size=90)])
sh("table", [53, 54], items=[{"type": "newspaper", "title": "출시 첫 주 (보도)", "text": "게임 속 돈 불리기 허점 · 버그", "at": "+0.2"},
   {"type": "letter", "title": "회사 발표 (보도)", "text": "약 80개 계정 영구 정지 예상", "at": "80개"}])
sh("table", [55, 57], items=[{"type": "newspaper", "title": "11월 24일 보도", "text": "자사주 교환사채 2,000억 추진?", "at": "+0.2"},
   {"type": "letter", "title": "같은 날 해명 공시 (DART)", "text": "추진하지 않습니다", "at": "추진하지", "stamp": {"text": "부인", "at": "추진하지"}}])
sh("closeup", 58, who="m1", side="right", set="home", time="day", emotion="thinking", pose="point",
   labels=[lab("게임 안 숫자는 달랐다", "달랐습니다", "gold", x=600, y=860, size=100)])
sh("title", 59, text="두 번째 '혹'")
sh("chart", [60, 61], board="white", chart={"type": "bar", "values": [20, 16], "labels": ["한국", "대만"], "suffix": "만 명", "title": "출시 2주 뒤 동시접속자 (보도)", "show_values": True, "highlight": 0, "at": "+0.3"},
   labels=[lab("한국 20만 육박 (보도)", "육박했다고", "green")])
sh("icon", [62, 63], icons=[{"name": "coins", "text": "25억", "label": "한국·대만 하루 매출 안팎 (보도)", "at": "+0.2"}, {"name": "gift", "label": "멤버십 · 배틀패스 · 꾸미기 (보도)", "at": "과금은"}])
sh("counter", [64, 66], value={"from": 191700, "to": 213500, "suffix": "원", "at": "+0.3", "color": "green"}, caption="11월 26일 종가 (네이버 증권)", icon="chart_up",
   compare={"text": "잃은 3만 2,800원의 3분의 2쯤 회복 (계산)", "icon": "hourglass", "at": "출시일에"})
sh("closeup", [67, 68], who="m1", side="left", set="home", time="dusk", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "장부의 첫 성적은?", "at": "장부에", "thought": True})

# ── 3장 · 43일짜리 성적표
chap("43일짜리 성적표", "3장")
sh("table", [69, 71], items=[{"type": "receipt", "title": "2025년 4분기 (DART)", "rows": [["매출", "4,042억 +12.3%"], ["영업이익", "32억"]], "text": "흑자 전환", "at": "+0.2", "ring_at": "32억"}])
sh("counter", [72, 73], value={"from": 0, "to": 0.8, "suffix": "%", "at": "+0.3", "color": "red"}, caption="4분기 영업이익률 32억 ÷ 4,042억 (계산)", icon="chart_down",
   compare={"text": "순이익 -15억 (DART)", "icon": "warning", "at": "순이익은"})
sh("chart", [74, 76], board="chalk", chart={"type": "bar", "values": [-1092, 161], "labels": ["2024년", "2025년"], "suffix": "억", "title": "연간 영업손익 (DART)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"},
   labels=[lab("2025년 매출 1조 5,069억 (DART)", "한", "cream"), lab("영업비용 감소 (DART)", "영업비용이", "gold", y=420)])
sh("title", 77, text="세 번째 '혹'")
sh("counter", [78, 80], value={"from": 0, "to": 774, "suffix": "억 원", "at": "+0.3", "color": "gold"}, caption="아이온2 2025년 매출 · 43일 (DART)", icon="laptop",
   compare={"text": "하루 약 18억 원꼴 (계산)", "icon": "coins", "at": "하루에"})
sh("table", [81, 82], items=[{"type": "letter", "title": "잠정실적 공시 (DART)", "text": "출시일~2월 9일 결제액 약 1,623억", "at": "+0.2", "ring_at": "결제액이"},
   {"type": "newspaper", "title": "단서 (DART)", "text": "결제액 기준 · 회계상 매출과 다를 수 있음", "at": "다만"}])
sh("icon", [83, 85], icons=[{"name": "coins", "text": "1,150원", "label": "주당 배당 (DART)", "at": "+0.2"}, {"name": "moneybag", "text": "223억", "label": "배당금 총액 (DART)", "at": "총액은"}, {"name": "book", "text": "30%", "label": "일회성 이익 뺀 순이익 대비 (DART)", "at": "30%라고"}])
sh("closeup", [86, 87], who="kim", side="right", set="office", time="day", emotion="calm", pose="explain",
   labels=[lab("적자 탈출, 그러나 아직", "일렀습니다", "cream", x=600, y=860, size=95)])
sh("walk", 88, set="street", time="dusk", chars=[ch("kim", 0, "confident", "idle")],
   labels=[lab("다음 날, 또 하나의 카드", "카드를", "gold", x=1350, y=260, size=95)])
sh("closeup", [89, 90], who="m1", side="left", set="home", time="night", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "다음 카드도 새 게임?", "at": "새", "thought": True})

# ── 4장 · 1998년이 돌아왔다
chap("1998년이 돌아왔다", "4장")
sh("skyline", [91, 92], time="day", tag="2026년 2월 11일", labels=[lab("리니지 클래식 정식 출시 (DART)", "리니지", "gold", size=100)])
sh("versus", [93, 94], colors=["#E6E6E6", "#D8F0D8"], left={"who": "cust", "title": "1998년 리니지", "emotion": "smile", "pose": "hold", "at": "+0.3"},
   right={"who": "emp", "title": "2026년 리니지 클래식", "emotion": "excited", "pose": "celebrate", "at": "돌아온"})
sh("title", 95, text="네 번째 '혹'")
sh("chart", [96, 98], board="white", chart={"type": "bar", "values": [1924, 1623], "labels": ["리니지 클래식 90일", "아이온2 83일"], "suffix": "억", "title": "결제액 (DART)", "show_values": True, "highlight": 0, "at": "+0.3"},
   labels=[lab("28년 된 게임이 더 빨리", "28년", "gold")])
sh("table", [99, 101], items=[{"type": "receipt", "title": "2026년 1분기 (DART)", "rows": [["매출", "5,574억 +54.7%"], ["영업이익", "1,133억"]], "text": "1년 전 52억의 20배+", "at": "+0.2", "ring_at": "20배를"}])
sh("chart", [102, 105], board="chalk", chart={"type": "bar", "values": [1368, 1128, 998], "labels": ["아이온2", "리니지M", "PC 리니지"], "suffix": "억", "title": "1분기 품목별 매출 (DART)", "show_values": True, "highlight": 0, "at": "+0.3"},
   labels=[lab("아이온2 25% · 1위 (DART)", "25%로", "green")])
sh("closeup", 106, who="m1", side="right", set="home", time="day", emotion="smile", pose="point",
   labels=[lab("PC 리니지 998억 (DART)", "998억", "cream", x=600, y=860, size=95)])
sh("table", [107, 109], items=[{"type": "contract", "title": "2026년 3월 26일 주총 (DART)", "text": "사명 변경: 엔씨소프트 → 엔씨 · 본점 성남", "at": "+0.2", "stamp": {"text": "가결", "at": "통과됐습니다"}}])
sh("icon", [110, 111], icons=[{"name": "heart", "text": "4,708명", "label": "회사·자회사 직원 (DART)", "at": "+0.2"}, {"name": "gift", "text": "8만 576주", "label": "자사주 약 192억 원어치 (DART)", "at": "모두"}])
sh("counter", [112, 114], value={"from": 191700, "to": 266500, "suffix": "원", "at": "+0.3", "color": "green"}, caption="4월 16일 종가 (네이버 증권)", icon="chart_up",
   compare={"text": "출시일보다 39% 높다 (계산)", "icon": "trophy", "at": "출시일보다"})
sh("closeup", [115, 116], who="m1", side="left", set="home", time="dusk", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "가장 큰돈은 어디로?", "at": "큰돈을", "thought": True})

# ── 5장 · 남의 게임을 사는 베팅
chap("남의 게임을 사는 베팅", "5장")
sh("closeup", 117, who="park", side="right", set="office", time="day", emotion="confident", pose="present",
   lower_third={"name": "박병무", "sub": "공동대표이사 (DART)", "at": "+0.2"},
   labels=[lab("답은 남의 회사", "남의", "gold", x=600, y=860, size=110)])
sh("map", [118, 119], places=[{"name": "싱가포르 인디고 그룹", "x": 1250, "y": 720}, {"name": "베트남 리후후", "x": 1150, "y": 520}], vehicle="plane", at="+0.3",
   labels=[lab("2025.12.19 · 지분 67% · 1,534억 (DART)", "67%를", "cream")])
sh("versus", [120, 121], colors=["#FFF3D6", "#D8E8F6"], left={"who": "cust", "title": "모바일 캐주얼: 짧게 가볍게", "emotion": "happy", "pose": "hold", "at": "+0.3"},
   right={"who": "m1", "title": "리니지: 오래 붙잡고", "emotion": "tired", "pose": "think", "at": "리니지처럼"})
sh("table", [122, 124], hand="park", items=[{"type": "contract", "title": "2026년 3월 10일 (DART)", "text": "독일 저스트플레이 지분 70% · 3,016억 원", "at": "+0.2", "stamp": {"text": "인수", "at": "3,016억"}}])
sh("counter", 125, value={"from": 0, "to": 4550, "suffix": "억 원", "at": "+0.3", "color": "gold"}, caption="1,534억 + 3,016억 (DART 계산)", icon="moneybag")
sh("title", 126, text="다섯 번째 '혹'")
sh("table", [127, 128], items=[{"type": "newspaper", "title": "18편 (지난 편)", "text": "인수 합계 7,741억 원", "at": "+0.2", "stamp": {"text": "정정", "at": "확인해"}},
   {"type": "receipt", "title": "다시 본 공시 (DART)", "rows": [["인디고", "1,534억"], ["저스트플레이", "3,016억"], ["베로플레이 출자", "3,190억"]], "text": "중복 포함", "at": "베로플레이라는"}])
sh("versus", [129, 130], colors=["#D8E8F6", "#F6C7B6"], left={"who": "park", "title": "베로플레이 = 엔씨 100% 자회사", "emotion": "calm", "pose": "explain", "at": "+0.3"},
   right={"who": "emp", "title": "그 돈으로 저스트플레이 인수", "emotion": "shocked", "pose": "point", "at": "같은"},
   stamp={"text": "두 번 셈", "at": "두", "color": "red"})
sh("closeup", [131, 132], who="m1", side="left", set="home", time="day", emotion="embarrassed", pose="explain",
   labels=[lab("바로잡습니다: 4,550억 (DART)", "바로잡습니다", "gold", x=1350, y=860, size=90)])
sh("table", [133, 135], items=[{"type": "receipt", "title": "2026년 2분기 (DART)", "rows": [["매출", "7,705억 +101.5%"], ["영업이익", "1,739억"]], "text": "1년 전 151억의 11배+", "at": "+0.2", "ring_at": "11배를"}])
sh("counter", [136, 137], value={"from": 0, "to": 1697, "suffix": "억 원", "at": "+0.3", "color": "green"}, caption="2분기 모바일 캐주얼 매출 (DART 계산)", icon="phone",
   compare={"text": "전체의 22% · 1년 전엔 없던 사업", "icon": "chart_up", "at": "전체"})
sh("chart", [138, 140], board="white", chart={"type": "bar", "values": [1368, 719], "labels": ["1분기", "2분기"], "suffix": "억", "title": "아이온2 매출 (DART · 계산)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"},
   labels=[lab("PC 리니지는 2,047억으로 (계산)", "PC", "cream"), lab("거의 절반", "절반으로", "red", y=420)])
sh("closeup", 141, who="park", side="right", set="office", time="day", emotion="smug", pose="hips",
   bubble={"who": "park", "text": "2조 5,000억 상단 넘을 것 (보도)", "at": "상당히"})
sh("table", [142, 144], items=[{"type": "contract", "title": "금전대여 결정 2026.8.11 (DART)", "text": "아레나넷에 최대 1,207억 · 길드워3 개발", "at": "+0.2", "ring_at": "길드워3"},
   {"type": "receipt", "title": "아레나넷 2025년 (DART)", "rows": [["순손실", "564억"]], "text": "적자 자회사", "at": "아레나넷은"}])
sh("closeup", [145, 147], who="m1", side="left", set="home", time="night", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "최고점은 실적 날이 아니다?", "at": "최고점은", "thought": True})

# ── 6장 · 젠슨 황이 다녀간 PC방
chap("젠슨 황이 다녀간 PC방", "6장")
sh("counter", [148, 150], value={"from": 295500, "to": 338000, "suffix": "원", "at": "+0.3", "color": "green"}, caption="6월 2일 종가 +14.4% (네이버 증권)", icon="chart_up",
   compare={"text": "장중 34만 3,500원 = 52주 최고 (네이버)", "icon": "trophy", "at": "장중에는"})
sh("icon", [151, 152], icons=[{"name": "calendar", "top": "종가 30만 원선", "text": "약 3년 만", "label": "2023년 6월 이후 (보도)", "at": "+0.2"}, {"name": "warning", "label": "이유는 실적이 아니었다", "at": "이유는"}])
sh("wide", [153, 154], set="office", era="modern", wall="teal", time="day", tag="2026년 6월 · 서울",
   chars=[ch("jensen", 760, "smile", "wave", enter="left"), ch("kim", 1250, "excited", "present")],
   lower_third={"name": "젠슨 황", "sub": "엔비디아 CEO (보도)", "at": "젠슨"},
   labels=[lab("회동 예정 소식 (보도)", "예정이라는", "gold", x=960, y=230, size=90), lab("엔씨에이아이 · 인공지능 기대 (보도)", "엔씨에이아이를", "cream", x=960, y=380, size=70)])
sh("title", 155, text="여섯 번째 '혹'")
sh("chart", [156, 158], board="chalk", chart={"type": "bar", "values": [295500, 338000, 289500], "labels": ["6월 1일", "6월 2일", "6월 4일"], "suffix": "원", "title": "엔씨 종가 (네이버 증권)", "show_values": True, "highlight": 2, "at": "+0.3"},
   labels=[lab("+14.4% → -14.3%", "고스란히", "red")])
sh("closeup", 159, who="an1", side="right", set="office", time="day", emotion="calm", pose="explain",
   labels=[lab("단기 급등 부담·차익 실현 (보도)", "단기", "cream", x=600, y=860, size=80)])
sh("wide", [160, 161], set="street", shop="PC방", time="night", tag="2026년 6월 7일 · 서울 강남",
   chars=[ch("jensen", 640, "happy", "wave"), ch("kim", 1000, "smile", "present"), ch("cust", 1360, "excited", "celebrate")],
   labels=[lab("아이온2 라이브 행사 깜짝 방문 (보도)", "깜짝", "gold", x=960, y=230, size=80)])
sh("closeup", [162, 163], who="kim", side="left", set="office", time="day", emotion="confident", pose="explain",
   bubble={"who": "kim", "text": "신작·AI 협력 이어 간다 (보도)", "at": "+0.4"},
   labels=[lab("구체적 계약은 미공개", "구체적인", "red", x=1350, y=860, size=85)])
sh("counter", 164, value={"from": 0, "to": 267000, "suffix": "원", "at": "+0.3"}, caption="다음 거래일 6월 8일 종가 (네이버 증권)", icon="calendar")
sh("map", [165, 167], places=[{"name": "한국 엔씨", "x": 1400, "y": 560}, {"name": "중국 텐센트", "x": 760, "y": 520}], vehicle="plane", at="+0.3",
   labels=[lab("6월 24일 리니지2M 중국 출시 · 앱스토어 1위 (보도)", "리니지2M이", "cream")])
sh("walk", [168, 170], set="street", time="dusk", chars=[ch("emp", 0, "sad", "idle")],
   labels=[lab("9월 16일 20만 1,500원 (네이버)", "20만", "red", x=1350, y=260, size=85), lab("6월 고점 대비 -40%+ (계산)", "40%", "cream", x=1350, y=400, size=80)])
sh("closeup", [171, 172], who="m1", side="right", set="home", time="night", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "그 사이 아이온2는?", "at": "그", "thought": True})

# ── 7장 · 세계로 간 아이온2
chap("세계로 간 아이온2", "7장")
sh("map", [173, 175], places=[{"name": "한국·대만", "x": 1400, "y": 560}, {"name": "북미·유럽", "x": 520, "y": 480}], vehicle="ship", at="+0.3",
   labels=[lab("9월 30일 앞서 해 보기 (DART)", "앞서", "gold"), lab("10월 5일 글로벌 정식 (보도)", "글로벌", "cream", y=420)])
sh("counter", [176, 178], value={"from": 0, "to": 1103, "suffix": "억 원", "at": "+0.3", "color": "green"}, caption="해외 42일 결제액 · 파운더스팩 포함 (DART)", icon="coins",
   compare={"text": "최고 동시접속 41만 명 (보도)", "icon": "heart", "at": "+0.4"})
sh("chart", [179, 180], board="white", chart={"type": "bar", "values": [214000, 230500, 244500], "labels": ["9월 30일", "10월 1일", "10월 2일"], "suffix": "원", "title": "엔씨 종가 (네이버 증권)", "show_values": True, "highlight": 2, "trend": "up", "at": "+0.3"})
sh("table", [181, 185], items=[{"type": "receipt", "title": "2026년 3분기 (DART)", "rows": [["매출", "6,865억 (전분기 -10.9%)"], ["영업이익", "1,196억 (-31.2%)"], ["순이익", "200억 (-84.8%)"]], "text": "1년 전보다 +90.7%", "at": "+0.2", "ring_at": "31.2%"}])
sh("closeup", 186, who="an1", side="left", set="office", time="day", emotion="thinking", pose="explain",
   labels=[lab("환율 · 외화 손익 감소 (보도)", "환율", "cream", x=1350, y=860, size=85)])
sh("title", 187, text="일곱 번째 '혹'")
sh("chart", [188, 190], board="chalk", chart={"type": "bar", "values": [1368, 719, 526], "labels": ["1분기", "2분기", "3분기"], "suffix": "억", "title": "아이온2 분기 매출 (DART · 계산)", "show_values": True, "highlight": 2, "trend": "down", "at": "+0.3"},
   labels=[lab("1분기의 38% (계산)", "38%", "red")])
sh("icon", [191, 193], icons=[{"name": "calendar", "top": "해외 매출", "text": "4분기", "label": "본격 반영 (보도)", "at": "+0.2"},
   {"name": "trophy", "text": "1,587억", "label": "리니지 클래식 3분기 (보도)", "at": "리니지"}, {"name": "chart_up", "text": "4,278억", "label": "8개월 누적 (보도)", "at": "누적으로는"}])
sh("versus", [194, 195], colors=["#D8F0D8", "#D8E8F6"], left={"who": "cust", "title": "모바일 캐주얼 1,719억 · 25%", "emotion": "happy", "pose": "hold", "at": "+0.3"},
   right={"who": "emp", "title": "해외 비중 54% (보도)", "emotion": "excited", "pose": "point", "at": "해외"})
sh("counter", 196, value={"from": 0, "to": 20144, "suffix": "억 원", "at": "+0.3", "color": "green"}, caption="1~9월 누적 매출 +82.7% (DART)", icon="moneybag")
sh("walk", [197, 198], set="street", time="night", chars=[ch("kim", 0, "worried", "idle")],
   labels=[lab("11월 12일 -9.9% · 18만 8,700원", "9.9%", "red", x=1350, y=260, size=80), lab("11월 23일 장중 16만 5,000원 = 52주 최저", "52주", "cream", x=1350, y=400, size=70)])
sh("closeup", [199, 200], who="m1", side="left", set="home", time="dusk", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "무엇을 약속했나?", "at": "약속했을까요", "thought": True})

# ── 8장 · 3조 3,000억 원의 약속
chap("3조 3,000억 원의 약속", "8장")
sh("table", [201, 204], hand="park", items=[{"type": "letter", "title": "2026년 매출 목표 정정 (DART)", "text": "2조 원 이상 → 2조 8,000억 원", "at": "+0.2", "stamp": {"text": "상향", "at": "올렸다고"}},
   {"type": "receipt", "title": "부문별 (DART)", "rows": [["핵심 게임", "2조 2,500억"], ["모바일 캐주얼", "5,500억"]], "text": "2조 8,000억", "at": "핵심"}])
sh("counter", [205, 207], value={"from": 28000, "to": 33000, "suffix": "억 원", "at": "+0.3", "color": "gold"}, caption="2027년 매출 목표 중위값 (DART)", icon="target",
   compare={"text": "범위 3조 2,000억~3조 4,000억 · 올해 목표보다 +17.9% (계산)", "icon": "chart_up", "at": "올해"})
sh("title", 208, text="여덟 번째 '혹'")
sh("chart", [209, 211], board="white", chart={"type": "bar", "values": [7705, 7856], "labels": ["2분기 (최대)", "4분기 필요"], "suffix": "억", "title": "분기 매출 (DART · 계산)", "show_values": True, "highlight": 1, "at": "+0.3"},
   labels=[lab("2조 8,000억 - 1~9월 2조 144억 (계산)", "채우려면", "gold")])
sh("icon", [212, 214], icons=[{"name": "gift", "text": "10종", "label": "2027년 글로벌 신작 (보도)", "at": "+0.2"},
   {"name": "laptop", "label": "신더시티 · 아스트라 에 오라티오 (보도)", "at": "신더시티"}, {"name": "phone", "label": "아이온 모바일 · 리니지M 중국 (보도)", "at": "모바일"}])
sh("table", [215, 218], items=[{"type": "contract", "title": "정정 공시 2026.12.4 (DART)", "text": "텐센트 중국 계약 1,374억 · 리니지M·리니지2M·블소2", "at": "+0.2", "ring_at": "1,374억"},
   {"type": "letter", "title": "미출시 결정 (DART)", "text": "트릭스터M · 호연", "at": "트릭스터M과", "stamp": {"text": "제외", "at": "나가지"}}])
sh("icon", [219, 221], icons=[{"name": "calendar", "top": "계약 종료", "text": "2030.1.5", "label": "출시일 + 3년 (DART)", "at": "+0.2"},
   {"name": "calendar", "top": "리니지M 중국", "text": "27년 1월 초", "label": "전망 (보도) · 공식 발표 아님", "at": "계약"}])
sh("map", [222, 223], places=[{"name": "한국", "x": 1250, "y": 560}, {"name": "대만", "x": 1100, "y": 780}, {"name": "일본", "x": 1500, "y": 520}], vehicle="plane", at="+0.3",
   labels=[lab("12월 5일 리니지 클래식 일본 정식 (보도)", "일본에서도", "cream")])

# ── 9장 · 지금 주가에 걸린 변수
chap("지금 주가에 걸린 변수", "9장")
sh("closeup", 224, who="m1", side="left", set="home", time="day", emotion="confident", pose="point",
   labels=[lab("지금 주가에 걸린 변수", "변수입니다", "gold", x=1350, y=860, size=95)])
sh("counter", [225, 226], value={"from": 0, "to": 186500, "suffix": "원", "at": "+0.3"}, caption="2026년 12월 11일 종가 (네이버 증권)", icon="calendar",
   compare={"text": "출시일 19만 1,700원보다 -2.7% (계산)", "icon": "hourglass", "at": "아이온2가"})
sh("icon", [227, 229], icons=[{"name": "chart_down", "text": "-45.7%", "label": "6월 장중 고점 대비 (계산)", "at": "+0.2"},
   {"name": "moneybag", "text": "4조 180억", "label": "시가총액 (네이버 증권)", "at": "시가총액은"}, {"name": "chart_up", "text": "16.5만~34.35만", "label": "52주 범위 원 (네이버 증권)", "at": "52주"}])
sh("title", 230, text="아홉 번째 '혹'")
sh("versus", [231, 232], colors=["#D8F0D8", "#F6C7B6"], left={"who": "park", "title": "1~9월 영업이익 4,068억 = 작년의 25배 (계산)", "emotion": "excited", "pose": "celebrate", "at": "+0.3"},
   right={"who": "m1", "title": "주가는 출시일보다 낮다", "emotion": "shocked", "pose": "facepalm", "at": "그런데"})
sh("list", [233, 234], number=1, text="4분기 실적", who="m1", emotion="thinking", badge="gold")
sh("table", [235, 236], items=[{"type": "letter", "title": "지난해 일정 (DART)", "text": "1월 16일 예고 → 2월 10일 실적 공시", "at": "+0.2"},
   {"type": "receipt", "title": "목표대로라면 (계산)", "rows": [["4분기 매출", "약 7,856억"]], "text": "분기 최대 넘어야", "at": "목표대로라면"}])
sh("list", 237, number=2, text="아이온2", who="m1", emotion="worried", badge="sky")
sh("chart", [238, 240], board="chalk", chart={"type": "bar", "values": [2613, 3000, 4000], "labels": ["올해 1~9월 실제", "기대 하단", "기대 상단"], "suffix": "억", "title": "아이온2 매출: 실제(DART) vs 출시 전 기대(보도)", "show_values": True, "highlight": 0, "at": "+0.3"},
   labels=[lab("3분기 526억 (DART 계산)", "526억", "red")])
sh("list", 241, number=3, text="내년 3조 3,000억", who="m1", emotion="confident", badge="red")
sh("icon", [242, 244], icons=[{"name": "target", "text": "3.3조", "label": "2027년 매출 목표 (DART)", "at": "+0.2"},
   {"name": "phone", "label": "리니지M 중국 · 신작 10종", "at": "리니지M"}, {"name": "warning", "label": "중국 출시일은 아직 전망", "at": "아직"}])
sh("title", 245, text="체크할 숫자 3")
sh("counter", 246, value={"from": 0, "to": 7856, "suffix": "억 원", "at": "+0.3", "color": "gold"}, caption="① 4분기 매출 목표 역산 (계산)", icon="target")
sh("chart", 247, board="white", chart={"type": "bar", "values": [1368, 719, 526], "labels": ["1분기", "2분기", "3분기"], "suffix": "억", "title": "② 아이온2 분기 매출 → 4분기는? (DART 계산)", "show_values": True, "highlight": 2, "at": "+0.3"})
sh("table", 248, items=[{"type": "letter", "title": "③ 2027년 전망 공시 (DART)", "text": "매출 3조 3,000억 원 (중위값)", "at": "+0.2", "ring_at": "3조"}])
sh("map", [249, 250], places=[{"name": "2025.11.19 출시일 19만 1,700원", "x": 520, "y": 600}, {"name": "2026.12.11 18만 6,500원", "x": 1350, "y": 560}], vehicle="car", at="+0.3")
sh("closeup", 251, who="m1", side="left", set="home", time="dusk", emotion="calm", pose="explain",
   stamp={"text": "내년이 숙제", "at": "숙제는", "color": "red"})
sh("wide", [252, 255], set="office", era="modern", wall="cream", time="day",
   chars=[ch("cust", 600, "smile", "wave"), ch("m1", 960, "happy", "wave"), ch("emp", 1320, "smile", "celebrate")],
   labels=[lab("구독 · 좋아요", "구독과", "lime", x=960, y=230, size=130), lab("출처는 설명란", "출처는", "cream", x=960, y=420)],
   polaroid={"at": "출처는", "who": "cust", "caption": "그 게임이 나온 날로부터 1년"})

# 빈 화면 방지(2026-11-20 검수): 그래픽 장면의 첫 요소는 장면 시작 직후에 나오게 하고, 나머지만 대사 낱말에 맞춘다
for d in X:
    k = d.get("kind")
    if k == "icon" and d.get("icons"): d["icons"][0]["at"] = "+0.2"
    if k == "table" and d.get("items"): d["items"][0]["at"] = "+0.2"
    if k == "chart" and d.get("chart"): d["chart"]["at"] = "+0.3"
    if k == "counter" and d.get("value"): d["value"]["at"] = "+0.3"

story = {"title": "엔씨_아이온2그뒤_v2", "mood": "dramatic", "pattern": 4,
  "pattern_info": {"name": "엔씨", "question": "아이온2 그 뒤, 엔씨 주가는 왜 제자리일까?"},
  "cast": {
    "kim": {"skin": "light", "outfit": "suit", "color": "#2F3540", "shirt": "#F2F2F2", "tie": "#003569", "hair": "short", "hair_col": "#2A2420", "glasses": True},
    "park": {"skin": "fair", "outfit": "suit", "color": "#3A4A5A", "shirt": "#F2F2F2", "tie": "#8C2F2F", "hair": "slick", "hair_col": "#5A5048", "glasses": True},
    "jensen": {"skin": "olive", "outfit": "suit", "color": "#3B4660", "shirt": "#F2F2F2", "tie": "none", "hair": "short", "hair_col": "#2A2420"},
    "dev": {"skin": "light", "outfit": "hoodie", "color": "#003569", "hair": "short", "hair_col": "#2A2420"},
    "an1": {"skin": "fair", "outfit": "suit", "color": "#5A4A3A", "shirt": "#E8E8E8", "tie": "#C8A040", "hair": "bun", "hair_col": "#2A2420", "glasses": True},
    "m1": {"skin": "fair", "outfit": "hoodie", "color": "#5E8C6A", "hair": "curly", "hair_col": "#3A2C22"},
    "cust": {"skin": "fair", "outfit": "hoodie", "color": "#E39A3B", "hair": "long", "hair_col": "#2A2420"},
    "emp": {"skin": "light", "outfit": "sweater", "color": "#2E7D4F", "hair": "short", "hair_col": "#3A2C22"}},
  "shots": X}
for d in X:
    if d.get("kind") == "walk":
        for c in d.get("chars", []): c.pop("x", None)
json.dump(story, open(os.path.join(P, "story.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(X), "shots")
