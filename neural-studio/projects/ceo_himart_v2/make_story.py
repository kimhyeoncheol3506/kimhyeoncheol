#!/usr/bin/env python3
"""롯데하이마트 v2 스토리보드 (CEO 시리즈 34편 · 패턴4 '몰락의 전말' 20~25분형).
구조: 출발(대우의 유통회사) → 전성기('하이마트로 가요', 1위, 상장) → 결정적 사건(엘비오·유진 인수·경영권 분쟁·검찰 수사)
→ 롯데 인수 → 숫자 붕괴(온라인·제조사 직영·영업권 손상·점포 축소) → 지금(2026년 적자, 새 대표, 주가 5,120원).
앞 1/3 흑백 → 뒤로 갈수록 컬러는 vpattern.py skin 이 입힌다.
실존 인물(선종구·유경선·김종윤 등)은 닮게 그리지 않는 일반 퍼펫 + 이름표만. 로고·제품 사진·광고 장면 재현 없음."""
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
   chars=[ch("m1", 760, "thinking", "think", beats=[{"at": "주가가", "pose": "point", "emotion": "shocked"}])],
   props=[{"icon": "phone", "x": 1450, "y": 760, "s": 0.8, "at": "+0"}],
   labels=[lab("하이마트로 가요 ♪", "+0", "gold", x=1350, y=240, size=90), lab("주가는 왜 5,000원대?", "5,000원대까지", "red", x=1350, y=400, size=80)])
sh("crowd", [2, 3], count=24, emotion="happy", set="street", tag="혼수 시즌",
   labels=[lab("혼수 가전은 여기서", "+0.3", "gold", size=100)])
sh("icon", 4, icons=[{"name": "house", "label": "하이마트", "at": "+0.2"}])
sh("chart", 5, board="white", chart={"type": "bar", "values": [40, 60], "labels": ["하이마트", "나머지"], "suffix": "%+", "title": "2012년 인수 당시 점유율 40% 이상 (보도)", "show_values": False, "highlight": 0, "trend": "up", "at": "+0.3"})
sh("counter", 6, value={"from": 0, "to": 95000, "suffix": "원", "at": "+0.3", "color": "green"}, caption="2011년 11월 최고가 (네이버 증권)", icon="chart_up")
sh("closeup", 7, who="m1", side="left", set="home", time="night", emotion="shocked", pose="facepalm",
   labels=[lab("지금 5,120원", "5,120원입니다", "red", x=1350, y=860, size=110)])
sh("versus", 8, colors=["#D8F0D8", "#F6C7B6"], left={"who": "lotte", "title": "매출 4조 원대", "emotion": "confident", "pose": "hips", "at": "+0.3"},
   right={"who": "lotte", "title": "2조 원대", "emotion": "sad", "pose": "shrug", "at": "2조"})
sh("icon", 9, icons=[{"name": "chart_down", "label": "2026년 1~9월 영업손실 (DART)", "at": "+0.2"}])
sh("closeup", 10, who="m1", side="right", set="home", time="night", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "어쩌다?", "at": "어쩌다", "thought": True})
sh("list", 11, number=5, text="출발 → 전성기 → 사건 → 붕괴 → 지금", who="m1", emotion="confident", badge="red")
sh("icon", 12, icons=[{"name": "chart_up", "label": "지금 주가에 걸린 변수", "at": "+0.2"}, {"name": "target", "label": "숫자로 정리", "at": "숫자로"}])

# ── 1장 · 대우의 외상 장부
chap("대우의 외상 장부", "1장")
sh("skyline", [13, 14], time="day", tag="1987년", labels=[lab("대우그룹, 가전 유통에 뛰어들다", "대우그룹은", size=95)])
sh("table", [15, 16], items=[{"type": "letter", "title": "1987년 설립", "text": "한국신용유통 = 하이마트의 전신", "at": "+0.2", "ring_at": "전신입니다"}])
sh("versus", [17, 18], colors=["#D8E8F6", "#F6E0D0"], left={"who": "emp", "title": "삼성 대리점", "emotion": "calm", "pose": "present", "at": "+0.3"},
   right={"who": "m1", "title": "엘지 대리점", "emotion": "calm", "pose": "present", "at": "엘지"})
sh("wide", 19, set="street", shop="1호점", time="day", tag="1989년 5월 · 용산",
   chars=[ch("cust", 760, "excited", "point"), ch("emp", 1250, "happy", "wave")],
   labels=[lab("하이마트 1호점 (보도)", "1호점이", "gold", x=960, y=230, size=95)])
sh("walk", 20, set="street", time="day", chars=[ch("emp", 0, "nervous", "idle")],
   labels=[lab("집집마다 외상 판매 (보도)", "외상으로", "red", x=1350, y=260, size=90)])
