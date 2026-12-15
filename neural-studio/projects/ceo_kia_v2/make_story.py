#!/usr/bin/env python3
"""기아 '20만 원 찍고 반토막' v2 스토리보드 (CEO 시리즈 38편, 20분형, 질문형 제목, 36편 엔씨 방식 + 모션 강화).
구조: 2025 관세(이익 -28.3%) → 1/28 자사주 계획 없음 → 2/25~26 로봇 랠리 20만 원 → 3/3·3/4 전쟁 폭락
→ 4/9 2030 목표·1분기 → 대표 교체·2분기 -12.88% → 3분기 컨센 -25.5% → 11/23 바닥·11월 판매 → 지금 주가 변수.
실존 인물(송호성·최준영·송민수)은 닮게 그리지 않는 일반 퍼펫 + 이름표만. 로고·차량 디자인·제품 사진 재현 없음.
장면은 문장 번호 대신 대본 낱말(A)로 찾는다 → 대본을 고쳐도 장면이 밀리지 않는다.
모션 강화(12/15 지시): 컷 전환 whip 확대, 모든 장면 카메라 줌·이동·기울기, 핵심 숫자 카운트업, 큰 숫자마다 stamp(화면 흔들림+쿵)."""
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

# ── 인트로 · 질문
sh("skyline", ["올해 2월, 기아", "지금은 그 절반도"], time="night", tag="2026년 2월 → 12월",
   labels=[lab("20만 원 → 9만 9,400원", "+0", "gold", size=120), lab("기아 주가 (거래소 종가)", "지금은", "cream", y=420)])
sh("counter", ["2월 26일 종가는", "그리고 12월 14일"], value={"from": 206000, "to": 99400, "suffix": "원", "at": "+0.3", "color": "red"},
   caption="최고 종가 2/26 → 12/14 종가 (거래소)", icon="chart_down", compare={"text": "2/26 20만 6,000원", "icon": "calendar", "at": "+0.2"})
sh("counter", "고점에서 51.7%", value={"from": 0, "to": 51.7, "suffix": "%", "at": "+0.3", "color": "red"}, caption="고점 대비 하락률 (계산)", icon="warning",
   stamp={"text": "반토막", "at": "내린", "color": "red"})
sh("closeup", "그런데 이상한 점이", who="m1", side="right", set="home", time="night", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "뭐가 이상하지?", "at": "+0.2", "thought": True})
sh("icon", ["올해 1월부터 9월까지 기아 매출은 94조", "판매도 11월까지"], icons=[{"name": "moneybag", "text": "94.1조", "label": "1~9월 매출 +9.4% (DART)", "at": "+0.2"},
   {"name": "car", "text": "304만 대", "label": "1~11월 판매 +5.2% (회사)", "at": "판매도"}])
sh("versus", "차는 더 많이 팔리는데", colors=["#D8F0D8", "#F6C7B6"], left={"who": "emp", "title": "판매 ↑", "emotion": "excited", "pose": "celebrate", "at": "+0.3"},
   right={"who": "m1", "title": "주가 반토막", "emotion": "shocked", "pose": "facepalm", "at": "반토막이"})
sh("list", ["오늘은 기아가", "관세가 깎은"], number=1, text="관세 → 자사주 → 로봇 → 전쟁", who="m1", emotion="confident", badge="red")
sh("icon", "끝에는 지금 이 회사", icons=[{"name": "target", "label": "지금 주가에 걸린 변수", "at": "+0.2"}, {"name": "chart_up", "label": "숫자로 정리", "at": "숫자로"}])

# ── 1장
chap("관세가 깎은 3조 5,890억", "1장")
sh("wide", ["이야기는 지난해", "스포티지, 쏘렌토"], set="street", time="day", tag="기아",
   chars=[ch("m1", 760, "calm", "explain")], props=[{"icon": "car", "x": 1400, "y": 760, "s": 0.8, "at": "+0"}],
   labels=[lab("1998년 현대차 인수 (회사 연혁)", "1998년", "gold", x=1350, y=240, size=80), lab("스포티지 · 쏘렌토 · 셀토스", "스포티지", "cream", x=1350, y=400, size=70)])
sh("table", ["올해 1월 28일, 기아는 2025년", "1년 전보다 6.2%"], items=[{"type": "receipt", "title": "2025년 연간 (DART)", "rows": [["매출", "114조 1,409억"], ["증가", "+6.2%"]], "text": "역대 최대", "at": "+0.2", "ring_at": "가장"}])
sh("chart", ["그런데 영업이익은 9조", "1년 전 12조"], board="chalk", chart={"type": "bar", "values": [126671, 90781], "labels": ["2024년", "2025년"], "suffix": "억", "title": "기아 영업이익 (DART)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"},
   labels=[lab("-28.3%", "28.3%", "red", size=120)])
sh("counter", "줄어든 돈만", value={"from": 0, "to": 35890, "suffix": "억 원", "at": "+0.3", "color": "red"}, caption="1년 새 줄어든 영업이익 (계산)", icon="chart_down",
   stamp={"text": "-3조 5,890억", "at": "+1.0", "color": "red"})
