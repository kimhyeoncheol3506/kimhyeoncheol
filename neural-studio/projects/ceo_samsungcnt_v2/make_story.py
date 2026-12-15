"""삼성물산 '다섯 달 만에 2.2배, 다시 45% 아래' v2 스토리보드 (CEO 시리즈 40편, 질문형 제목, 36편 엔씨 방식 + 모션 강화).
구조: 건설 회사가 아닌 이유(삼성전자 지분) → 1월 소각·배당 → 새 3년 약속 → 전쟁의 이틀 → 삼성전자가 뛰면(5월)
→ 53만 5,000원의 꼭대기(6/4) → 처음 넘은 1조, 떨어진 주가(7월) → 서울 재건축 네 곳 → 연초보다 낮아진 날 → 변수.
실존 인물은 등장시키지 않는다(일반 퍼펫, 대표 교체는 문서로만). 로고·상표 재현 없음.
모션 강화(12/15): whip 전환, 모든 장면 카메라 줌·이동·기울기, 카운트업, stamp(화면 흔들림+쿵)."""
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


# ── 인트로 (문장 번호로 지정)
sh("skyline", [0, 1], time="night", tag="2026년 · 삼성물산", labels=[lab("다섯 달 만에 2배?", "+0", "gold", size=130)])
sh("counter", [2, 4], value={"from": 245000, "to": 535000, "suffix": "원", "at": "+0.3", "color": "green"}, caption="1/2 → 6/4 종가 (거래소)", icon="chart_up",
   compare={"text": "2.2배 (계산)", "icon": "trophy", "at": "2.2배가"}, stamp={"text": "2.2배", "at": "2.2배가", "color": "green"})
sh("counter", [5, 6], value={"from": 535000, "to": 293500, "suffix": "원", "at": "+0.3", "color": "red"}, caption="12월 14일 종가 (거래소)", icon="chart_down",
   compare={"text": "꼭대기 대비 -45.1% (계산)", "icon": "warning", "at": "45.1%"}, stamp={"text": "-45.1%", "at": "45.1%", "color": "red"})
sh("chart", 7, board="white", chart={"type": "bar", "values": [86.8, 47.6], "labels": ["6/4", "12/14"], "suffix": "조", "title": "시가총액 (계산)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"},
   stamp={"text": "-39조", "at": "39조", "color": "red"})
sh("closeup", [8, 9], who="m1", side="right", set="home", time="night", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "아파트를 두 배 지었나?", "at": "+0.2", "thought": True})
sh("wide", 10, set="office", era="modern", wall="cream", time="day", chars=[ch("an1", 760, "confident", "point")],
   labels=[lab("다른 회사 주식", "다른", "gold", x=1350, y=240, size=110)])
sh("list", 11, number=1, text="소각 · 약속 · 전쟁 · 꼭대기 · 1조 · 재건축", who="m1", emotion="confident", badge="red")
sh("icon", 12, icons=[{"name": "target", "label": "지금 주가에 걸린 변수", "at": "+0.2"}, {"name": "chart_up", "label": "숫자로 정리", "at": "숫자로"}])

# ── 1장
chap("건설 회사가 아닌 이유", "1장")
sh("wide", [13, 14], set="street", time="day", chars=[ch("cust", 640, "smile", "point"), ch("emp", 1250, "smile", "explain")],
   labels=[lab("아파트 = 삼성물산?", "+0.3", "gold", x=960, y=230, size=110)])
sh("icon", [15, 16], icons=[{"name": "building", "label": "건설", "at": "+0.2"}, {"name": "handshake", "label": "상사", "at": "상사"}, {"name": "shopping", "label": "패션", "at": "패션"},
   {"name": "gift", "label": "리조트", "at": "리조트"}, {"name": "vial", "label": "바이오", "at": "바이오"}])
sh("counter", [17, 18], value={"from": 0, "to": 407422, "suffix": "억 원", "at": "+0.3", "color": "gold"}, caption="2025년 연결 매출 (DART)", icon="money",
   compare={"text": "-3.2%", "icon": "chart_down", "at": "3.2%"})