sh("table", 21, items=[{"type": "newspaper", "title": "1998년 (보도)", "text": "대우전자 국내 총판 → 경영난", "at": "+0.2", "ring_at": "어려움을"}])
sh("skyline", [22, 23], time="night", tag="1999년", labels=[lab("대우그룹 해체", "해체됩니다", "red", size=140)])
sh("wide", [24, 26], set="street", shop="하이마트", time="day", tag="1999년",
   chars=[ch("sjg", 960, "confident", "present", beats=[{"at": "매장은", "pose": "celebrate", "emotion": "excited"}])],
   labels=[lab("하이마트로 새 출발", "하이마트로", "gold", x=960, y=230, size=100), lab("직영점 200여 개 (리포트)", "200여", "cream", x=960, y=380, size=80)])
sh("closeup", [27, 28], who="sjg", side="left", set="office", time="day", emotion="confident", pose="explain",
   lower_third={"name": "선종구", "sub": "대우전자 판매담당 이사 출신 (보도)", "at": "선종구"})
sh("table", 29, hand="sjg", items=[{"type": "contract", "title": "구조조정 (보도)", "text": "외상 판매 · 물량 공세 정리", "at": "+0.2", "stamp": {"text": "청산", "at": "걷어"}}])
sh("icon", 30, icons=[{"name": "laptop", "label": "2000년 인터넷 쇼핑몰 (회사 연혁)", "at": "+0.2"}])
sh("wide", [31, 32], set="office", era="modern", wall="sand", time="day", tag="한 매장에 모든 브랜드",
   chars=[ch("cust", 640, "happy", "point"), ch("emp", 1280, "confident", "present")],
   props=[{"icon": "shopping", "x": 960, "y": 760, "s": 0.7, "at": "+0.3"}],
   labels=[lab("비교해서 고르는 시대", "비교해", "gold", x=960, y=230, size=95)])
sh("closeup", [33, 34], who="m1", side="right", set="home", time="day", emotion="thinking", pose="point",
   bubble={"who": "m1", "text": "어떻게 1위가?", "at": "어떻게", "thought": True})

# ── 2장 · 오페라를 부른 가전 매장
chap("오페라를 부른 가전 매장", "2장")
sh("closeup", 35, who="m1", side="left", set="home", time="day", emotion="excited", pose="point",
   labels=[lab("답은 노래", "노래에", "gold", x=1350, y=860, size=120)])
sh("wide", [36, 37], set="board", time="day", tag="2002년 초",
   chars=[ch("emp", 760, "excited", "present")],
   props=[{"icon": "phone", "x": 1400, "y": 760, "s": 0.7, "at": "+0.3"}],
   labels=[lab("대사 없는 오페라 광고 (보도)", "오페라", "gold", x=1300, y=250, size=85)])
sh("icon", [38, 39], icons=[{"name": "book", "label": "원곡: 베르디 리골레토 (보도)", "at": "+0.2"}, {"name": "heart", "label": "첫 편: 교사들의 비밀 연애", "at": "교사"}])
sh("title", [40, 41], text="하이마트로 가요 ♪")
sh("crowd", [42, 43], count=28, emotion="excited", set="street", labels=[lab("국민 가전 매장 (보도)", "국민", "gold", size=110)])
sh("counter", 44, value={"from": 0, "to": 800, "suffix": "만 명+", "at": "+0.3", "color": "gold"}, caption="2007년 포인트카드 회원 (회사 연혁)", icon="heart")
sh("icon", [45, 46], icons=[{"name": "laptop", "label": "2001년 컴퓨터 판매", "at": "+0.2"}, {"name": "phone", "label": "2007년 휴대폰 판매 (회사 연혁)", "at": "2007년에는"}])
sh("counter", 47, value={"from": 0, "to": 3, "suffix": "조 원", "at": "+0.3", "color": "green"}, caption="2010년 매출 달성 (회사 연혁)", icon="chart_up")
sh("wide", 48, set="street", shop="300호점", time="day", tag="2011년",
   chars=[ch("sjg", 760, "excited", "celebrate"), ch("emp", 1250, "happy", "wave")],
   labels=[lab("업계 최초 직영 300호점 (회사 연혁)", "300호점을", "gold", x=960, y=230, size=80)])
sh("skyline", 49, time="day", tag="2011년 6월 29일", labels=[lab("코스피 상장", "코스피에", size=140)])
sh("chart", [50, 51], board="chalk", chart={"type": "bar", "values": [59000, 53100], "labels": ["공모가", "첫날 시초가"], "suffix": "원", "title": "상장 첫날 (보도)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"})
sh("closeup", 52, who="m1", side="right", set="home", time="day", emotion="excited", pose="point",
   labels=[lab("분위기 반전", "분위기가", "green", x=600, y=860, size=120)])
sh("counter", [53, 55], value={"from": 59000, "to": 95000, "suffix": "원", "at": "+0.3", "color": "green"}, caption="2011년 11월 최고가 (네이버 증권)", icon="trophy",
   compare={"text": "공모가보다 60% 넘게 (계산)", "icon": "chart_up", "at": "공모가보다"})
sh("closeup", [56, 57], who="sjg", side="left", set="office", time="night", emotion="worried", pose="think",
   labels=[lab("6년 전의 씨앗", "6년", "red", x=1350, y=860, size=110)])

