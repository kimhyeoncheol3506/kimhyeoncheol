#!/usr/bin/env python3
"""삼성생명 '반년 만에 3배, 다시 절반' v2 스토리보드 (CEO 시리즈 39편, 질문형 제목, 36편 엔씨 방식 + 모션 강화).
구조: 보험사의 진짜 재산(삼성전자 8.41%) → 10%의 벽(3/19 금산법 매각) → 전쟁의 이틀 → 삼성전자가 뛰면(5월)
→ 49만 7,000원의 꼭대기(6/19) → 2분기·7/31 +18%·8/24 -13% → 3분기 투자이익 → 미국 보험사 인수설(12/31 재공시) → 변수.
실존 인물은 등장시키지 않는다(일반 퍼펫). 로고·상표 재현 없음. 장면은 대본 낱말(A)로 찾는다.
모션 강화(12/15): whip 전환 확대, 모든 장면 카메라 줌·이동·기울기, 카운트업, stamp(화면 흔들림+쿵)."""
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
sh("skyline", ["보험 회사 주가가", "삼성생명은 올해"], time="night", tag="2026년 · 삼성생명", labels=[lab("반년 만에 3배?", "+0", "gold", size=130)])
sh("counter", ["올해 첫 거래일", "반년도 안 돼"], value={"from": 156300, "to": 497000, "suffix": "원", "at": "+0.3", "color": "green"}, caption="1/2 → 6/19 종가 (거래소)", icon="chart_up",
   compare={"text": "3.2배 (계산)", "icon": "trophy", "at": "3.2배가"}, stamp={"text": "3.2배", "at": "3.2배가", "color": "green"})
sh("counter", ["그런데 12월 14일 종가는", "꼭대기에서 48.3%"], value={"from": 497000, "to": 257000, "suffix": "원", "at": "+0.3", "color": "red"}, caption="12월 14일 종가 (거래소)", icon="chart_down",
   compare={"text": "꼭대기 대비 -48.3% (계산)", "icon": "warning", "at": "48.3%"}, stamp={"text": "-48.3%", "at": "48.3%", "color": "red"})
sh("closeup", ["보험이 갑자기", "아닙니다"], who="m1", side="right", set="home", time="night", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "보험이 3배 팔렸나?", "at": "+0.2", "thought": True})
sh("wide", "이 회사 주가를 움직인 건", set="office", era="modern", wall="cream", time="day", chars=[ch("an1", 760, "confident", "point")],
   labels=[lab("다른 회사 주식", "다른", "gold", x=1350, y=240, size=110)])
sh("list", ["오늘은 삼성생명이", "10%의 벽"], number=1, text="10% · 전쟁 · 꼭대기 · 인수설", who="m1", emotion="confident", badge="red")
sh("icon", "끝에는 지금 이 회사", icons=[{"name": "target", "label": "지금 주가에 걸린 변수", "at": "+0.2"}, {"name": "chart_up", "label": "숫자로 정리", "at": "숫자로"}])

# ── 1장
chap("보험사의 진짜 재산", "1장")
sh("wide", ["삼성생명은 국내 생명보험", "사람들이 낸 보험료를"], set="office", era="modern", wall="blue", time="day",
   chars=[ch("cust", 640, "smile", "hold"), ch("emp", 1250, "smile", "explain")], labels=[lab("생명보험 회사", "+0.3", "gold", x=960, y=230, size=110)])
sh("table", "그 사이 모인 돈은", items=[{"type": "receipt", "title": "보험료 → 투자", "rows": [["채권", "○"], ["주식", "○"]], "text": "굴린다", "at": "+0.2"}])
sh("versus", ["그래서 생명보험 회사는", "보통은 보험 이익이"], colors=["#D8F0D8", "#FFF3D6"], left={"who": "emp", "title": "보험 이익", "emotion": "smile", "pose": "explain", "at": "+0.3"},
   right={"who": "an1", "title": "투자 이익", "emotion": "confident", "pose": "point", "at": "다른"})
sh("closeup", ["그 투자 가운데 아주 큰", "바로 삼성전자 주식입니다"], who="m1", side="left", set="home", time="day", emotion="shocked", pose="point",
   labels=[lab("삼성전자 주식", "삼성전자", "gold", x=1350, y=860, size=110)])