sh("table", ["회사는 공시에 이유를", "미국 관세 영향에 따른"], items=[{"type": "letter", "title": "손익구조 변경 공시 (DART)", "text": "미국 관세 → 매출원가 상승", "at": "+0.2", "ring_at": "관세"}])
sh("map", ["2025년 미국은", "기아는 미국에서"], places=[{"name": "한국 공장", "x": 1500, "y": 520}, {"name": "미국 · 관세 25%", "x": 420, "y": 560}], vehicle="car", at="+0.3")
sh("closeup", "관세를 차값에", who="m1", side="left", set="home", time="dusk", emotion="worried", pose="stressed",
   labels=[lab("못 올린 관세 = 줄어든 이익", "이익이", "red", x=1350, y=860, size=90)])
hok("첫 번째", "첫 번째 '혹'")
sh("counter", "2025년 3분기 한 분기에만", value={"from": 0, "to": 12340, "suffix": "억 원", "at": "+0.3", "color": "red"}, caption="2025년 3분기 관세 비용 (보도)", icon="warning",
   stamp={"text": "한 분기", "at": "+1.2", "color": "red"})
sh("chart", ["나중에 관세율은 15%로", "분기당 7,500억"], board="white", chart={"type": "bar", "values": [25, 15], "labels": ["2025년", "인하 뒤"], "suffix": "%", "title": "미국 자동차 관세율 (보도)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"},
   labels=[lab("분기당 7,500억 수준 전망 (보도)", "7,500억", "gold")])
sh("closeup", "관세가 줄면 이익이 돌아온다는", who="an1", side="right", set="office", time="day", emotion="confident", pose="explain",
   bubble={"who": "an1", "text": "관세 ↓ = 이익 ↑ ?", "at": "+0.2"})
sh("table", ["기아도 같은 날 올해 목표를", "영업이익률 목표는"], items=[{"type": "receipt", "title": "2026년 사업계획 (DART)", "rows": [["매출", "122.3조"], ["영업이익", "10.2조"], ["이익률", "8.3%"]], "text": "목표", "at": "+0.2", "ring_at": "8.3%"}])
sh("icon", ["판매 목표는 335만", "국내 56만"], icons=[{"name": "car", "text": "335만 대", "label": "2026년 판매 목표 (DART)", "at": "+0.2"}, {"name": "building", "text": "56.5만", "label": "국내", "at": "국내"}, {"name": "chart_up", "text": "277.5만", "label": "해외", "at": "해외"}])
sh("walk", ["이익이 줄어든 해를", "그런데 같은 날, 투자자들의"], set="street", time="dusk", chars=[ch("song", 0, "confident", "idle")],
   labels=[lab("다시 10조 원대로", "10조", "gold", x=1350, y=260, size=100)])

# ── 2장
chap("자사주는 없다고 했는데", "2장")
sh("table", ["1월 28일, 기아는 2026년 주주가치", "시가배당률은"], items=[{"type": "letter", "title": "주주가치 제고 계획 (DART)", "text": "주당 배당 6,800원 · 시가배당률 4.2%", "at": "+0.2", "ring_at": "6,800원"}])
sh("counter", "배당금 총액은", value={"from": 0, "to": 26425, "suffix": "억 원", "at": "+0.3", "color": "gold"}, caption="배당금 총액 (DART)", icon="coins")
sh("versus", ["배당 성향은 35%", "두 숫자가 같다는"], colors=["#FFF3D6", "#FFF3D6"], left={"who": "an1", "title": "배당 성향 35%", "emotion": "calm", "pose": "explain", "at": "+0.3"},
   right={"who": "an1", "title": "총주주환원율 35%", "emotion": "thinking", "pose": "think", "at": "총주주환원율도"})
sh("table", ["공시 마지막 줄에는", "올해 자사주 매입과"], items=[{"type": "letter", "title": "공시 마지막 줄 (DART)", "text": "자사주 매입·소각 별도 계획 없음", "at": "+0.2", "stamp": {"text": "없음", "at": "별도"}}])
sh("chart", ["기아는 2025년까지", "그 흐름이 올해는"], board="chalk", chart={"type": "bar", "values": [1, 0], "labels": ["2025년 소각 공시", "2026년 계획"], "suffix": "건", "title": "자사주 소각 (DART)", "show_values": True, "highlight": 1, "at": "+0.3"},
   labels=[lab("2025.10.31 주식소각결정 (DART)", "10월 31일", "cream")])
hok("두 번째", "두 번째 '혹'")
sh("counter", "실적 발표 날, 기아 주가는 2.48%", value={"from": 153500, "to": 149700, "suffix": "원", "at": "+0.3", "color": "red"}, caption="1월 28일 종가 (거래소)", icon="chart_down",
   compare={"text": "하루 -2.48%", "icon": "warning", "at": "+0.4"})
sh("closeup", "자사주 소식이 실망이었다면", who="m1", side="right", set="home", time="day", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "계속 떨어졌어야 하는데?", "at": "+0.2", "thought": True})
sh("chart", ["그런데 그 뒤 한 달 동안", "2월 26일 종가가 20만"], board="white", chart={"type": "line", "values": [149700, 171800, 196100, 206000], "labels": ["1/28", "2/20", "2/25", "2/26"], "suffix": "원", "title": "기아 종가 (거래소)", "show_values": True, "highlight": 3, "trend": "up", "at": "+0.3"},
   labels=[lab("+37.6% (계산)", "37.6%", "green", size=120)], stamp={"text": "+37.6%", "at": "37.6%", "color": "green"})