# ── 3장 · 롯데를 막아선 사장님
chap("롯데를 막아선 사장님", "3장")
sh("wide", [58, 59], set="office", era="modern", wall="grey", time="day", tag="2005년",
   chars=[ch("pef", 960, "smug", "present", enter="right")],
   lower_third={"name": "어피니티", "sub": "사모펀드 · 새 주인", "at": "어피니티로"},
   labels=[lab("차입매수 (엘비오)", "차입매수", "cream", x=960, y=230, size=100)])
sh("table", [60, 61], items=[{"type": "receipt", "title": "엘비오 구조", "rows": [["인수자", "대출"], ["담보", "회사 재산"]], "text": "빚", "at": "+0.2", "ring_at": "집을"}])
sh("wide", [62, 63], set="office", era="modern", wall="cream", time="night", tag="하이마트 부동산",
   chars=[ch("sjg", 760, "nervous", "idle")],
   props=[{"icon": "lock", "x": 1400, "y": 760, "s": 0.8, "at": "+0.3"}],
   labels=[lab("인수 대출의 담보 (보도)", "담보로", "red", x=1300, y=250, size=90)])
sh("closeup", 64, who="m1", side="right", set="home", time="night", emotion="worried", pose="think",
   labels=[lab("재판의 씨앗", "씨앗이", "red", x=600, y=860, size=120)])
sh("skyline", [65, 66], time="dusk", tag="2007년", labels=[lab("하이마트 다시 매물로", "시장에", size=110), lab("롯데 · 지에스 · 유진 (보도)", "롯데,", "cream", y=420)])
sh("title", 67, text="첫 번째 '혹'")
sh("wide", [68, 70], set="board", time="day", tag="2007년 인수전",
   chars=[ch("lotte", 640, "confident", "present", beats=[{"at": "들지", "pose": "shrug", "emotion": "shocked"}]), ch("sjg", 1300, "angry", "arms_crossed")],
   labels=[lab("최고가 쓰려던 롯데, 명단에서 탈락 (보도)", "명단에도", "red", x=960, y=230, size=75)],
   stamp={"text": "탈락", "at": "들지", "color": "red"},
   bubble={"who": "sjg", "text": "설 자리가 없다", "at": "설"})
sh("table", [71, 72], hand="eugene", items=[{"type": "contract", "title": "2007년 12월 (보도)", "text": "유진그룹, 하이마트 인수 1조 9,500억 원", "at": "+0.2", "stamp": {"text": "1조 9,500억", "at": "인수"}}])
sh("versus", 73, colors=["#F6C7B6", "#D8F0D8"], left={"who": "lotte", "title": "롯데: 탈락", "emotion": "sad", "pose": "shrug", "at": "+0.3"},
   right={"who": "eugene", "title": "유진: 인수", "emotion": "happy", "pose": "celebrate", "at": "유진이"})
sh("icon", 74, icons=[{"name": "handshake", "text": "19.22%", "label": "선 대표, 자녀 명의로 지분 참여 (보도)", "at": "+0.2"}])
sh("closeup", 75, who="sjg", side="left", set="office", time="day", emotion="smug", pose="hips",
   labels=[lab("경영은 그대로", "경영은", "cream", x=1350, y=860, size=110)])
sh("skyline", [76, 77], time="night", tag="2008년 무렵", labels=[lab("세계 금융위기", "금융위기가", "red", size=130), lab("유진, 유동성 위기 (보도)", "유동성", "cream", y=420)])
sh("versus", 78, colors=["#E6E6E6", "#D8E8F6"], left={"who": "eugene", "title": "돈을 낸 주인", "emotion": "worried", "pose": "think", "at": "+0.3"},
   right={"who": "sjg", "title": "회사를 키운 경영자", "emotion": "angry", "pose": "arms_crossed", "at": "경영자"})
sh("closeup", 79, who="m1", side="right", set="home", time="dusk", emotion="thinking", pose="point",
   bubble={"who": "m1", "text": "5년 뒤의 반전?", "at": "5년", "thought": True})

# ── 4장 · 두 대표의 전쟁
chap("두 대표의 전쟁", "4장")
sh("wide", [80, 81], set="office", era="modern", wall="blue", time="day", tag="2011년 10월",
   chars=[ch("eugene", 760, "confident", "present", enter="right"), ch("sjg", 1300, "angry", "arms_crossed")],
   lower_third={"name": "유경선", "sub": "유진그룹 회장 · 공동대표", "at": "유경선"})
sh("closeup", 82, who="sjg", side="left", set="office", time="day", emotion="angry", pose="point",
   labels=[lab("반발", "반발합니다", "red", x=1350, y=860, size=140)])
sh("table", [83, 85], items=[{"type": "phone", "messages": ["전 직원에게 보낸 이메일 (보도)", "약속을 깼다", "지분 처분·거취도 고민"], "at": "+0.2"}])
sh("closeup", 86, who="eugene", side="right", set="office", time="day", emotion="confident", pose="explain",
   bubble={"who": "eugene", "text": "경영 참여는 권리", "at": "권리이자"})
sh("chart", [87, 88], board="white", chart={"type": "bar", "values": [31.3, 28], "labels": ["유진", "선 회장 측"], "suffix": "%", "title": "2011년 지분 (보도)", "show_values": True, "highlight": 0, "at": "+0.3"},
   labels=[lab("혼자서는 못 이기는 싸움", "혼자서는", "red")])