sh("counter", ["올해 3월, 삼성생명은 삼성전자 주식 4억", "삼성전자 전체 주식의 8.41%"], value={"from": 0, "to": 8.41, "suffix": "%", "at": "+0.3", "color": "gold", "short": True}, caption="삼성전자 지분율 · 4억 9,766만 주 (DART)", icon="handshake")
sh("counter", "삼성전자 주가가 1만 원", value={"from": 0, "to": 49766, "suffix": "억 원", "at": "+0.3", "color": "green"}, caption="삼성전자 1만 원 오를 때 지분 값 변화 (계산)", icon="coins",
   stamp={"text": "1만 원 = 5조", "at": "+1.2", "color": "gold"})
hok("첫 번째", "첫 번째 '혹'")
sh("versus", "삼성생명 주가는 보험 실적보다", colors=["#E6E6E6", "#D8F0D8"], left={"who": "emp", "title": "보험 실적", "emotion": "calm", "pose": "idle", "at": "+0.3"},
   right={"who": "an1", "title": "삼성전자 주가", "emotion": "excited", "pose": "point", "at": "삼성전자"})
sh("table", ["올해 1월 29일, 삼성생명은 지난해", "2025년 연결 순이익은"], items=[{"type": "receipt", "title": "2025년 (DART)", "rows": [["연결", "순이익"], ["", "2조 3,028억"]], "text": "잠정", "at": "+0.2"}])
sh("icon", ["주당 배당금은 5,300원", "배당금 총액은"], icons=[{"name": "coins", "text": "5,300원", "label": "주당 배당 (DART)", "at": "+0.2"}, {"name": "moneybag", "text": "9,517억", "label": "배당금 총액 (DART)", "at": "총액은"}])
sh("chart", ["1년 전 8,081억", "시가배당률은 3.3%"], board="chalk", chart={"type": "bar", "values": [8081, 9517], "labels": ["2024년", "2025년"], "suffix": "억", "title": "배당금 총액 (DART)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"},
   labels=[lab("+17.8% · 배당 성향 41.3% (DART)", "41.3%", "green")])
sh("counter", ["그날 주가는 19만 2,000원", "삼성전자가 오르기 시작하던"], value={"from": 156300, "to": 192000, "suffix": "원", "at": "+0.3", "color": "green"}, caption="1월 29일 종가 (거래소)", icon="chart_up",
   compare={"text": "연초보다 +22.8% (계산)", "icon": "calendar", "at": "22.8%"})
sh("walk", "그리고 한 달 뒤, 삼성생명은", set="street", time="dusk", chars=[ch("an1", 0, "thinking", "idle")],
   labels=[lab("그 주식을 판다?", "팔겠다고", "red", x=1350, y=260, size=110)])

# ── 2장
chap("10%의 벽", "2장")
sh("table", ["3월 19일, 삼성생명은 삼성전자 주식 624만", "판 뒤 지분율은"], items=[{"type": "letter", "title": "타법인주식 처분결정 (DART)", "text": "624만 4,658주 · 약 1조 3,020억 → 지분 8.41%", "at": "+0.2", "ring_at": "1조"}])
sh("table", ["이유는 한 줄이었습니다", "금융산업의 구조개선에"], items=[{"type": "letter", "title": "처분 목적 (DART)", "text": "금산법 위반 위험 사전 해소", "at": "+0.2", "stamp": {"text": "금산법", "at": "금융산업의"}}])
sh("wide", ["이 법은 줄여서", "금융 계열사가 같은 그룹의"], set="board", time="day", chars=[ch("an1", 760, "confident", "present")],
   labels=[lab("금융 계열사 → 비금융 계열사 10%까지", "10%", "red", x=1350, y=240, size=80)], stamp={"text": "10%의 벽", "at": "10%", "color": "red"})
sh("icon", "삼성생명과 삼성화재는", icons=[{"name": "building", "label": "삼성생명", "at": "+0.2"}, {"name": "building", "label": "삼성화재", "at": "삼성화재는"}, {"name": "laptop", "label": "삼성전자 주식", "at": "삼성전자"}])
hok("두 번째", "두 번째 '혹'")
sh("closeup", "삼성생명은 주식을 한 주도", who="m1", side="right", set="home", time="day", emotion="shocked", pose="facepalm",
   bubble={"who": "m1", "text": "안 샀는데 지분이 오른다?", "at": "+0.2", "thought": True})