sh("counter", [19, 20], value={"from": 0, "to": 32927, "suffix": "억 원", "at": "+0.3", "color": "green"}, caption="2025년 영업이익 +10.4% (DART)", icon="chart_up",
   compare={"text": "사유: 사업 수익성 개선 (DART)", "icon": "bulb", "at": "수익성"})
sh("closeup", 21, who="an1", side="left", set="office", time="day", emotion="thinking", pose="explain",
   labels=[lab("주가는 다른 쪽에", "+0.3", "gold", x=1350, y=860, size=90)])
sh("counter", [22, 23], value={"from": 0, "to": 5.11, "suffix": "%", "at": "+0.3", "color": "gold", "short": True}, caption="삼성전자 보통주 지분 (보도)", icon="laptop")
sh("icon", 24, icons=[{"name": "heart", "label": "삼성생명 최대주주", "at": "+0.2"}, {"name": "syringe", "label": "삼성바이오로직스 최대주주", "at": "삼성바이오로직스"}])
sh("versus", [25, 26], colors=["#FFF3D6", "#D8F0D8"], left={"who": "emp", "title": "가진 주식 값 ↑", "emotion": "happy", "pose": "point", "at": "+0.3"},
   right={"who": "an1", "title": "회사 값 ↑", "emotion": "confident", "pose": "point", "at": "가진"})
hok("첫 번째", 27)
sh("versus", [28, 29], colors=["#E6E6E6", "#D8F0D8"], left={"who": "emp", "title": "아파트 수주", "emotion": "calm", "pose": "idle", "at": "+0.3"},
   right={"who": "an1", "title": "삼성전자 주가", "emotion": "excited", "pose": "point", "at": "삼성전자"})

# ── 2장
chap("1월에 지운 2조 원", "2장")
sh("wide", [30, 31], set="board", time="day", chars=[ch("emp", 760, "confident", "present")], labels=[lab("1월 28일 이사회", "+0.3", "gold", x=1350, y=240, size=100)])
sh("table", [32, 33], items=[{"type": "letter", "title": "주식 소각 결정 (DART)", "text": "자기 주식 780만 7,563주 · 보통주의 약 4.6%", "at": "+0.2", "ring_at": "780만"}])
sh("counter", 34, value={"from": 0, "to": 23267, "suffix": "억 원", "at": "+0.3", "color": "gold"}, caption="소각 예정 금액 (DART)", icon="moneybag",
   stamp={"text": "2조 3,267억", "at": "+1.4", "color": "gold"})
sh("closeup", [35, 36], who="m1", side="left", set="home", time="day", emotion="happy", pose="think",
   labels=[lab("남은 한 주의 몫 ↑ · 3/13 소각", "+0.3", "green", x=1350, y=860, size=80)])
sh("icon", [37, 40], icons=[{"name": "coins", "text": "2,800원", "label": "주당 배당 (DART)", "at": "+0.2"}, {"name": "moneybag", "text": "약 4,582억", "label": "배당금 총액 (DART)", "at": "총액은"},
   {"name": "chart_up", "text": "1.2%", "label": "시가배당률 (DART)", "at": "시가배당률은"}])
sh("table", 41, items=[{"type": "contract", "title": "2023~2025 주주환원 정책 (DART)", "text": "이번 소각·배당으로 마무리", "at": "+0.2", "stamp": {"text": "끝", "at": "+1.2"}}])
sh("chart", [42, 44], board="chalk", chart={"type": "bar", "values": [18.8, 19.6, 23.5], "labels": ["2025 목표", "2025 실적", "2026 목표"], "suffix": "조", "title": "신규 수주 (DART)", "show_values": True, "highlight": 2, "trend": "up", "at": "+0.3"},
   labels=[lab("2026 매출 목표 44조 5,000억", "매출", "gold")])
sh("counter", [45, 46], value={"from": 245000, "to": 302000, "suffix": "원", "at": "+0.3", "color": "green"}, caption="1월 28일 종가 (거래소)", icon="calendar",
   compare={"text": "연초보다 +23.3% (계산)", "icon": "chart_up", "at": "23.3%"})
hok("두 번째", 47)
sh("walk", [48, 49], set="street", time="dusk", chars=[ch("an1", 0, "thinking", "idle")], labels=[lab("다음 3년은?", "+0.3", "red", x=1350, y=260, size=110)])