sh("closeup", ["자사주 없는 회사의", "이 한 달 동안"], who="m1", side="left", set="home", time="night", emotion="shocked", pose="facepalm",
   labels=[lab("한 달 만에 3분의 1 넘게", "3분의", "gold", x=1350, y=860, size=90)])
sh("skyline", "답은 자동차 밖에", time="day", tag="2026년 2월", labels=[lab("자동차 밖의 이야기", "+0.2", "gold", size=110)])

# ── 3장
chap("20만 원을 넘은 날", "3장")
sh("counter", ["2월 25일, 기아 주가는 하루에 12.7%", "종가는 19만 6,100원"], value={"from": 174000, "to": 196100, "suffix": "원", "at": "+0.3", "color": "green"}, caption="2월 25일 종가 (거래소)", icon="chart_up",
   compare={"text": "하루 +12.7%", "icon": "chart_up", "at": "+0.5"}, stamp={"text": "+12.7%", "at": "12.7%", "color": "green"})
sh("skyline", ["같은 날 코스피는 6,083", "그 열기가 자동차로"], time="night", tag="2026년 2월 25일", labels=[lab("코스피 6,083 (보도)", "6,083", "gold", size=110), lab("반도체 → 자동차", "자동차로", "cream", y=420)])
sh("wide", ["증권가가 꺼낸 말은", "현대차그룹이 가진 로봇"], set="board", time="day", chars=[ch("an1", 760, "excited", "present")],
   lower_third={"name": "증권가 분석 (보도)", "sub": "로봇 · 인공지능", "at": "+0.3"},
   labels=[lab("보스턴다이나믹스", "보스턴다이나믹스입니다", "gold", x=1350, y=240, size=95)])
sh("counter", "기아는 이 회사 지분을", value={"from": 0, "to": 17.2, "suffix": "%", "at": "+0.3", "color": "gold"}, caption="보스턴다이나믹스 간접 지분 (보도)", icon="handshake")
sh("wide", "사람처럼 걷는 로봇", set="street", time="day", tag="미국 공장 (보도)",
   chars=[ch("emp", 600, "excited", "point")], props=[{"icon": "factory", "x": 1350, "y": 720, "s": 0.8, "at": "+0"}],
   labels=[lab("걷는 로봇 아틀라스 시험 (보도)", "아틀라스를", "lime", x=1300, y=250, size=80)])
sh("chart", "한 증권사는 이 로봇", board="chalk", chart={"type": "bar", "values": [180000, 240000], "labels": ["이전", "새 목표주가"], "suffix": "원", "title": "한 증권사 목표주가 (보도)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"})
sh("icon", ["본업 소식도", "미국 조지아 공장은"], icons=[{"name": "chart_up", "text": "+13.1%", "label": "1월 미국 소매 판매 (보도)", "at": "+0.2"}, {"name": "factory", "text": "500만 대", "label": "조지아 공장 누적 생산 (보도)", "at": "조지아"}])
sh("counter", ["다음 날인 2월 26일, 기아는 5.05%", "종가 기준으로 처음 20만"], value={"from": 196100, "to": 206000, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="2월 26일 종가 · 최고 종가 (거래소)", icon="trophy",
   stamp={"text": "20만 돌파", "at": "처음", "color": "gold"})
sh("icon", ["2월 27일에는 장중", "이 값이 지금도"], icons=[{"name": "trophy", "text": "21.25만", "label": "2월 27일 장중 최고 (다음 금융)", "at": "+0.2"}, {"name": "calendar", "label": "1년 중 가장 높은 값", "at": "가장"}])
hok("세 번째", "세 번째 '혹'")
sh("wide", ["가장 비쌀 때 주식을", "바로 기아 직원들입니다"], set="office", era="modern", wall="cream", time="day",
   chars=[ch("emp", 700, "worried", "idle"), ch("cust", 1200, "nervous", "idle")], labels=[lab("기아 직원들", "직원들", "gold", x=960, y=230, size=110)])
sh("table", ["회사가 직원에게", "사상 최고가 부근이라"], items=[{"type": "letter", "title": "우리사주 청약 (보도)", "text": "사상 최고가 부근 · 일부 철회", "at": "+0.2", "ring_at": "철회하는"}])
sh("icon", "직원이 산 우리사주는", icons=[{"name": "lock", "text": "1년", "label": "직접 산 우리사주 (보도)", "at": "+0.2"}, {"name": "lock", "text": "4년", "label": "성과금으로 받은 주식 (보도)", "at": "4년"}])
sh("closeup", ["파는 문이 잠긴", "그리고 바로 다음 주"], who="emp", side="left", set="home", time="night", emotion="worried", pose="stressed",
   labels=[lab("잠긴 채로 꼭대기에서", "꼭대기에서", "red", x=1350, y=860, size=90)])

# ── 4장
chap("검은 화요일, 검은 수요일", "4장")
sh("skyline", ["3월 3일 화요일", "코스피는 하루에 7.24%"], time="night", tag="2026년 3월 3일 (보도)", labels=[lab("미국·이란 전쟁 소식", "+0.2", "red", size=110), lab("코스피 -7.24% (보도)", "7.24%", "red", y=420)],
   stamp={"text": "검은 화요일", "at": "7.24%", "color": "red"})
sh("chart", ["다음 날인 3월 4일 수요일", "이틀 연속 매도"], board="chalk", chart={"type": "line", "values": [6244, 5792, 5094], "labels": ["3/2", "3/3", "3/4"], "suffix": "", "title": "코스피 (보도)", "show_values": True, "highlight": 2, "trend": "down", "at": "+0.3"},
   labels=[lab("하루 -12% · 역대 최대 (보도)", "역사상", "red")], stamp={"text": "검은 수요일", "at": "12%", "color": "red"})
sh("closeup", "기아도 피할 수 없었습니다", who="m1", side="right", set="home", time="night", emotion="shocked", pose="facepalm")
sh("chart", ["3월 3일 기아는 11.29%", "3월 4일에는 14.04%"], board="white", chart={"type": "bar", "values": [205500, 182300, 156700], "labels": ["2/27", "3/3 -11.29%", "3/4 -14.04%"], "suffix": "원", "title": "기아 종가 (거래소)", "show_values": True, "highlight": 2, "trend": "down", "at": "+0.3"},
   stamp={"text": "-14.04%", "at": "14.04%", "color": "red"})
hok("네 번째", "네 번째 '혹'")
sh("counter", ["20만 6,000원이던 주가가 단 세", "23.9%가 사라진"], value={"from": 206000, "to": 156700, "suffix": "원", "at": "+0.3", "color": "red"}, caption="세 거래일 (거래소)", icon="hourglass",
   compare={"text": "-23.9% (계산)", "icon": "chart_down", "at": "23.9%"}, stamp={"text": "-23.9%", "at": "23.9%", "color": "red"})
sh("list", ["전쟁은 기아에 두 가지", "차를 만드는 재료값이"], number=1, text="유가 · 원자재 → 원가 ↑", who="m1", emotion="worried", badge="red")
sh("list", ["다른 하나는 중동이라는", "전쟁 지역에서는"], number=2, text="중동 시장 판매 · 운송", who="m1", emotion="worried", badge="sky")
sh("closeup", "이 두 숙제는", who="m1", side="left", set="home", time="dusk", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "실적표에 숫자로", "at": "+0.2", "thought": True})
sh("counter", ["3월 마지막 날", "한 달 만에 고점보다"], value={"from": 206000, "to": 145200, "suffix": "원", "at": "+0.3", "color": "red"}, caption="3월 31일 종가 (거래소)", icon="calendar",
   compare={"text": "고점 대비 -29.5% (계산)", "icon": "chart_down", "at": "29.5%"})