sh("table", ["삼성전자가 자기 주식", "전체 주식 수가 줄면"], items=[{"type": "newspaper", "title": "삼성전자 자사주 소각 (보도)", "text": "7,336만 주 · 상반기 안에", "at": "+0.2", "ring_at": "7,336만"}])
sh("chart", "삼성생명 지분율은 8.51%", board="white", chart={"type": "bar", "values": [8.51, 8.62], "labels": ["소각 전", "소각 뒤 (팔지 않으면)"], "suffix": "%", "title": "삼성생명의 삼성전자 지분율 (보도)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"})
sh("icon", ["그래서 미리 판 겁니다", "삼성화재도 같은 날"], icons=[{"name": "handshake", "text": "1조 3,020억", "label": "삼성생명 (DART)", "at": "+0.2"}, {"name": "handshake", "text": "약 2,275억", "label": "삼성화재 (보도)", "at": "삼성화재도"}])
sh("counter", ["그날 삼성생명 주가는 1.91%", "다음 날, 매각이 끝난"], value={"from": 235000, "to": 230500, "suffix": "원", "at": "+0.3", "color": "red"}, caption="3월 19일 종가 (거래소)", icon="calendar",
   compare={"text": "3/20 매각일 23만 1,500원", "icon": "calendar", "at": "다음"})
sh("closeup", ["팔았다는 사실보다", "그런데 그 무렵"], who="an1", side="left", set="office", time="dusk", emotion="thinking", pose="explain",
   labels=[lab("남은 지분의 값", "남은", "gold", x=1350, y=860, size=100)])

# ── 3장
chap("전쟁의 이틀", "3장")
sh("counter", ["2월 25일, 삼성생명은 하루에 9.82%", "같은 날 삼성전자는"], value={"from": 224000, "to": 246000, "suffix": "원", "at": "+0.3", "color": "green"}, caption="2월 25일 종가 (거래소)", icon="chart_up",
   compare={"text": "하루 +9.82% · 삼성전자 20만 3,500원", "icon": "laptop", "at": "+0.4"})
sh("skyline", ["그리고 일주일 뒤", "3월 4일 하루에만 코스피는"], time="night", tag="2026년 3월 3~4일 (보도)", labels=[lab("미국·이란 전쟁 소식", "+0.2", "red", size=110), lab("코스피 하루 -12%+ (보도)", "12%", "red", y=420)],
   stamp={"text": "패닉", "at": "12%", "color": "red"})
sh("chart", ["3월 3일 첫날", "삼성생명도 10.84%"], board="chalk", chart={"type": "bar", "values": [9.88, 3.7, 11.74, 10.84], "labels": ["3/3 삼성전자", "3/3 삼성생명", "3/4 삼성전자", "3/4 삼성생명"], "suffix": "%", "title": "하루 하락률 (거래소)", "show_values": True, "highlight": 3, "trend": "down", "at": "+0.3"},
   stamp={"text": "-10.84%", "at": "10.84%", "color": "red"})
hok("세 번째", "세 번째 '혹'")
sh("versus", ["두 회사가 하루에", "보험 회사가 반도체"], colors=["#F6C7B6", "#F6C7B6"], left={"who": "an1", "title": "삼성전자 -11.74%", "emotion": "shocked", "pose": "facepalm", "at": "+0.3"},
   right={"who": "emp", "title": "삼성생명 -10.84%", "emotion": "shocked", "pose": "facepalm", "at": "보험"})