# ── 3장
chap("새 3년의 약속", "3장")
sh("table", [50, 52], items=[{"type": "letter", "title": "2026~2028 주주환원 정책 (DART)", "text": "관계사 배당 수익의 60~70% 환원", "at": "+0.2", "ring_at": "60~70%"}])
sh("counter", 53, value={"from": 2000, "to": 2500, "suffix": "원", "at": "+0.3", "color": "green"}, caption="최소 주당 배당금 (DART·보도)", icon="coins",
   stamp={"text": "최소 2,500원", "at": "+1.2", "color": "gold"})
sh("versus", [54, 55], colors=["#D8F0D8", "#FFF3D6"], left={"who": "emp", "title": "삼성전자 배당 ↑", "emotion": "happy", "pose": "celebrate", "at": "+0.3"},
   right={"who": "cust", "title": "삼성물산 주주 ↑", "emotion": "happy", "pose": "celebrate", "at": "주주도"})
sh("chart", [56, 58], board="white", chart={"type": "bar", "values": [7.5, 1.9], "labels": ["성장 사업 (에너지·바이오)", "기존 사업"], "suffix": "조", "title": "3년 투자 계획 · 최대치 (DART)", "show_values": True, "highlight": 0, "at": "+0.3"},
   labels=[lab("6조 5,000억~7조 5,000억", "성장", "lime"), lab("1조 5,000억~1조 9,000억", "기존", "cream")])
sh("chart", [59, 61], board="chalk", chart={"type": "line", "values": [319500, 331000, 360000], "labels": ["2/19", "2/20", "2/26"], "suffix": "원", "title": "삼성물산 종가 (거래소)", "show_values": True, "trend": "up", "at": "+0.3"},
   labels=[lab("2/19 장중 33만 7,500원", "장중", "gold")])
hok("세 번째", 62)
sh("closeup", [63, 64], who="an1", side="right", set="office", time="dusk", emotion="thinking", pose="explain",
   labels=[lab("배당 = 삼성전자에 달렸다", "+0.3", "red", x=560, y=860, size=80)])
sh("skyline", 65, time="dusk", tag="2026년 3월", labels=[lab("시장 전체가 흔들린다", "+0.2", "red", size=110)])

# ── 4장
chap("전쟁의 이틀", "4장")
sh("map", [66, 67], places=[{"name": "미국 · 이란 전쟁 소식 (보도)", "x": 520, "y": 520}, {"name": "코스피 3/4 -12% 넘게 (보도)", "x": 1460, "y": 560}], vehicle="plane", at="+0.3")
sh("chart", [68, 71], board="white", chart={"type": "bar", "values": [9.56, 9.88, 14.2, 11.74], "labels": ["3/3 물산", "3/3 전자", "3/4 물산", "3/4 전자"], "suffix": "%", "title": "하루 하락률 (거래소)", "show_values": True, "highlight": 2, "trend": "down", "at": "+0.3"},
   stamp={"text": "-14.2%", "at": "14.2%", "color": "red"})
sh("counter", [72, 73], value={"from": 350500, "to": 272000, "suffix": "원", "at": "+0.3", "color": "red"}, caption="2/27 → 3/4 종가 (거래소)", icon="chart_down",
   compare={"text": "-22.4% · 3/5 +7.72% 반등", "icon": "warning", "at": "22.4%"})
hok("네 번째", 74)
sh("versus", [75, 76], colors=["#FFE0E0", "#E6E6E6"], left={"who": "an1", "title": "삼성물산 -더 크게", "emotion": "shocked", "pose": "facepalm", "at": "+0.3"},
   right={"who": "emp", "title": "삼성전자", "emotion": "sad", "pose": "idle", "at": "삼성전자보다"})
sh("table", [77, 79], items=[{"type": "letter", "title": "대표이사 변경 (DART · 3/20)", "rows": [["변경 전", "오세철 · 정해린 · 이재언"], ["변경 후", "오세철 · 이재언 · 송규종"]], "text": "", "at": "+0.2"}])
sh("table", 80, items=[{"type": "contract", "title": "새 대표 약력 (DART)", "rows": [["현재", "리조트부문 사장"], ["2020~2025", "경영기획실장 (CFO)"]], "text": "", "at": "+0.2"}])
sh("counter", [81, 82], value={"from": 350500, "to": 253500, "suffix": "원", "at": "+0.3", "color": "red"}, caption="3월 31일 종가 (거래소)", icon="calendar",
   compare={"text": "2월 말보다 -27.7% (계산)", "icon": "chart_down", "at": "27.7%"})