sh("wide", [89, 91], set="board", time="day", tag="2011년 12월",
   chars=[ch("eugene", 760, "calm", "present"), ch("sjg", 1250, "calm", "present")],
   labels=[lab("함께 지분 매각 합의 (보도)", "팔기로", "gold", x=960, y=230, size=95)],
   stamp={"text": "매물", "at": "매물이", "color": "red"})
sh("title", 92, text="두 번째 '혹'")
sh("wide", 93, set="office", era="modern", wall="grey", time="night", tag="2012년 2월",
   chars=[ch("pros", 960, "calm", "explain", enter="right")],
   labels=[lab("검찰 압수수색 (보도)", "압수수색했다고", "red", x=960, y=230, size=110)])
sh("table", 94, items=[{"type": "newspaper", "title": "2012년 4월 16일", "text": "선 회장 배임·횡령 혐의 기소 (보도)", "at": "+0.2", "stamp": {"text": "기소", "at": "재판에"}}])
sh("icon", [95, 96], icons=[{"name": "lock", "label": "한국거래소, 매매거래 정지 (보도)", "at": "+0.2"}, {"name": "warning", "label": "상장폐지 실질심사 검토 (보도)", "at": "횡령"}])
sh("closeup", [97, 98], who="m1", side="left", set="home", time="night", emotion="shocked", pose="facepalm",
   stamp={"text": "거래 정지", "at": "상장폐지를", "color": "red"},
   labels=[lab("매각 일정도 연기 (보도)", "미뤄졌다고", "cream", x=1350, y=860, size=90)])
sh("walk", 99, set="street", time="dusk", chars=[ch("sjg", 0, "worried", "idle")],
   labels=[lab("아주 긴 재판", "오래", "cream", x=1350, y=260, size=100)])
sh("table", [100, 101], items=[{"type": "receipt", "title": "1·2심 (보도)", "rows": [["엘비오", "무죄"], ["2심", "징역 3년"], ["", "집유 4년"]], "text": "집유", "at": "+0.2"}])
sh("wide", [102, 104], set="office", era="modern", wall="blue", time="day", tag="2020년 10월 · 대법원",
   chars=[ch("jdg", 960, "calm", "present")],
   labels=[lab("담보 제공 = 배임, 파기환송", "배임이라며", "gold", x=960, y=230, size=90), lab("검찰이 본 손해 약 2,400억 원 (보도)", "2,400억", "red", x=960, y=380, size=75)],
   stamp={"text": "파기환송", "at": "돌려보냈습니다", "color": "red"})
sh("table", [105, 106], items=[{"type": "contract", "title": "2022년 3월 대법원 (보도)", "text": "징역 5년 확정", "at": "+0.2", "stamp": {"text": "확정", "at": "확정했다고"}}])
sh("map", [107, 108], places=[{"name": "한국", "x": 1350, "y": 420}, {"name": "캄보디아", "x": 620, "y": 700}], vehicle="plane", at="+0.3",
   labels=[lab("2021년 8월 판결 뒤 출국 (보도)", "해외로", "red")])
sh("icon", [109, 110], icons=[{"name": "lock", "label": "2025년 1월 체포 → 6월 석방 (보도)", "at": "+0.2"}, {"name": "hourglass", "label": "송환 미정 (보도)", "at": "송환은"}])

# ── 5장 · 1조 2,480억 원의 쇼핑
chap("1조 2,480억 원의 쇼핑", "5장")
sh("closeup", [111, 113], who="lotte", side="left", set="office", time="day", emotion="smug", pose="hips",
   labels=[lab("5년 전 그 롯데", "5년", "red", x=1350, y=860, size=110)])
sh("table", [114, 116], hand="lotte", items=[{"type": "contract", "title": "2012년 7월 6일 (보도)", "text": "지분 65.25% · 1,540만 주 · 1조 2,480억 원", "at": "+0.2", "stamp": {"text": "주당 8만 1,026원", "at": "한"}}])
sh("icon", [117, 118], icons=[{"name": "moneybag", "text": "9.44%", "label": "롯데쇼핑 자기자본 대비 (보도)", "at": "+0.2"}, {"name": "handshake", "label": "유진·선 전 회장·재무적 투자자", "at": "유진,"}])
sh("skyline", 119, time="day", tag="2012년", labels=[lab("롯데하이마트", "롯데하이마트가", size=150)])
sh("wide", [120, 121], set="street", shop="롯데하이마트", time="day",
   chars=[ch("lotte", 760, "confident", "present", beats=[{"at": "더", "pose": "celebrate", "emotion": "excited"}]), ch("cust", 1300, "happy", "wave")],
   labels=[lab("롯데마트 안 가전 매장 → 하이마트 (보도)", "롯데마트", "gold", x=960, y=230, size=80)])