sh("walk", "이제 기아에게 필요한", set="street", time="dusk", chars=[ch("song", 0, "worried", "idle")],
   labels=[lab("다시 믿게 만들 이야기", "믿게", "gold", x=1350, y=260, size=95)])

# ── 5장
chap("2030년 170조의 약속", "5장")
sh("wide", ["4월 9일, 기아는 CEO", "기아는 이날 중장기"], set="board", time="day", tag="2026년 4월 9일",
   chars=[ch("song", 760, "confident", "present")], lower_third={"name": "송호성", "sub": "기아 사장 · 대표이사 (DART)", "at": "+0.4"},
   labels=[lab("CEO 인베스터 데이", "+0.3", "gold", x=1350, y=240, size=90)])
sh("icon", ["2030년 판매 목표는", "그 가운데 전기차가"], icons=[{"name": "car", "text": "413만 대", "label": "2030년 판매 목표 (DART)", "at": "+0.2"}, {"name": "bulb", "text": "100만", "label": "전기차", "at": "전기차가"}, {"name": "coins", "text": "115만", "label": "하이브리드", "at": "하이브리드가"}])
sh("chart", ["매출 목표는 2028년", "영업이익 목표는 2028년"], board="chalk", chart={"type": "bar", "values": [1141, 1223, 1500, 1700], "labels": ["2025 실제", "2026 목표", "2028 목표", "2030 목표"], "suffix": "천억", "title": "매출 (DART, 천억 원)", "show_values": True, "highlight": 3, "trend": "up", "at": "+0.3"},
   labels=[lab("영업이익 2030년 17조 (DART)", "17조", "gold")])
sh("counter", ["영업이익률로는 2030년", "그리고 2026년부터 5년"], value={"from": 0, "to": 49, "suffix": "조 원", "at": "+0.3", "color": "gold"}, caption="2026~2030 투자 계획 (DART)", icon="factory",
   compare={"text": "2030년 이익률 10%", "icon": "target", "at": "+0.2"})
sh("versus", "지난해 9조 원 대", colors=["#E6E6E6", "#D8F0D8"], left={"who": "an1", "title": "2025년 이익 9.1조 (DART)", "emotion": "calm", "pose": "hold", "at": "+0.3"},
   right={"who": "song", "title": "2030년 목표 17조 (DART)", "emotion": "excited", "pose": "celebrate", "at": "두"})
hok("다섯 번째", "다섯 번째 '혹'")
sh("counter", "그런데 그날 기아 주가는 5.46%", value={"from": 159200, "to": 150500, "suffix": "원", "at": "+0.3", "color": "red"}, caption="4월 9일 종가 (거래소)", icon="chart_down",
   compare={"text": "하루 -5.46%", "icon": "warning", "at": "+0.4"}, stamp={"text": "-5.46%", "at": "5.46%", "color": "red"})