# ── 5장
chap("삼성전자가 뛰면", "5장")
sh("table", [83, 85], items=[{"type": "receipt", "title": "1분기 실적 (DART)", "rows": [["매출", "10조 4,658억"], ["증가", "+7.5%"], ["영업이익", "7,204억"], ["감소", "-0.6%"]], "text": "잠정", "at": "+0.2"}])
sh("chart", [86, 87], board="chalk", chart={"type": "bar", "values": [1110, 1090], "labels": ["건설 -30.2%", "상사 +73%"], "suffix": "억", "title": "1분기 부문 영업이익 (보도)", "show_values": True, "highlight": 1, "at": "+0.3"})
sh("closeup", [88, 89], who="m1", side="right", set="home", time="day", emotion="calm", pose="idle",
   labels=[lab("30만 8,500 → 29만 8,500", "+0.3", "cream", x=560, y=860, size=80)])
sh("chart", [90, 93], board="white", chart={"type": "bar", "values": [14.41, 17.34, 8.51, 12.96], "labels": ["5/6 전자", "5/6 물산", "5/21 전자", "5/21 물산"], "suffix": "%", "title": "하루 상승률 (거래소)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"},
   stamp={"text": "+17.34%", "at": "17.34%", "color": "green"})
hok("다섯 번째", 94)
sh("versus", 95, colors=["#D8F0D8", "#E6E6E6"], left={"who": "an1", "title": "삼성물산 +더 크게", "emotion": "excited", "pose": "celebrate", "at": "+0.3"},
   right={"who": "emp", "title": "삼성전자", "emotion": "smile", "pose": "idle", "at": "삼성전자보다"})
sh("wide", [96, 97], set="skyline", time="day", chars=[ch("emp", 760, "happy", "present")], labels=[lab("압구정4구역 재건축 시공사 선정", "압구정", "gold", x=1350, y=240, size=80)])
sh("counter", [98, 100], value={"from": 0, "to": 21154, "suffix": "억 원", "at": "+0.3", "color": "gold"}, caption="공사 예정금액 (DART) · 지난해 매출의 5.19%", icon="building",
   compare={"text": "조합 찬성 87.4% (보도)", "icon": "handshake", "at": "87.4%"})
sh("counter", [101, 102], value={"from": 298500, "to": 432500, "suffix": "원", "at": "+0.3", "color": "green"}, caption="4/30 → 5/29 종가 (거래소)", icon="chart_up",
   compare={"text": "한 달 +44.9% (계산)", "icon": "trophy", "at": "44.9%"}, stamp={"text": "+44.9%", "at": "44.9%", "color": "green"})

# ── 6장
chap("53만 5,000원의 꼭대기", "6장")
sh("counter", [103, 106], value={"from": 485500, "to": 535000, "suffix": "원", "at": "+0.3", "color": "green"}, caption="6월 4일 종가 · 올해 최고 (거래소)", icon="trophy",
   compare={"text": "장중 56만 5,000원", "icon": "chart_up", "at": "장중에는"}, stamp={"text": "꼭대기", "at": "가장 높은", "color": "gold"})
sh("closeup", 107, who="m1", side="left", set="home", time="day", emotion="shocked", pose="point",
   bubble={"who": "m1", "text": "삼성전자는 -2.5%인데?", "at": "+0.2", "thought": True})
sh("chart", [108, 110], board="white", chart={"type": "bar", "values": [64.5, 16.5, 11.3, 7.7], "labels": ["삼성전자", "삼성바이오로직스", "삼성생명", "기타"], "suffix": "%", "title": "가진 주식 값 165조 구성 (보도)", "show_values": True, "highlight": 0, "at": "+0.3"},
   labels=[lab("목표 주가 59만 원 (보도)", "목표", "gold")])