sh("icon", 122, icons=[{"name": "gift", "label": "2016년 자체 브랜드", "at": "+0.2"}, {"name": "factory", "label": "2017년 온라인 전용 물류센터", "at": "2017년에는"}])
sh("chart", [123, 125], board="chalk", chart={"type": "bar", "values": [40993, 41127], "labels": ["2017년", "2018년"], "suffix": "억", "title": "매출 (DART)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"})
sh("icon", [126, 127], icons=[{"name": "coins", "text": "2,075억", "label": "2017년 영업이익 (DART)", "at": "+0.2"}, {"name": "trophy", "text": "1,865억", "label": "2018년 영업이익 (DART)", "at": "1,865억"}])
sh("table", [128, 129], items=[{"type": "newspaper", "title": "2018년 실적 공시 (DART)", "text": "영업권 손상차손 인식", "at": "+0.2", "ring_at": "영업권"}])
sh("closeup", [130, 131], who="m1", side="right", set="home", time="day", emotion="calm", pose="explain",
   labels=[lab("영업권 = 얹어 준 웃돈", "웃돈입니다", "gold", x=600, y=860, size=100)])
sh("versus", 132, colors=["#D8F0D8", "#F6C7B6"], left={"who": "lotte", "title": "매출은 정점", "emotion": "happy", "pose": "celebrate", "at": "+0.3"},
   right={"who": "lotte", "title": "웃돈은 깎임", "emotion": "worried", "pose": "stressed", "at": "웃돈은"})
sh("closeup", 133, who="m1", side="left", set="home", time="dusk", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "고객은 어디로?", "at": "고객들은", "thought": True})

# ── 6장 · 삼성스토어에 내준 왕관
chap("삼성스토어에 내준 왕관", "6장")
sh("closeup", [134, 135], who="cust", side="right", set="home", time="night", emotion="happy", pose="hold",
   props=[{"icon": "phone", "x": 700, "y": 700, "s": 0.8, "at": "+0.3"}],
   labels=[lab("손바닥 안의 가전 매장", "손바닥", "gold", x=600, y=860, size=95)])
sh("versus", [136, 137], colors=["#E6E6E6", "#D8E8F6"], left={"who": "cust", "title": "매장: 구경", "emotion": "thinking", "pose": "think", "at": "+0.3"},
   right={"who": "cust", "title": "온라인: 결제", "emotion": "happy", "pose": "point", "at": "결제는"})
sh("crowd", 138, count=30, emotion="excited", set="void", labels=[lab("가격을 앞세운 이커머스 (보도)", "가격을", "red", size=95)])
sh("chart", [139, 140], board="white", chart={"type": "bar", "values": [54.6, 45.4], "labels": ["온라인", "오프라인"], "suffix": "%", "title": "2025년 전자제품 판매 비중 (통계청)", "show_values": True, "highlight": 0, "at": "+0.3"})
sh("wide", [141, 143], set="street", shop="제조사 매장", time="day", tag="오프라인의 새 적",
   chars=[ch("maker", 760, "confident", "present", enter="right"), ch("lotte", 1300, "worried", "stressed")],
   labels=[lab("삼성·엘지 직영 매장 확대 (보도)", "삼성전자와", "red", x=960, y=230, size=85)])
sh("title", 144, text="세 번째 '혹'")
sh("versus", [145, 146], colors=["#F6C7B6", "#D8E8F6"], left={"who": "lotte", "title": "하이마트", "emotion": "sad", "pose": "shrug", "at": "+0.3"},
   right={"who": "maker", "title": "삼성스토어 1위", "emotion": "smug", "pose": "hips", "at": "삼성스토어에"},
   stamp={"text": "2022년", "at": "2022년", "color": "red"})
sh("table", [147, 148], items=[{"type": "receipt", "title": "매출 (DART)", "rows": [["2021년", "3조 8,697억"], ["2022년", "3조 3,368억"]], "text": "감소", "at": "+0.2"}])
sh("chart", [149, 151], board="white", chart={"type": "bar", "values": [1068, -520], "labels": ["2021년", "2022년"], "suffix": "억", "title": "영업이익 (DART)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"},
   labels=[lab("적자 전환", "적자로", "red")])
sh("counter", [152, 153], value={"from": 0, "to": 5279, "suffix": "억 원", "at": "+0.3", "color": "red"}, caption="2022년 당기순손실 (DART)", icon="chart_down",
   compare={"text": "영업권·유형자산 손상 반영", "icon": "warning", "at": "영업권과"})
sh("closeup", 154, who="lotte", side="left", set="office", time="night", emotion="sad", pose="facepalm",
   labels=[lab("깎여 나간 웃돈", "깎여", "red", x=1350, y=860, size=110)])
sh("table", [155, 157], items=[{"type": "receipt", "title": "2023년 (DART)", "rows": [["매출", "2조 6,101억"], ["감소", "7,000억+"]], "text": "급감", "at": "+0.2", "ring_at": "7,000억"}])
sh("chart", [158, 159], board="chalk", chart={"type": "bar", "values": [95000, 9950], "labels": ["2011년 11월 최고", "2023년 6월 말"], "suffix": "원", "title": "주가 (네이버 증권)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"})