sh("closeup", ["큰 약속을 들은 날", "약속보다 당장의"], who="m1", side="right", set="home", time="day", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "약속보다 숫자", "at": "약속보다", "thought": True})
sh("table", ["그 당장의 숫자는", "매출은 29조"], items=[{"type": "receipt", "title": "2026년 1분기 (DART)", "rows": [["매출", "29조 5,019억"], ["증가", "+5.3%"]], "text": "4월 24일", "at": "+0.2"}])
sh("chart", ["그런데 영업이익은 2조 2,051억", "1년 전 1분기에는"], board="white", chart={"type": "bar", "values": [30086, 22051], "labels": ["2025년 1분기", "2026년 1분기"], "suffix": "억", "title": "1분기 영업이익 (DART)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"},
   labels=[lab("-26.7%", "26.7%", "red", size=120)], stamp={"text": "-26.7%", "at": "26.7%", "color": "red"})
sh("closeup", "관세가 줄면 이익이 돌아온다던", who="an1", side="left", set="office", time="dusk", emotion="worried", pose="shrug",
   labels=[lab("계산이 안 맞았다", "맞지", "red", x=1350, y=860, size=100)])
sh("counter", ["그날 주가는 3.16%", "그리고 한 달도 안 돼"], value={"from": 158400, "to": 153400, "suffix": "원", "at": "+0.3", "color": "red"}, caption="4월 24일 종가 (거래소)", icon="calendar",
   compare={"text": "하루 -3.16%", "icon": "chart_down", "at": "+0.4"})

# ── 6장
chap("대표 자리가 바뀌다", "6장")
sh("table", ["5월 11일, 기아는 대표이사", "그때까지 기아는"], items=[{"type": "letter", "title": "대표이사 변경 (DART, 5/11)", "text": "송호성 · 최준영 각자 대표", "at": "+0.2"}])
sh("wide", "최준영 대표가 사임하면서", set="office", era="modern", wall="blue", time="day",
   chars=[ch("choi", 640, "calm", "wave", exit="left"), ch("song", 1250, "neutral", "idle")],
   labels=[lab("최준영 사임 → 송호성 단독 (DART)", "+0.4", "cream", x=960, y=230, size=80)])
sh("wide", ["두 달 뒤인 7월 8일", "이날 이사회는 송민수"], set="board", time="day", tag="2026년 7월 8일",
   chars=[ch("minsoo", 760, "confident", "present", enter="left")], lower_third={"name": "송민수", "sub": "새 각자 대표 (DART)", "at": "송민수"},
   labels=[lab("임시주주총회 (DART)", "+0.3", "gold", x=1350, y=240, size=90)])
sh("icon", ["송민수 대표는 국내 생산을", "그 전에는 화성"], icons=[{"name": "factory", "label": "국내생산담당 (DART)", "at": "+0.2"}, {"name": "warning", "label": "안전보건 최고책임자 (DART)", "at": "안전보건"}, {"name": "building", "label": "전) 화성 공장장 (DART)", "at": "화성"}])
sh("closeup", ["공장을 가장 잘 아는", "그러나 시장의 눈은"], who="minsoo", side="right", set="office", time="day", emotion="confident", pose="explain",
   labels=[lab("시장의 눈은 이익에", "이익에", "gold", x=600, y=860, size=95)])
sh("table", ["7월 24일, 기아는 2분기", "분기 기준 역대"], items=[{"type": "receipt", "title": "2026년 2분기 (DART)", "rows": [["매출", "33조 371억"], ["증가", "+12.6%"]], "text": "분기 최대 (보도)", "at": "+0.2", "ring_at": "역대"}])
sh("chart", ["영업이익은 2조 6,286억", "회사는 해외 전기차"], board="chalk", chart={"type": "bar", "values": [27648, 26286], "labels": ["2025년 2분기", "2026년 2분기"], "suffix": "억", "title": "2분기 영업이익 (DART)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"},
   labels=[lab("-4.9% · EV 가격 경쟁 (보도)", "4.9%", "red")])
hok("여섯 번째", "여섯 번째 '혹'")
sh("counter", ["그날 기아 주가는 하루에 12.88%", "종가는 13만 500원"], value={"from": 149800, "to": 130500, "suffix": "원", "at": "+0.3", "color": "red"}, caption="7월 24일 종가 (거래소)", icon="chart_down",
   compare={"text": "하루 -12.88%", "icon": "warning", "at": "+0.4"}, stamp={"text": "-12.88%", "at": "12.88%", "color": "red"})
sh("versus", "매출이 사상 최대였던 날", colors=["#D8F0D8", "#F6C7B6"], left={"who": "emp", "title": "분기 매출 최대", "emotion": "excited", "pose": "celebrate", "at": "+0.3"},
   right={"who": "m1", "title": "주가 -12.88%", "emotion": "shocked", "pose": "facepalm", "at": "두"})
sh("chart", ["상반기 누적 영업이익은", "목표 10조 2,000억"], board="white", chart={"type": "bar", "values": [48337, 102000], "labels": ["상반기 실제", "연간 목표"], "suffix": "억", "title": "영업이익 (DART)", "show_values": True, "highlight": 0, "at": "+0.3"},
   labels=[lab("-16.3% · 목표의 절반 못 미침 (계산)", "절반에", "red")])