sh("chart", [111, 113], board="chalk", chart={"type": "bar", "values": [165, 86.8], "labels": ["가진 주식 값 (보도)", "시가총액 (계산)"], "suffix": "조", "title": "6월 4일", "show_values": True, "highlight": 1, "at": "+0.3"},
   stamp={"text": "할인 54.6%", "at": "54.6%", "color": "red"})
hok("여섯 번째", 114)
sh("chart", [115, 119], board="white", chart={"type": "line", "values": [535000, 460500, 408500], "labels": ["6/4", "6/5 -13.93%", "6/8 -11.29%"], "suffix": "원", "title": "삼성물산 종가 (거래소)", "show_values": True, "trend": "down", "at": "+0.3"},
   stamp={"text": "-23.6%", "at": "23.6%", "color": "red"}, labels=[lab("삼성전자 -6.4%, -10.18%", "그 이틀", "cream")])
sh("icon", [120, 121], icons=[{"name": "chart_up", "text": "+14.58%", "label": "6/15 (거래소)", "at": "+0.2"}, {"name": "warning", "text": "5번", "label": "6월 하루 ±10% 넘는 날 (계산)", "at": "다섯 번"}])

# ── 7장
chap("처음 넘은 1조, 떨어진 주가", "7장")
sh("chart", 122, board="chalk", chart={"type": "bar", "values": [13.39, 10.16], "labels": ["7/28 전자", "7/28 물산"], "suffix": "%", "title": "7/28 하루 하락률 (거래소)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"})
sh("table", [123, 124], items=[{"type": "receipt", "title": "2분기 실적 (DART)", "rows": [["매출", "11조 9,951억"], ["증가", "+19.7%"]], "text": "잠정", "at": "+0.2"}])
sh("counter", [125, 126], value={"from": 0, "to": 10317, "suffix": "억 원", "at": "+0.3", "color": "green"}, caption="2분기 영업이익 +37.1% (DART)", icon="trophy",
   stamp={"text": "1조 돌파", "at": "처음으로", "color": "gold"})
hok("일곱 번째", 127)
sh("counter", [128, 130], value={"from": 535000, "to": 285500, "suffix": "원", "at": "+0.3", "color": "red"}, caption="7월 29일 종가 (거래소) · 삼성전자 -5.23%", icon="chart_down",
   compare={"text": "꼭대기 대비 -46.6% (계산)", "icon": "warning", "at": "46.6%"})
sh("table", [131, 133], items=[{"type": "newspaper", "title": "증권사 목표 주가 (보도 · 7/30)", "text": "59만 → 45만 원 · 이유: 삼성전자 주가", "at": "+0.2", "ring_at": "45만"}],
   labels=[lab("가진 주식 값 고점 대비 -30.8% (보도)", "30.8%", "red")])
sh("chart", [134, 135], board="white", chart={"type": "bar", "values": [26.81, 19.56], "labels": ["7/31 전자", "7/31 물산"], "suffix": "%", "title": "하루 상승률 (거래소)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"},
   stamp={"text": "+19.56%", "at": "19.56%", "color": "green"})
sh("closeup", 136, who="an1", side="right", set="office", time="night", emotion="thinking", pose="think",
   labels=[lab("1조 이익 < 하루 20%", "+0.3", "gold", x=560, y=860, size=90)])
sh("counter", [137, 139], value={"from": 0, "to": 15330, "suffix": "억 원", "at": "+0.3", "color": "gold"}, caption="삼성전자 배당 약 30조 × 5.11% (보도 기준 계산)", icon="moneybag",
   compare={"text": "60~70% 환원 약속 (DART)", "icon": "coins", "at": "60~70%"})

# ── 8장
chap("서울 재건축 네 곳", "8장")
sh("table", [140, 141], items=[{"type": "contract", "title": "압구정4구역 공사 계약 (보도 · 8/31)", "text": "약 2조 1,154억", "at": "+0.2", "stamp": {"text": "계약", "at": "+1.0"}}])
sh("map", [142, 147], places=[{"name": "성수 제3구역 1조 8,275억 (9/19)", "x": 1300, "y": 420}, {"name": "여의도 시범 2조 2,685억 (10/16)", "x": 760, "y": 560},
   {"name": "목동13단지 2조 3,763억 (11/7)", "x": 420, "y": 480}, {"name": "압구정4구역 2조 1,154억 (5/23)", "x": 1500, "y": 640}], vehicle="car", at="+0.3")