sh("chart", ["3월 5일에는 반대로", "사흘 동안 두 회사는"], board="white", chart={"type": "bar", "values": [11.27, 8.35], "labels": ["삼성전자", "삼성생명"], "suffix": "%", "title": "3월 5일 등락률 (거래소)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"})
sh("closeup", "그러나 전쟁의 충격은", who="m1", side="left", set="home", time="day", emotion="calm", pose="think")
sh("chart", ["3월 18일, 삼성전자는", "매각을 발표하기 바로"], board="chalk", chart={"type": "bar", "values": [7.53, 8.29], "labels": ["삼성전자", "삼성생명"], "suffix": "%", "title": "3월 18일 등락률 (거래소)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"})
sh("walk", "이제 반도체 바람이", set="street", time="day", chars=[ch("an1", 0, "excited", "idle")],
   labels=[lab("반도체 바람", "반도체", "gold", x=1350, y=260, size=110)])

# ── 4장
chap("삼성전자가 뛰면", "4장")
sh("chart", ["5월 6일, 삼성전자는 하루에 14.41%", "삼성생명은 12.45%"], board="white", chart={"type": "bar", "values": [14.41, 12.45], "labels": ["삼성전자 26.6만", "삼성생명 29.8만"], "suffix": "%", "title": "5월 6일 (거래소)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"},
   labels=[lab("반도체 기대 (보도)", "반도체", "gold")], stamp={"text": "+12.45%", "at": "12.45%", "color": "green"})
sh("versus", ["이날 삼성생명 시가총액이", "보험 회사가 은행"], colors=["#D8F0D8", "#E6E6E6"], left={"who": "emp", "title": "삼성생명 시총", "emotion": "excited", "pose": "celebrate", "at": "+0.3"},
   right={"who": "an1", "title": "신한지주 시총 (추월, 보도)", "emotion": "shocked", "pose": "idle", "at": "은행"})
sh("table", ["5월 14일, 삼성생명은 1분기", "1분기 연결 순이익은"], items=[{"type": "receipt", "title": "2026년 1분기 (DART)", "rows": [["순이익", "1조 2,036억"]], "text": "5월 14일", "at": "+0.2"}])
sh("counter", ["1년 전보다 89.5%", "매출도 14조"], value={"from": 0, "to": 89.5, "suffix": "%", "at": "+0.3", "color": "green"}, caption="1분기 순이익 증가율 (DART)", icon="chart_up",
   compare={"text": "매출 14조 7,194억 +75% (DART)", "icon": "moneybag", "at": "매출도"}, stamp={"text": "+89.5%", "at": "+1.0", "color": "green"})
sh("counter", "그날 주가는 7.84%", value={"from": 306000, "to": 330000, "suffix": "원", "at": "+0.3", "color": "green"}, caption="5월 14일 종가 (거래소)", icon="calendar")
hok("네 번째", "네 번째 '혹'")
sh("chart", ["5월 21일, 삼성생명은 하루에 13.78%", "삼성생명이 삼성전자보다"], board="chalk", chart={"type": "bar", "values": [8.51, 13.78], "labels": ["삼성전자", "삼성생명"], "suffix": "%", "title": "5월 21일 등락률 (거래소)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"},
   stamp={"text": "+13.78%", "at": "13.78%", "color": "green"})
sh("wide", ["증권가는 이 흐름을", "예전에는 지분 값의"], set="board", time="day", chars=[ch("an1", 760, "confident", "present")],
   lower_third={"name": "증권가 분석 (보도)", "sub": "지분 할인 축소", "at": "+0.3"}, labels=[lab("할인 ↓ = 지분 값 더 쳐 준다", "할인을", "gold", x=1350, y=240, size=80)])
sh("counter", ["6월 2일, 삼성생명은 하루에 17.07%", "같은 날 삼성전자는 3.3%"], value={"from": 410000, "to": 480000, "suffix": "원", "at": "+0.3", "color": "green"}, caption="6월 2일 종가 (거래소)", icon="chart_up",
   compare={"text": "+17.07% · 삼성전자는 +3.3%", "icon": "laptop", "at": "+0.4"}, stamp={"text": "+17.07%", "at": "17.07%", "color": "green"})

# ── 5장
chap("49만 7,000원의 꼭대기", "5장")
sh("table", ["6월 11일, 한 매체는", "연초 이후 134%"], items=[{"type": "newspaper", "title": "6월 11일 보도", "text": "시총, 삼성전자 지분 가치 턱밑 · 연초 이후 +134%", "at": "+0.2", "ring_at": "134%"}])
sh("versus", "더 간다는 쪽과 과열", colors=["#D8F0D8", "#F6C7B6"], left={"who": "an1", "title": "더 간다", "emotion": "excited", "pose": "point", "at": "+0.3"},
   right={"who": "m1", "title": "과열", "emotion": "worried", "pose": "stressed", "at": "과열이라는"})