sh("walk", "남은 기대는 하반기", set="street", time="dusk", chars=[ch("an1", 0, "thinking", "idle")],
   labels=[lab("기대는 3분기로", "3분기", "gold", x=1350, y=260, size=100)])

# ── 7장
chap("기대보다 25% 낮았던 3분기", "7장")
sh("table", ["10월 30일, 기아는 3분기", "매출은 31조"], items=[{"type": "receipt", "title": "2026년 3분기 (DART)", "rows": [["매출", "31조 5,974억"], ["증가", "+10.1%"]], "text": "10월 30일", "at": "+0.2"}])
sh("counter", ["영업이익은 1조 8,183억", "숫자만 보면"], value={"from": 0, "to": 18183, "suffix": "억 원", "at": "+0.3", "color": "green"}, caption="3분기 영업이익 (DART)", icon="chart_up",
   compare={"text": "1년 전보다 +24.3%", "icon": "chart_up", "at": "24.3%"})
sh("chart", ["그런데 바로 앞 2분기와", "올해 목표 8.3%보다"], board="chalk", chart={"type": "bar", "values": [8.0, 5.8, 8.3], "labels": ["2분기", "3분기", "올해 목표"], "suffix": "%", "title": "영업이익률 (DART 계산)", "show_values": True, "highlight": 1, "at": "+0.3"},
   labels=[lab("직전 분기보다 -30.8% (DART)", "30.8%", "red")])
hok("일곱 번째", "일곱 번째 '혹'")
sh("chart", ["증권가가 기대한 3분기", "실제 숫자는 그보다"], board="white", chart={"type": "bar", "values": [24417, 18183], "labels": ["증권가 기대 (보도)", "실제 (DART)"], "suffix": "억", "title": "3분기 영업이익", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"},
   labels=[lab("-25.5% (보도)", "25.5%", "red", size=120)], stamp={"text": "-25.5%", "at": "25.5%", "color": "red"})
sh("counter", ["1년 전보다 늘어난 이유는", "관세율이 25%에서"], value={"from": 0, "to": 5300, "suffix": "억 원", "at": "+0.3", "color": "green"}, caption="관세 25% → 15% 효과 (보도)", icon="coins")
sh("versus", ["그런데 줄어든 관세만큼", "재료비가 3,680억"], colors=["#D8F0D8", "#F6C7B6"], left={"who": "an1", "title": "관세 아낀 돈 +5,300억", "emotion": "smile", "pose": "explain", "at": "+0.3"},
   right={"who": "m1", "title": "재료비 3,680억 + 중동 2,090억", "emotion": "worried", "pose": "stressed", "at": "재료비가"})
sh("counter", ["두 숫자를 더하면", "관세에서 아낀 돈이"], value={"from": 0, "to": 5770, "suffix": "억 원", "at": "+0.3", "color": "red"}, caption="재료비 + 중동 (계산)", icon="warning",
   stamp={"text": "상쇄", "at": "빠져나간", "color": "red"})
sh("closeup", ["3월의 전쟁이 남긴", "전기차를 팔기 위한"], who="m1", side="left", set="home", time="night", emotion="thinking", pose="point",
   labels=[lab("전쟁 숙제 + 인센티브 (보도)", "인센티브", "red", x=1350, y=860, size=85)])
sh("counter", ["그날 기아 주가는 11.73%", "10만 원 아래로"], value={"from": 108300, "to": 95600, "suffix": "원", "at": "+0.3", "color": "red"}, caption="10월 30일 종가 (거래소)", icon="chart_down",
   compare={"text": "하루 -11.73% · 10만 원 아래", "icon": "warning", "at": "+0.4"}, stamp={"text": "-11.73%", "at": "11.73%", "color": "red"})
sh("icon", ["그래도 좋은 숫자는", "서유럽에서 파는 차"], icons=[{"name": "trophy", "text": "36.8%", "label": "국내 점유율 · 분기 최고 (보도)", "at": "+0.2"},
   {"name": "car", "text": "+118%", "label": "미국 하이브리드 6만 9천 대 (보도)", "at": "하이브리드"}, {"name": "bulb", "text": "43.2%", "label": "서유럽 전기차 비중 (보도)", "at": "서유럽에서"}])
sh("closeup", "차는 잘 팔렸지만", who="m1", side="right", set="home", time="dusk", emotion="worried", pose="think",
   bubble={"who": "m1", "text": "한 대당 남는 돈 ↓", "at": "+0.2", "thought": True})
sh("table", ["회사는 컨퍼런스콜에서", "중동 분쟁의 영향은 적어도"], items=[{"type": "newspaper", "title": "컨퍼런스콜 (보도)", "text": "4분기 이익률도 3분기 수준 · 중동 영향 연말까지", "at": "+0.2", "ring_at": "4분기"}])

# ── 8장
chap("8만 6,400원의 바닥", "8장")
sh("closeup", "3분기 발표 뒤에도", who="m1", side="left", set="home", time="night", emotion="tired", pose="stressed")
sh("counter", ["11월 23일, 기아 주가는 8만", "2월 장중 고점 21만"], value={"from": 95600, "to": 86400, "suffix": "원", "at": "+0.3", "color": "red"}, caption="11월 23일 · 올해 최저 종가 (거래소)", icon="chart_down",
   compare={"text": "장중 8만 3,800원 · 고점 대비 -60%+ (계산)", "icon": "warning", "at": "장중에는"}, stamp={"text": "바닥", "at": "가장", "color": "red"})
hok("여덟 번째", "여덟 번째 '혹'")
sh("counter", ["바로 다음 날인 11월 24일", "종가는 9만 5,600원, 3분기"], value={"from": 86400, "to": 95600, "suffix": "원", "at": "+0.3", "color": "green"}, caption="11월 24일 종가 (거래소)", icon="chart_up",
   compare={"text": "하루 +10.65% · 10/30 종가와 같은 값", "icon": "calendar", "at": "+0.4"}, stamp={"text": "+10.65%", "at": "10.65%", "color": "green"})
sh("skyline", ["이날 코스피는 하루에 6%", "기아만의 소식이라기보다"], time="day", tag="2026년 11월 24일", labels=[lab("코스피 하루 +6% (보도)", "6%", "green", size=110), lab("시장 전체가 오른 날", "시장", "cream", y=420)])
sh("table", ["12월 1일, 기아는 11월", "9개월 연속"], items=[{"type": "letter", "title": "11월 판매 (회사 발표)", "text": "27만 8,180대 · +6.0% · 9개월 연속 증가", "at": "+0.2", "ring_at": "27만"}])
sh("counter", "1월부터 11월까지 누적 판매는", value={"from": 0, "to": 3048973, "suffix": "대", "at": "+0.3", "color": "gold"}, caption="1~11월 누적 판매 +5.2% (회사)", icon="car")
sh("icon", "가장 많이 팔린 차는", icons=[{"name": "trophy", "text": "5만 3,870대", "label": "스포티지 · 11월 (회사)", "at": "+0.2"}])
sh("chart", ["판매 목표 335만 대까지", "11월보다 많았던"], board="chalk", chart={"type": "bar", "values": [291219, 278180, 301027], "labels": ["10월 실제", "11월 실제", "12월 필요"], "suffix": "대", "title": "월 판매 (DART·회사, 필요는 계산)", "show_values": True, "highlight": 2, "trend": "up", "at": "+0.3"},
   labels=[lab("목표까지 약 30만 1,000대 (계산)", "남은", "gold")])
sh("closeup", ["차를 파는 쪽에서는", "그런데 주가는 왜"], who="m1", side="right", set="home", time="dusk", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "그런데 왜 반토막?", "at": "그런데", "thought": True})
sh("icon", "이제 그 답을", icons=[{"name": "target", "label": "답을 숫자로", "at": "+0.2"}])