sh("chart", 148, board="chalk", chart={"type": "bar", "values": [21154, 18275, 22685, 23763], "labels": ["압구정4", "성수3", "여의도 시범", "목동13"], "suffix": "억", "title": "공사 예정금액 (DART)", "show_values": True, "highlight": 3, "at": "+0.3"},
   stamp={"text": "8조 5,877억", "at": "+1.6", "color": "gold"})
hok("여덟 번째", 149)
sh("chart", [150, 152], board="white", chart={"type": "bar", "values": [8.23, 9.48], "labels": ["10/15 물산", "10/15 전자"], "suffix": "%", "title": "10/15 하루 하락률 (거래소)", "show_values": True, "highlight": 0, "trend": "down", "at": "+0.3"})
sh("map", [153, 154], places=[{"name": "해외 공사 낙찰통지서 (DART · 10/20)", "x": 520, "y": 520}, {"name": "금액·발주처 추후 공시", "x": 1450, "y": 560}], vehicle="plane", at="+0.3")
sh("table", [155, 157], items=[{"type": "receipt", "title": "3분기 실적 (DART)", "rows": [["매출", "12조 80억"], ["증가", "+18.3%"], ["영업이익", ""], ["", "1조 1,428억"], ["증가", "+15%"]], "text": "잠정", "at": "+0.2"}])
sh("counter", 158, value={"from": 0, "to": 2770, "suffix": "억 원", "at": "+0.3", "color": "green"}, caption="3분기 건설부문 영업이익 +149.5% (보도)", icon="building")
sh("chart", [159, 160], board="chalk", chart={"type": "bar", "values": [23.5, 30.1], "labels": ["1월 목표", "10월 목표"], "suffix": "조", "title": "2026 신규 수주 목표 (DART)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"},
   labels=[lab("사유: 하이테크·주택 수주 증가 (DART)", "하이테크", "lime")])
sh("counter", [161, 162], value={"from": 0, "to": 87.9, "suffix": "%", "at": "+0.3", "color": "gold", "short": True}, caption="1~9월 영업이익 2조 8,949억 ÷ 지난해 3조 2,927억 (계산)", icon="target",
   compare={"text": "그날 물산 +7.81% · 전자 +9.01%", "icon": "chart_up", "at": "7.81%"})

# ── 9장
chap("연초보다 낮아진 날", "9장")
sh("chart", [163, 166], board="white", chart={"type": "line", "values": [265000, 243500], "labels": ["11/24", "11/25"], "suffix": "원", "title": "삼성물산 종가 (거래소)", "show_values": True, "trend": "down", "at": "+0.3"},
   labels=[lab("코스피 -6.16% (보도) · 삼성전자 -9.87%", "코스피", "red")])
sh("counter", 167, value={"from": 535000, "to": 243500, "suffix": "원", "at": "+0.3", "color": "red"}, caption="11월 25일 · 올해 가장 낮은 종가 (거래소)", icon="chart_down",
   stamp={"text": "바닥", "at": "+1.2", "color": "red"})
hok("아홉 번째", 168)
sh("versus", [169, 170], colors=["#E6E6E6", "#FFE0E0"], left={"who": "emp", "title": "1/2 24만 5,000원", "emotion": "calm", "pose": "idle", "at": "+0.3"},
   right={"who": "an1", "title": "11/25 24만 3,500원", "emotion": "sad", "pose": "facepalm", "at": "+1.0"})
sh("counter", 171, value={"from": 243500, "to": 276000, "suffix": "원", "at": "+0.3", "color": "green"}, caption="11월 30일 종가 (거래소)", icon="chart_up")