# ── 7장 · 296개 남은 매장
chap("296개 남은 매장", "7장")
sh("walk", 160, set="street", time="dusk", chars=[ch("emp", 0, "sad", "idle")],
   labels=[lab("점포 효율화 = 매장 정리", "닫는다는", "red", x=1350, y=260, size=95)])
sh("chart", [161, 163], board="white", chart={"type": "bar", "values": [466, 427, 391, 336, 296], "labels": ["2019", "2021", "2022", "2023", "2025"], "suffix": "개", "title": "직영 점포 수 (회사 자료)", "show_values": True, "highlight": 4, "trend": "down", "at": "+0.3"})
sh("counter", [164, 165], value={"from": 0, "to": 170, "suffix": "개", "at": "+0.3", "color": "red"}, caption="6년 동안 사라진 매장 (계산)", icon="house",
   compare={"text": "10개 중 3개 넘게 (계산)", "icon": "warning", "at": "10개"})
sh("icon", 166, icons=[{"name": "factory", "text": "14→11", "label": "물류센터 (보도)", "at": "+0.2"}])
sh("closeup", 167, who="m1", side="right", set="home", time="day", emotion="worried", pose="explain",
   labels=[lab("비용도, 매출도 줄었다", "매출도", "cream", x=600, y=860, size=100)])
sh("table", [168, 169], items=[{"type": "receipt", "title": "2024년 (DART)", "rows": [["매출", "2조 3,567억"], ["영업익", "17억"]], "text": "17억", "at": "+0.2"}])
sh("title", 170, text="네 번째 '혹'")
sh("counter", [171, 172], value={"from": 0, "to": 3054, "suffix": "억 원", "at": "+0.3", "color": "red"}, caption="2024년 당기순손실 (DART)", icon="chart_down",
   compare={"text": "이번에도 영업권 손상", "icon": "warning", "at": "이번에도"})
sh("versus", [173, 174], colors=["#FFF3D6", "#F6C7B6"], left={"who": "lotte", "title": "인수 1조 2,480억", "emotion": "worried", "pose": "idle", "at": "+0.3"},
   right={"who": "lotte", "title": "두 해 순손실 8,333억", "emotion": "sad", "pose": "facepalm", "at": "1조"},
   stamp={"text": "(계산)", "at": "장부에", "color": "red"})
sh("chart", [175, 176], board="chalk", chart={"type": "bar", "values": [41127, 23001], "labels": ["2018년", "2025년"], "suffix": "억", "title": "매출 (DART)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"},
   labels=[lab("44% 넘게 감소 (계산)", "44%", "red")])
sh("icon", [177, 178], icons=[{"name": "coins", "text": "300원", "label": "주당 배당 (DART)", "at": "+0.2"}])
sh("title", 179, text="다섯 번째 '혹'")
sh("table", [180, 181], items=[{"type": "letter", "title": "배당 공시 (DART)", "text": "재원: 자본준비금 → 이익잉여금 전입", "at": "+0.2", "ring_at": "자본준비금의"}])
sh("chart", [182, 183], board="white", chart={"type": "bar", "values": [65.25, 34.75], "labels": ["롯데쇼핑", "그 밖의 주주"], "suffix": "%", "title": "지분 (보도)", "show_values": True, "highlight": 0, "at": "+0.3"},
   labels=[lab("배당 3분의 2가량 → 롯데쇼핑 (계산)", "3분의", "gold")])
sh("wide", [184, 186], set="office", era="modern", wall="teal", time="day", tag="매장 새 단장",
   chars=[ch("emp", 760, "happy", "present"), ch("cust", 1300, "excited", "point")],
   labels=[lab("새 단장 22개 점포 매출 +39.2% (리포트)", "22개", "green", x=960, y=230, size=75)])
sh("icon", [187, 188], icons=[{"name": "house", "label": "안심 케어 서비스", "at": "+0.2"}, {"name": "gift", "label": "자체 브랜드 플럭스", "at": "플럭스도"}])
sh("closeup", 189, who="m1", side="left", set="home", time="dusk", emotion="sad", pose="shrug",
   labels=[lab("아직 부족했다", "부족했습니다", "red", x=1350, y=860, size=110)])

# ── 8장 · 야놀자에서 온 새 사장
chap("야놀자에서 온 새 사장", "8장")
sh("skyline", 190, time="night", tag="2026년", labels=[lab("다시 나빠진 숫자", "나빠집니다", "red", size=120)])
sh("table", [191, 192], items=[{"type": "receipt", "title": "2026년 1분기 (DART)", "rows": [["매출", "4,969억"], ["영업손실", "148억"], ["순손실", "204억"]], "text": "적자", "at": "+0.2"}])
sh("counter", [193, 194], value={"from": 0, "to": 9, "suffix": "억 원", "at": "+0.3", "color": "red"}, caption="2026년 2분기 영업이익 (DART)", icon="chart_down",
   compare={"text": "1년 전보다 91% 감소 (DART)", "icon": "warning", "at": "91%"})
sh("wide", [195, 196], set="board", time="day", tag="2026년 7월 31일",
   chars=[ch("ceo", 960, "confident", "present", enter="right")],
   lower_third={"name": "김종윤", "sub": "새 대표이사 (DART)", "at": "김종윤"},
   stamp={"text": "대표 교체", "at": "바뀝니다", "color": "red"})