# ── 9장
chap("지금 주가에 걸린 변수", "9장")
sh("counter", ["12월 14일, 기아 주가는 9만 9,400원", "2월 26일 최고 종가"], value={"from": 206000, "to": 99400, "suffix": "원", "at": "+0.3", "color": "red"}, caption="2026년 12월 14일 종가 (거래소)", icon="calendar",
   compare={"text": "최고 종가 대비 -51.7% (계산)", "icon": "chart_down", "at": "51.7%"})
sh("chart", "올해 첫 거래일 종가", board="white", chart={"type": "bar", "values": [120600, 206000, 86400, 99400], "labels": ["1/2 첫날", "2/26 최고", "11/23 최저", "12/14"], "suffix": "원", "title": "기아 종가 (거래소)", "show_values": True, "highlight": 3, "at": "+0.3"},
   labels=[lab("첫 거래일보다 -17.6% (계산)", "17.6%", "red")])
sh("icon", ["상장 주식 수로 계산한", "회사가 가진 순자산보다"], icons=[{"name": "moneybag", "text": "38.8조", "label": "시가총액 (계산)", "at": "+0.2"}, {"name": "book", "text": "0.63배", "label": "PBR (계산 · 주당순자산 다음 금융)", "at": "PBR은"}])
hok("아홉 번째", "아홉 번째 '혹'")
sh("counter", ["지난해 배당 6,800원을", "다만 올해 배당은"], value={"from": 0, "to": 6.8, "suffix": "%", "at": "+0.3", "color": "gold"}, caption="지난해 배당 ÷ 12/14 종가 (계산)", icon="coins",
   compare={"text": "올해 배당은 미정", "icon": "hourglass", "at": "다만"})
sh("table", "지난해에는 1월 28일에", items=[{"type": "letter", "title": "지난해 일정 (DART)", "text": "1월 28일 배당 공시", "at": "+0.2"}])
sh("list", "첫 번째 변수는 4분기", number=1, text="4분기 이익", who="m1", emotion="thinking", badge="gold")
sh("chart", ["올해 목표 영업이익은", "목표를 채우려면 4분기에만"], board="chalk", chart={"type": "bar", "values": [22051, 26286, 18183, 35481], "labels": ["1분기", "2분기", "3분기", "4분기 필요"], "suffix": "억", "title": "영업이익 (DART · 필요는 계산)", "show_values": True, "highlight": 3, "at": "+0.3"},
   labels=[lab("4분기에만 3조 5,481억 (계산)", "4분기에만", "red")], stamp={"text": "3.5조", "at": "4분기에만", "color": "red"})