# ── 10장
chap("지금 주가에 걸린 변수", "10장")
sh("counter", [172, 173], value={"from": 245000, "to": 293500, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="12월 14일 종가 (거래소)", icon="calendar",
   compare={"text": "연초 +19.8% · 꼭대기 -45.1% (계산)", "icon": "chart_down", "at": "19.8%"})
sh("chart", [174, 175], board="chalk", chart={"type": "bar", "values": [51.6, 45.1], "labels": ["삼성전자 (6/18→)", "삼성물산 (6/4→)"], "suffix": "%", "title": "올해 최고 종가 대비 하락률 · 12/14 (계산)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"})
sh("icon", [176, 177], icons=[{"name": "building", "text": "47조 6,000억", "label": "시가총액 (계산)", "at": "+0.2"}, {"name": "book", "text": "0.96배", "label": "PBR (계산)", "at": "PBR"}])
sh("list", [178, 179], number=1, text="삼성전자 주가", who="m1", emotion="confident", badge="red")
sh("list", 180, number=2, text="결산 배당", who="m1", emotion="confident", badge="red")
sh("chart", [181, 182], board="white", chart={"type": "bar", "values": [0.95], "labels": ["지난해 배당 ÷ 지금 주가"], "suffix": "%", "title": "배당 비율 (계산)", "show_values": True, "at": "+0.3"},
   labels=[lab("새 약속: 관계사 배당 수익의 60~70%", "새 약속", "gold")])
sh("counter", [183, 184], value={"from": 0, "to": 2800, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="지난해 결산 배당 · 1/28 이사회 (DART)", icon="calendar",
   stamp={"text": "첫 성적표", "at": "성적표", "color": "gold"})
sh("list", 185, number=3, text="건설 · 4분기", who="m1", emotion="confident", badge="red")
sh("counter", [186, 187], value={"from": 0, "to": 100311, "suffix": "억 원", "at": "+0.3", "color": "gold"}, caption="4분기 필요 매출 = 44조 5,000억 - 34조 4,689억 (계산)", icon="target")
sh("title", 188, text="체크할 숫자 3")
sh("versus", 189, colors=["#D8F0D8", "#FFF3D6"], left={"who": "emp", "title": "삼성전자 주가", "emotion": "thinking", "pose": "point", "at": "+0.3"},
   right={"who": "an1", "title": "삼성물산 주가", "emotion": "thinking", "pose": "point", "at": "+0.6"})
sh("counter", 190, value={"from": 0, "to": 2500, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="② 최소 주당 배당금 (DART)", icon="coins")
sh("table", 191, items=[{"type": "receipt", "title": "③ 건설 체크 (계산·DART)", "rows": [["4분기 매출", ""], ["", "10조 311억"], ["수주 목표", ""], ["", "30조 1,000억"]], "text": "", "at": "+0.2"}])
sh("versus", [192, 194], colors=["#D8F0D8", "#FFF3D6"], left={"who": "emp", "title": "분기 이익 1조 × 2", "emotion": "happy", "pose": "celebrate", "at": "+0.3"},
   right={"who": "an1", "title": "주가 = 삼성전자", "emotion": "thinking", "pose": "point", "at": "주가를"})
sh("closeup", 195, who="m1", side="left", set="home", time="night", emotion="thinking", pose="think",
   labels=[lab("더 크게 오르고, 더 크게 떨어지고", "+0.3", "red", x=1350, y=860, size=80)])
sh("map", [196, 197], places=[{"name": "1/2 24만 5,000원", "x": 420, "y": 700}, {"name": "6/4 53만 5,000원", "x": 960, "y": 380}, {"name": "12/14 29만 3,500원", "x": 1500, "y": 600}], vehicle="car", at="+0.3")
sh("wide", [198, 202], set="office", era="modern", wall="cream", time="day",
   chars=[ch("cust", 600, "smile", "wave"), ch("m1", 960, "happy", "wave"), ch("emp", 1320, "smile", "celebrate")],
   labels=[lab("구독 · 좋아요", "구독과", "lime", x=960, y=230, size=130), lab("출처는 설명란", "출처는", "cream", x=960, y=420)],
   polaroid={"at": "출처는", "who": "cust", "caption": "24만 원 → 53만 원 → 29만 원"})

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

story = {"title": "삼성물산_2배그리고절반_v2", "mood": "dramatic", "pattern": 4,
  "pattern_info": {"name": "삼성물산", "question": "다섯 달 만에 2배, 다시 45% 아래. 삼성물산 주가는 왜?"},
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