sh("icon", [197, 199], icons=[{"name": "laptop", "label": "야놀자 클라우드 최고경영자 (DART)", "at": "+0.2"}, {"name": "book", "label": "구글 · 맥킨지 경력 (DART)", "at": "구글과"}])
sh("closeup", [200, 201], who="ceo", side="left", set="office", time="day", emotion="thinking", pose="think",
   bubble={"who": "ceo", "text": "첫 성적표는?", "at": "성적표가", "thought": True})
sh("table", [202, 203], items=[{"type": "newspaper", "title": "2026년 9월 (보도)", "text": "업계 1위의 적자 · 주가 6,000원 붕괴", "at": "+0.2", "stamp": {"text": "6,000원 붕괴", "at": "무너졌다는"}}])
sh("counter", 204, value={"from": 0, "to": 5950, "suffix": "원", "at": "+0.3", "color": "red"}, caption="9월 23일 주가 (보도)", icon="chart_down")
sh("crowd", [205, 206], count=22, emotion="sad", set="street", labels=[lab("개인 투자자 피해 (보도)", "개인", "red", size=100)])
sh("table", [207, 208], items=[{"type": "receipt", "title": "2026년 3분기 (DART)", "rows": [["매출", "6,545억"], ["영업익", "55억"], ["1년 전", "190억"]], "text": "-70%", "at": "+0.2"}])
sh("counter", 209, value={"from": 0, "to": 84, "suffix": "억 원 손실", "at": "+0.3", "color": "red"}, caption="2026년 1~9월 영업손익 (DART)", icon="chart_down",
   compare={"text": "1~9월 매출 1조 7,425억 원 (DART)", "icon": "coins", "at": "매출은"})
sh("title", 210, text="여섯 번째 '혹'")
sh("table", [211, 212], items=[{"type": "contract", "title": "기업가치 제고 계획 (DART)", "text": "2026년 매출 2조 4,000억 · 영업이익 300억 원 이상", "at": "+0.2", "stamp": {"text": "목표", "at": "목표는"}}])
sh("versus", [213, 214], colors=["#D8F0D8", "#F6C7B6"], left={"who": "ceo", "title": "목표 +300억", "emotion": "worried", "pose": "think", "at": "+0.3"},
   right={"who": "ceo", "title": "9월까지 -84억", "emotion": "sad", "pose": "facepalm", "at": "84억"},
   stamp={"text": "4분기 380억+ 필요 (계산)", "at": "380억", "color": "red"})
sh("chart", [215, 216], board="white", chart={"type": "bar", "values": [-163, -87], "labels": ["2024년 4분기", "2025년 4분기"], "suffix": "억", "title": "4분기 영업손익 (DART)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"})

# ── 9장 · 5,120원에 걸린 변수
chap("5,120원에 걸린 변수", "9장")
sh("title", 217, text="지금 주가에 걸린 변수")
sh("counter", [218, 219], value={"from": 0, "to": 5120, "suffix": "원", "at": "+0.3"}, caption="2026년 12월 2일 종가 (네이버 증권)", icon="calendar",
   compare={"text": "시가총액 약 1,209억 원 (계산)", "icon": "building", "at": "시가총액은"})
sh("icon", 220, icons=[{"name": "chart_down", "text": "4,950원", "label": "52주 최저 (네이버 증권)", "at": "+0.2"}, {"name": "chart_up", "text": "1만 120원", "label": "52주 최고 (네이버 증권)", "at": "최고"}])
sh("chart", [221, 222], board="chalk", chart={"type": "bar", "values": [95000, 81026, 5120], "labels": ["최고가", "롯데 인수가", "12월 2일"], "suffix": "원", "title": "한 주의 값 (네이버 증권 · 보도)", "show_values": True, "highlight": 2, "trend": "down", "at": "+0.3"},
   labels=[lab("-94% · -93% (계산)", "94%", "red")])
sh("title", 223, text="일곱 번째 '혹'")
sh("versus", [224, 225], colors=["#FFF3D6", "#F6C7B6"], left={"who": "lotte", "title": "2012년 1조 2,480억", "emotion": "confident", "pose": "present", "at": "+0.3"},
   right={"who": "lotte", "title": "지금 약 788억", "emotion": "shocked", "pose": "facepalm", "at": "788억"},
   stamp={"text": "15분의 1 미만 (계산)", "at": "15분의", "color": "red"})