sh("versus", ["올해 가장 많이 번", "목표에 못 미칠"], colors=["#E6E6E6", "#F6C7B6"], left={"who": "an1", "title": "최대 분기 2조 6,286억", "emotion": "calm", "pose": "explain", "at": "+0.3"},
   right={"who": "m1", "title": "4분기 필요 3조 5,481억", "emotion": "worried", "pose": "stressed", "at": "회사는"})
sh("list", ["두 번째 변수는 배당", "올해 계획에는 자사주"], number=2, text="배당", who="m1", emotion="worried", badge="sky")
sh("table", ["배당 성향 35%가", "내년 1월 말쯤"], items=[{"type": "receipt", "title": "배당 성향 35% (DART)", "rows": [["이익 ↓", "배당 ↓ 가능"]], "text": "1월 결산 공시", "at": "+0.2", "ring_at": "1월"}])
sh("list", "세 번째 변수는 미국과 중동", number=3, text="미국 · 중동", who="m1", emotion="confident", badge="red")
sh("map", ["미국 관세는 15%로", "중동 분쟁의 영향은 올해 말까지"], places=[{"name": "미국 · 관세 15% · 할인 경쟁", "x": 420, "y": 560}, {"name": "중동 · 분쟁 영향", "x": 1180, "y": 600}, {"name": "한국", "x": 1520, "y": 520}], vehicle="car", at="+0.3")
sh("title", "체크할 숫자 세 가지", text="체크할 숫자 3")
sh("counter", "첫째, 4분기 영업이익", value={"from": 0, "to": 35481, "suffix": "억 원", "at": "+0.3", "color": "gold"}, caption="① 4분기 목표 역산 (계산)", icon="target")
sh("counter", "둘째, 1월 결산에서", value={"from": 0, "to": 6800, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="② 지난해 배당과 비교 (DART)", icon="coins")
sh("counter", "셋째, 12월 판매가", value={"from": 0, "to": 3350000, "suffix": "대", "at": "+0.3", "color": "gold"}, caption="③ 연간 판매 목표 (DART)", icon="car")
sh("versus", ["정리하면 이렇습니다", "매출도 1년 전보다"], colors=["#D8F0D8", "#D8F0D8"], left={"who": "emp", "title": "판매 ↑", "emotion": "happy", "pose": "celebrate", "at": "+0.3"},
   right={"who": "an1", "title": "매출 ↑", "emotion": "smile", "pose": "explain", "at": "매출도"})
sh("closeup", "그런데 한 대를 팔아", who="m1", side="left", set="home", time="night", emotion="thinking", pose="think",
   labels=[lab("남기는 돈 ↓ · 기대는 꺼졌다", "꺼졌습니다", "red", x=1350, y=860, size=85)])
sh("map", "20만 원과 9만 9,400원 사이의", places=[{"name": "2026.02.26 20만 6,000원", "x": 520, "y": 560}, {"name": "2026.12.14 9만 9,400원", "x": 1350, "y": 620}], vehicle="car", at="+0.3")
sh("closeup", "내년 숙제는", who="m1", side="left", set="home", time="dusk", emotion="calm", pose="explain",
   stamp={"text": "많이 남기기", "at": "남기는", "color": "red"})
sh("wide", ["이 영상은 투자 권유가", "다음 편에서 또"], set="office", era="modern", wall="cream", time="day",
   chars=[ch("cust", 600, "smile", "wave"), ch("m1", 960, "happy", "wave"), ch("emp", 1320, "smile", "celebrate")],
   labels=[lab("구독 · 좋아요", "구독과", "lime", x=960, y=230, size=130), lab("출처는 설명란", "출처는", "cream", x=960, y=420)],
   polaroid={"at": "출처는", "who": "cust", "caption": "20만 원에서 9만 9,400원까지"})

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

story = {"title": "기아_20만원반토막_v2", "mood": "dramatic", "pattern": 4,
  "pattern_info": {"name": "기아", "question": "20만 원 찍고 반토막, 기아 주가는 왜?"},
  "cast": {
    "song": {"skin": "light", "outfit": "suit", "color": "#2F3540", "shirt": "#F2F2F2", "tie": "#05141F", "hair": "short", "hair_col": "#3A3530", "glasses": True},
    "choi": {"skin": "fair", "outfit": "suit", "color": "#3A4A5A", "shirt": "#F2F2F2", "tie": "#8C2F2F", "hair": "slick", "hair_col": "#2A2420"},
    "minsoo": {"skin": "light", "outfit": "suit", "color": "#44403A", "shirt": "#E8E8E8", "tie": "#5A6E8C", "hair": "short", "hair_col": "#2A2420"},
    "an1": {"skin": "fair", "outfit": "suit", "color": "#5A4A3A", "shirt": "#E8E8E8", "tie": "#C8A040", "hair": "bun", "hair_col": "#2A2420", "glasses": True},
    "m1": {"skin": "fair", "outfit": "hoodie", "color": "#5E8C6A", "hair": "curly", "hair_col": "#3A2C22"},
    "cust": {"skin": "fair", "outfit": "hoodie", "color": "#E39A3B", "hair": "long", "hair_col": "#2A2420"},
    "emp": {"skin": "light", "outfit": "sweater", "color": "#2E7D4F", "hair": "short", "hair_col": "#3A2C22"}},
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