sh("table", ["과열을 걱정하는 쪽이", "시장에서는 이를"], items=[{"type": "contract", "title": "보험업법 개정안 (보도)", "text": "계열사 주식: 산 값 → 지금 값", "at": "+0.2", "ring_at": "지금"}])
sh("icon", ["이 기준이 적용되면", "이 법안은 2025년에도"], icons=[{"name": "warning", "text": "3%", "label": "총자산 대비 넘는 몫은 매각 (보도)", "at": "+0.2"}, {"name": "hourglass", "label": "2025년에도 국회 계류 (보도)", "at": "계류"}])
sh("counter", "6월 18일, 삼성전자는 36만", value={"from": 0, "to": 362500, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="삼성전자 올해 최고 종가 (거래소)", icon="trophy")
sh("counter", ["다음 날인 6월 19일, 삼성생명은 5.97%", "장중에는 51만"], value={"from": 469000, "to": 497000, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="6월 19일 · 올해 최고 종가 (거래소)", icon="trophy",
   compare={"text": "장중 51만 6,500원 (다음 금융)", "icon": "chart_up", "at": "장중에는"}, stamp={"text": "꼭대기", "at": "+1.0", "color": "gold"})
sh("closeup", ["금리가 오를 거라는", "보험사는 금리가 오르면"], who="an1", side="right", set="office", time="day", emotion="confident", pose="explain",
   labels=[lab("금리 ↑ → 보험주 ↑ (보도)", "금리가", "gold", x=600, y=860, size=95)])
hok("다섯 번째", "다섯 번째 '혹'")
sh("chart", ["6월 19일 종가로 계산한", "연초 시가총액은"], board="white", chart={"type": "bar", "values": [31.26, 99.4], "labels": ["연초", "6월 19일"], "suffix": "조", "title": "삼성생명 시가총액 (계산)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"})
sh("counter", "반년 만에 68조", value={"from": 0, "to": 68, "suffix": "조 원+", "at": "+0.3", "color": "green"}, caption="반년 새 늘어난 시가총액 (계산)", icon="moneybag",
   stamp={"text": "+68조", "at": "+1.0", "color": "green"})
sh("closeup", "그런데 이 꼭대기가", who="m1", side="left", set="home", time="night", emotion="worried", pose="think",
   labels=[lab("마지막 꼭대기", "마지막", "red", x=1350, y=860, size=110)])

# ── 6장
chap("1분기 89.5%, 2분기 -9.1%", "6장")
sh("table", ["8월 13일, 삼성생명은 2분기", "1년 전보다 9.1%"], items=[{"type": "receipt", "title": "2026년 2분기 (DART)", "rows": [["순이익", "6,899억"], ["감소", "-9.1%"]], "text": "8월 13일", "at": "+0.2", "ring_at": "9.1%"}])
sh("chart", ["1분기 1조 2,036억 원의 절반", "영업이익은 6,226억"], board="chalk", chart={"type": "bar", "values": [12036, 6899], "labels": ["1분기", "2분기"], "suffix": "억", "title": "분기 순이익 (DART)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"},
   labels=[lab("영업이익 -54.1% (DART)", "54.1%", "red")])
sh("counter", ["그날 주가는 3.64%", "6월 꼭대기보다 이미"], value={"from": 302500, "to": 291500, "suffix": "원", "at": "+0.3", "color": "red"}, caption="8월 13일 종가 (거래소)", icon="chart_down",
   compare={"text": "꼭대기 대비 -41.3% (계산)", "icon": "warning", "at": "꼭대기보다"})
sh("chart", ["그 사이 삼성전자 주가도", "삼성생명도 7월 30일"], board="white", chart={"type": "line", "values": [362500, 207000], "labels": ["6/18", "7/30"], "suffix": "원", "title": "삼성전자 종가 (거래소)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"},
   labels=[lab("-42.9% (계산)", "42.9%", "red", size=120)])
hok("여섯 번째", "여섯 번째 '혹'")
sh("chart", ["7월 31일, 삼성전자는 하루에 26.81%", "보험 회사 주가가 하루에"], board="chalk", chart={"type": "bar", "values": [26.81, 17.99], "labels": ["삼성전자", "삼성생명"], "suffix": "%", "title": "7월 31일 등락률 (거래소)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"},
   stamp={"text": "+17.99%", "at": "17.99%", "color": "green"})
sh("chart", ["그런데 8월 24일에는", "8월 21일에는"], board="white", chart={"type": "bar", "values": [7.82, 11.11, 3.87, 10.61, 8.7, 13.09], "labels": ["8/19 전자 ↓", "8/19 생명 ↓", "8/21 전자 ↑", "8/21 생명 ↑", "8/24 전자 ↓", "8/24 생명 ↓"], "suffix": "%", "title": "하루 등락 폭 (거래소)", "show_values": True, "highlight": 5, "at": "+0.3"},
   stamp={"text": "-13.09%", "at": "13.09%", "color": "red"})
sh("closeup", ["오를 때도, 떨어질 때도", "삼성전자 주가에 지렛대를"], who="m1", side="left", set="home", time="dusk", emotion="shocked", pose="point",
   labels=[lab("지렛대 단 주가", "지렛대를", "gold", x=1350, y=860, size=100)])

# ── 7장
chap("3분기, 배당이 번 돈", "7장")
sh("table", ["11월 12일, 삼성생명은 3분기", "3분기 순이익은 7,924억"], items=[{"type": "receipt", "title": "2026년 3분기 (DART)", "rows": [["순이익", "7,924억"], ["증가", "+9.6%"]], "text": "11월 12일", "at": "+0.2"}])
sh("chart", ["1월부터 9월까지 누적", "이미 지난해 1년 치"], board="chalk", chart={"type": "bar", "values": [21171, 26859, 23028], "labels": ["작년 1~9월", "올해 1~9월", "작년 1년"], "suffix": "억", "title": "순이익 (DART)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"},
   labels=[lab("+26.9% · 작년 1년 치 넘음", "넘었습니다", "green")])
hok("일곱 번째", "일곱 번째 '혹'")
sh("versus", ["누적 이익을 끌어올린 건", "반면 보험으로 번 이익은"], colors=["#D8F0D8", "#F6C7B6"], left={"who": "an1", "title": "투자이익 2조 3,990억 +40% (보도)", "emotion": "excited", "pose": "celebrate", "at": "+0.3"},
   right={"who": "emp", "title": "보험이익 1조 630억 -2.8% (보도)", "emotion": "worried", "pose": "stressed", "at": "반면"})
sh("closeup", "삼성전자가 준 배당이", who="m1", side="right", set="home", time="day", emotion="shocked", pose="facepalm",
   bubble={"who": "m1", "text": "배당 > 보험?", "at": "+0.2", "thought": True})
sh("icon", ["그래도 보험 쪽 숫자에", "9월 말 쌓아 둔"], icons=[{"name": "chart_up", "text": "2조 6,259억", "label": "신계약 CSM +14.3% (보도)", "at": "+0.2"}, {"name": "moneybag", "text": "14.3조", "label": "9월 말 보유 CSM (보도)", "at": "9월"}])
sh("counter", ["그날 주가는 1.01%", "실적은 좋았지만"], value={"from": 247500, "to": 250000, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="11월 12일 종가 (거래소)", icon="calendar",
   compare={"text": "꼭대기의 절반 근처", "icon": "hourglass", "at": "실적은"})

# ── 8장
chap("미국 보험사 인수설", "8장")
sh("table", ["9월 3일, 한 경제신문이", "삼성화재와 삼성생명이"], items=[{"type": "newspaper", "title": "9월 3일 보도", "text": "英·美 대형 보험사 인수?", "at": "+0.2"}])
sh("table", ["삼성생명은 같은 날", "미국 보험사 지분 투자를"], items=[{"type": "letter", "title": "해명 공시 (DART)", "text": "다양한 투자처 검토 · 결정된 것 없음", "at": "+0.2", "stamp": {"text": "미확정", "at": "구체적으로"}}])
sh("table", ["한 달 뒤인 10월 2일", "이번에는 3개월 안에"], items=[{"type": "letter", "title": "재공시 (DART, 10/2)", "text": "3개월 안에 다시 알림", "at": "+0.2"}])
hok("여덟 번째", "여덟 번째 '혹'")
sh("counter", ["다음 공시 예정일은", "올해의 마지막 날"], value={"from": 1, "to": 31, "suffix": "일", "at": "+0.3", "color": "gold"}, caption="다음 재공시 예정일 12월 31일 (DART)", icon="calendar",
   stamp={"text": "12/31", "at": "마지막", "color": "red"})
sh("icon", ["삼성생명은 3월 기업가치", "지급여력을 보여 주는"], icons=[{"name": "building", "label": "해외 자산운용사 투자 확대 (DART)", "at": "+0.2"}, {"name": "target", "text": "50%", "label": "중장기 주주환원율 (DART)", "at": "주주환원율은"}, {"name": "lock", "text": "180%+", "label": "킥스 비율 유지 (DART)", "at": "킥스"}])
sh("versus", "해외 투자와 주주환원", colors=["#FFF3D6", "#D8F0D8"], left={"who": "an1", "title": "해외 투자", "emotion": "thinking", "pose": "think", "at": "+0.3"},
   right={"who": "cust", "title": "주주환원", "emotion": "smile", "pose": "hold", "at": "두"})
sh("chart", ["그리고 11월, 삼성전자가", "삼성전자는 9.87% 떨어졌고"], board="chalk", chart={"type": "bar", "values": [9.78, 10.93], "labels": ["11/24 삼성생명 ↑", "11/25 삼성생명 ↓"], "suffix": "%", "title": "하루 등락 폭 (거래소)", "show_values": True, "highlight": 1, "at": "+0.3"},
   labels=[lab("11/25 코스피 -6.16% (보도) · 삼성전자 -9.87%", "6.16%", "red")], stamp={"text": "-10.93%", "at": "10.93%", "color": "red"})
sh("counter", ["그리고 닷새 뒤인 11월 30일", "하루 10% 안팎의"], value={"from": 235500, "to": 261500, "suffix": "원", "at": "+0.3", "color": "green"}, caption="11월 30일 종가 (거래소)", icon="chart_up",
   compare={"text": "+11.04% · 일주일 새 세 번", "icon": "warning", "at": "+0.4"})

# ── 9장
chap("지금 주가에 걸린 변수", "9장")
sh("counter", ["12월 14일, 삼성생명 주가는 25만", "그래도 연초 15만"], value={"from": 497000, "to": 257000, "suffix": "원", "at": "+0.3", "color": "red"}, caption="2026년 12월 14일 종가 (거래소)", icon="calendar",
   compare={"text": "꼭대기 -48.3% · 연초 +64.4% (계산)", "icon": "hourglass", "at": "그래도"})
hok("아홉 번째", "아홉 번째 '혹'")
sh("chart", ["같은 날 삼성전자 종가는", "가진 삼성전자 주식의 값보다"], board="white", chart={"type": "bar", "values": [87.3, 51.4], "labels": ["삼성전자 지분 값", "삼성생명 시가총액"], "suffix": "조", "title": "12월 14일 기준 (계산)", "show_values": True, "highlight": 1, "at": "+0.3"},
   labels=[lab("약 36조 차이 (계산)", "36조", "red", size=110)], stamp={"text": "-36조", "at": "36조", "color": "red"})
sh("closeup", "6월에는 거의 같았던", who="m1", side="left", set="home", time="dusk", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "다시 벌어진 거리", "at": "+0.2", "thought": True})
sh("table", ["다만 이 주식은 마음대로", "6월에는 그 깎는 폭이"], items=[{"type": "contract", "title": "지분 값을 깎아 보는 이유", "text": "계약자 몫 · 세금 · 지배구조", "at": "+0.2", "ring_at": "계약자"}])
sh("icon", "주가를 주당순자산으로", icons=[{"name": "book", "text": "0.74배", "label": "PBR (계산 · 주당순자산 다음 금융)", "at": "+0.2"}])
sh("list", ["첫 번째 변수는 삼성전자", "올해 삼성생명은 그보다"], number=1, text="삼성전자 주가 (1만 원 = 지분 값 약 5조)", who="m1", emotion="thinking", badge="gold")
sh("list", "두 번째 변수는 배당", number=2, text="배당", who="m1", emotion="worried", badge="sky")
sh("chart", ["지난해 배당은 5,300원", "중장기 주주환원율 목표는"], board="chalk", chart={"type": "bar", "values": [23028, 26859], "labels": ["작년 1년 순이익", "올해 1~9월"], "suffix": "억", "title": "순이익 (DART) · 배당 성향 41.3%", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"},
   labels=[lab("중장기 주주환원율 50% (DART)", "50%", "gold")])
sh("counter", ["지난해 배당 5,300원을", "결산 배당은 지난해처럼"], value={"from": 0, "to": 2.1, "suffix": "%", "at": "+0.3", "color": "gold"}, caption="지난해 배당 ÷ 12/14 종가 (계산)", icon="coins",
   compare={"text": "결산 배당 1월 말쯤 (지난해 1/29)", "icon": "calendar", "at": "결산"})
sh("list", "세 번째 변수는 해외 투자", number=3, text="해외 투자 · 12/31 재공시", who="m1", emotion="confident", badge="red")
sh("map", ["미국 보험사 지분 투자", "큰돈이 나가는"], places=[{"name": "미국 · 보험사 투자 검토 (DART)", "x": 420, "y": 560}, {"name": "한국 · 삼성생명", "x": 1500, "y": 540}], vehicle="plane", at="+0.3")
sh("title", "체크할 숫자 세 가지", text="체크할 숫자 3")
sh("chart", "첫째, 삼성전자 지분 값", board="white", chart={"type": "bar", "values": [87, 51], "labels": ["지분 값", "시가총액"], "suffix": "조", "title": "① 지분 값과 시가총액의 거리 (계산)", "show_values": True, "highlight": 1, "at": "+0.3"})
sh("counter", "둘째, 1월에 나올", value={"from": 0, "to": 5300, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="② 지난해 배당과 비교 (DART)", icon="coins")
sh("table", "셋째, 12월 31일 재공시에", items=[{"type": "letter", "title": "③ 12월 31일 재공시 (DART 예정)", "text": "해외 투자 내용 담기나", "at": "+0.2"}])
sh("versus", ["정리하면 이렇습니다", "그런데 주가를 움직인 건"], colors=["#D8F0D8", "#FFF3D6"], left={"who": "emp", "title": "이익 ↑", "emotion": "happy", "pose": "celebrate", "at": "+0.3"},
   right={"who": "an1", "title": "주가 = 삼성전자", "emotion": "thinking", "pose": "point", "at": "주가를"})
sh("closeup", "삼성전자가 오르면 더 크게", who="m1", side="left", set="home", time="night", emotion="thinking", pose="think",
   labels=[lab("더 크게 오르고, 더 크게 떨어지고", "+0.3", "red", x=1350, y=860, size=80)])
sh("map", ["15만 원에서 49만 원", "이 회사의 1년은"], places=[{"name": "1/2 15만 6,300원", "x": 420, "y": 700}, {"name": "6/19 49만 7,000원", "x": 960, "y": 380}, {"name": "12/14 25만 7,000원", "x": 1500, "y": 600}], vehicle="car", at="+0.3")
sh("wide", ["이 영상은 투자 권유가", "다음 편에서 또"], set="office", era="modern", wall="cream", time="day",
   chars=[ch("cust", 600, "smile", "wave"), ch("m1", 960, "happy", "wave"), ch("emp", 1320, "smile", "celebrate")],
   labels=[lab("구독 · 좋아요", "구독과", "lime", x=960, y=230, size=130), lab("출처는 설명란", "출처는", "cream", x=960, y=420)],
   polaroid={"at": "출처는", "who": "cust", "caption": "15만 원 → 49만 원 → 25만 원"})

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

story = {"title": "삼성생명_3배그리고절반_v2", "mood": "dramatic", "pattern": 4,
  "pattern_info": {"name": "삼성생명", "question": "반년 만에 3배, 다시 절반. 삼성생명 주가는 왜?"},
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