sh("icon", [226, 228], icons=[{"name": "book", "text": "0.13배", "label": "PBR (계산 · BPS 3만 9,406원)", "at": "+0.2"}, {"name": "coins", "text": "5.9%", "label": "배당 300원 ÷ 주가 (계산)", "at": "배당"}, {"name": "target", "text": "2.64%", "label": "외국인 지분율 (네이버 증권)", "at": "외국인"}])
sh("list", 229, number=1, text="다음 실적", who="m1", emotion="thinking", badge="gold")
sh("icon", [230, 232], icons=[{"name": "calendar", "top": "2027", "text": "미정", "label": "2026년 연간 실적 발표일 미공시", "at": "+0.2"}, {"name": "clock", "label": "지난 3년: 1월 하순~2월 초 (DART)", "at": "지난"}])
sh("list", [233, 234], number=2, text="새 대표의 전략", who="m1", emotion="worried", badge="sky")
sh("list", [235, 236], number=3, text="배당의 재원", who="m1", emotion="sad", badge="red")
sh("title", 237, text="체크할 숫자 3")
sh("counter", 238, value={"from": 0, "to": 84, "suffix": "억 원 손실", "at": "+0.3", "color": "red"}, caption="① 2026년 1~9월 영업손익 (DART)", icon="target")
sh("counter", 239, value={"from": 0, "to": 300, "suffix": "억 원", "at": "+0.3", "color": "gold"}, caption="② 2026년 영업이익 목표 (DART)", icon="chart_up")
sh("counter", 240, value={"from": 466, "to": 296, "suffix": "개", "at": "+0.3", "color": "red"}, caption="③ 직영 점포 수 · 2025년 말 (회사 자료)", icon="house")
sh("map", 241, places=[{"name": "1987 대우의 유통회사", "x": 520, "y": 600}, {"name": "지금 · 길을 찾는 회사", "x": 1350, "y": 520}], vehicle="car", at="+0.3")
sh("closeup", [242, 243], who="m1", side="left", set="home", time="dusk", emotion="calm", pose="explain",
   stamp={"text": "네 번의 파도", "at": "빚으로", "color": "red"})
sh("wide", [244, 247], set="office", era="modern", wall="cream", time="day",
   chars=[ch("cust", 600, "smile", "wave"), ch("m1", 960, "happy", "wave"), ch("emp", 1320, "smile", "celebrate")],
   labels=[lab("구독 · 좋아요", "구독과", "lime", x=960, y=230, size=130), lab("출처는 설명란", "출처는", "cream", x=960, y=420)],
   polaroid={"at": "출처는", "who": "cust", "caption": "혼수 사러 가던 그 매장"})

# 빈 화면 방지(2026-11-20 검수): 그래픽 장면의 첫 요소는 장면 시작 직후에 나오게 하고, 나머지만 대사 낱말에 맞춘다
for d in X:
    k = d.get("kind")
    if k == "icon" and d.get("icons"): d["icons"][0]["at"] = "+0.2"
    if k == "table" and d.get("items"): d["items"][0]["at"] = "+0.2"
    if k == "chart" and d.get("chart"): d["chart"]["at"] = "+0.3"
    if k == "counter" and d.get("value"): d["value"]["at"] = "+0.3"

story = {"title": "롯데하이마트_v2", "mood": "dramatic", "pattern": 4,
  "pattern_info": {"name": "롯데하이마트", "question": "'하이마트로 가요' 그 회사 주가는 왜 5,000원대가 됐을까?"},
  "cast": {
    "sjg": {"skin": "light", "outfit": "suit", "color": "#2F3540", "shirt": "#F2F2F2", "tie": "#1F4E9C", "hair": "short", "hair_col": "#2A2420", "glasses": True},
    "eugene": {"skin": "tan", "outfit": "suit", "color": "#1F3A6B", "shirt": "#F2F2F2", "tie": "#3AA05A", "hair": "slick", "hair_col": "#1E1A18"},
    "lotte": {"skin": "fair", "outfit": "suit", "color": "#3A3A44", "shirt": "#F2F2F2", "tie": "#DA291C", "hair": "short", "hair_col": "#2A2420"},
    "pef": {"skin": "light", "outfit": "suit", "color": "#4A4E5A", "shirt": "#E8E8E8", "tie": "#C8A040", "hair": "slick", "hair_col": "#3A2C22"},
    "pros": {"skin": "olive", "outfit": "suit", "color": "#1E1A18", "shirt": "#F2F2F2", "tie": "#5E8CC8", "hair": "short", "hair_col": "#1E1A18"},
    "jdg": {"skin": "light", "outfit": "suit", "color": "#1E1A18", "shirt": "#F2F2F2", "tie": "#1E1A18", "hair": "bald", "glasses": True},
    "maker": {"skin": "tan", "outfit": "suit", "color": "#1F4E9C", "shirt": "#F2F2F2", "tie": "#F2F2F2", "hair": "bun", "hair_col": "#2A2420"},
    "ceo": {"skin": "fair", "outfit": "sweater", "color": "#DA291C", "hair": "short", "hair_col": "#2A2420", "glasses": True},
    "m1": {"skin": "fair", "outfit": "hoodie", "color": "#5E8C6A", "hair": "curly", "hair_col": "#3A2C22"},
    "cust": {"skin": "fair", "outfit": "hoodie", "color": "#E39A3B", "hair": "long", "hair_col": "#2A2420"},
    "emp": {"skin": "light", "outfit": "sweater", "color": "#DA291C", "hair": "short", "hair_col": "#3A2C22"}},
  "shots": X}
for d in X:
    if d.get("kind") == "walk":
        for c in d.get("chars", []): c.pop("x", None)
json.dump(story, open(os.path.join(P, "story.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(X), "shots")
