#!/usr/bin/env python3
"""진로(하이트진로) v2 스토리보드 (CEO 시리즈 35편 · 패턴4 '몰락의 전말' 20~25분형, 질문형 제목).
구조: 출발(1924 진천양조상회, 원숭이→두꺼비, 1970 소주 1위) → 확장(1988 장진호 회장, 맥주·유통, 빚)
→ 부도(1997 부도방지협약·화의, 참이슬 탄생) → 법정관리(2003, 채권자 신청) → 매각(2005 하이트맥주 3조 4,288억)
→ 부활(2019 진로이즈백) → 지금(2025 이익 급감·배당성향 117.9%, 주가 1만 6,710원).
실존 인물(장진호·박문덕·장인섭 등)은 닮게 그리지 않는 일반 퍼펫 + 이름표만. 로고·제품 사진·광고·영화 장면 재현 없음.
장진호 전 회장은 사업 결정과 공개된 법적 사실(2003 구속·2004 선고 보도)만. 사생활·도피·사망 경위는 다루지 않는다."""
import json, os
P = os.path.dirname(os.path.abspath(__file__)); X = []
# 대본 보강(문장 11개 추가) 뒤 번호 맞춤: 숫자는 보강 전 번호, ("n", k, j)는 보강 전 k번 앞에 끼운 j번째 새 문장
INS = {50: 1, 65: 2, 89: 2, 117: 1, 190: 3, 203: 1, 224: 1}
def M(i):
    if isinstance(i, tuple): _, k, j = i; return k + sum(v for p, v in INS.items() if p < k) + j
    return i + sum(v for p, v in INS.items() if p <= i)
def sh(kind, s, **k):
    d = {"kind": kind}
    if s is not None: d["s"] = [M(i) for i in (s if isinstance(s, list) else [s])]
    d.update(k); X.append(d)
def lab(text, at, color="lime", **k): return dict(text=text, at=at, color=color, **k)
def ch(id, x, emotion="neutral", pose="idle", **k): return dict(id=id, x=x, emotion=emotion, pose=pose, **k)
def chap(t, n): sh("title", None, text=t, sub=n, hold=1.6)

# ── 인트로 · 질문 (첫 장면은 세트·인물·글자가 0프레임부터 보이는 world 샷)
sh("wide", [0, 1], set="street", shop="소주", time="night", tag="2026년 · 서울",
   chars=[ch("m1", 760, "thinking", "think", beats=[{"at": "맥주", "pose": "point", "emotion": "shocked"}])],
   props=[{"icon": "gift", "x": 1450, "y": 760, "s": 0.7, "at": "+0"}],
   labels=[lab("두꺼비 소주 진로", "+0", "gold", x=1350, y=240, size=90), lab("왜 맥주 회사에 팔렸을까?", "맥주", "red", x=1350, y=400, size=75)])
sh("counter", 2, value={"from": 1900, "to": 1970, "suffix": "년", "at": "+0.3", "color": "gold"}, caption="소주 시장 1위 (회사 연혁)", icon="trophy")
sh("skyline", 3, time="night", tag="1997년", labels=[lab("쓰러진 1등", "쓰러졌습니다", "red", size=140)])
sh("table", [4, 5], hand="park", items=[{"type": "contract", "title": "2005년 (DART)", "text": "하이트맥주 컨소시엄 인수대금 3조 4,288억 원", "at": "+0.2", "stamp": {"text": "매각", "at": "인수대금은"}}])
sh("closeup", 6, who="m1", side="left", set="home", time="night", emotion="thinking", pose="think",
   labels=[lab("끝이 아니다", "끝나지", "cream", x=1350, y=860, size=110)])
sh("wide", [7, 8], set="street", shop="진로", time="day", tag="2019년",
   chars=[ch("cust", 760, "excited", "celebrate"), ch("emp", 1250, "happy", "wave")],
   labels=[lab("두꺼비의 귀환", "돌아왔기", "gold", x=960, y=230, size=110), lab("약 27억 병 (DART · 2026년 9월까지)", "27억", "cream", x=960, y=380, size=75)])
sh("chart", 9, board="chalk", chart={"type": "bar", "values": [16600, 16710], "labels": ["2018년 말", "2026년 12월 8일"], "suffix": "원", "title": "하이트진로 주가 (네이버 증권)", "show_values": True, "highlight": 1, "at": "+0.3"})
sh("closeup", 10, who="m1", side="right", set="home", time="night", emotion="shocked", pose="facepalm",
   bubble={"who": "m1", "text": "왜 팔렸고, 왜 못 지켰나?", "at": "쓰러진", "thought": True})
sh("list", 11, number=6, text="출발 → 전성기 → 부도 → 매각 → 부활 → 지금", who="m1", emotion="confident", badge="red")
sh("icon", 12, icons=[{"name": "chart_up", "label": "지금 주가에 걸린 변수", "at": "+0.2"}, {"name": "target", "label": "숫자로 정리", "at": "숫자로"}])

# ── 1장 · 원숭이에서 두꺼비로
chap("원숭이에서 두꺼비로", "1장")
sh("skyline", [13, 14], time="day", tag="1924년 · 평남 용강", labels=[lab("진천양조상회 창립 (DART)", "진천양조상회라는", size=95)])
sh("table", [15, 16], items=[{"type": "letter", "title": "회사 공시 (DART)", "text": "1924년 소주 진로 탄생 · 진로 = 참 진 + 이슬 로", "at": "+0.2", "ring_at": "참된"}])
sh("closeup", 17, who="m1", side="left", set="home", time="day", emotion="thinking", pose="point",
   labels=[lab("이 이름, 기억해 두세요", "중요한", "gold", x=1350, y=860, size=95)])
sh("map", [18, 19], places=[{"name": "평남 용강", "x": 620, "y": 380}, {"name": "남쪽으로", "x": 1350, "y": 720}], vehicle="car", at="+0.3",
   labels=[lab("1951년 동화양조 · 소주 금련 (DART)", "동화양조로", "cream")])
sh("wide", 20, set="street", shop="진로", time="day", tag="1954년 · 서울",
   chars=[ch("founder", 960, "confident", "present")],
   lower_third={"name": "창업주 집안", "sub": "진로의 시작", "at": "서울로"},
   labels=[lab("진로라는 이름을 되찾다 (DART)", "되찾습니다", "gold", x=960, y=230, size=90)])
sh("title", 21, text="첫 번째 '혹'")
sh("icon", [22, 23], icons=[{"name": "heart", "label": "처음 마스코트는 원숭이 (보도)", "at": "+0.2"}])
sh("counter", 24, value={"from": 1924, "to": 1954, "suffix": "년 7월", "at": "+0.3", "color": "green"}, caption="원숭이 → 두꺼비 (보도)", icon="gift")
sh("closeup", 25, who="founder", side="right", set="office", time="day", emotion="smile", pose="hips",
   labels=[lab("70년 넘게 회사의 얼굴", "70년", "gold", x=600, y=860, size=100)])
sh("versus", [26, 28], colors=["#E6E6E6", "#D8F0D8"], left={"who": "rival", "title": "1960년대 강자 삼학", "emotion": "confident", "pose": "hips", "at": "+0.3"},
   right={"who": "founder", "title": "1970년 진로 1위", "emotion": "excited", "pose": "celebrate", "at": "제치고"},
   stamp={"text": "1위", "at": "1위에", "color": "red"})
sh("icon", 29, icons=[{"name": "book", "label": "회사 연혁", "at": "+0.2"}])
sh("skyline", [30, 31], time="day", tag="1973년", labels=[lab("기업공개 (회사 연혁)", "기업공개로", size=120), lab("영등포 본사 사옥 (DART)", "영등포에", "cream", y=420)])
sh("table", 32, items=[{"type": "letter", "title": "1975년 (DART)", "text": "상호 변경: 주식회사 진로", "at": "+0.2", "ring_at": "주식회사"}])
sh("crowd", 33, count=24, emotion="happy", set="street", labels=[lab("1등 소주 · 상장 회사 · 두꺼비", "+0.3", "gold", size=90)])
sh("closeup", [34, 35], who="m1", side="left", set="home", time="dusk", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "어디서 금이 갔을까?", "at": "단단해", "thought": True})

# ── 2장 · 소주 밖으로 뻗은 다리
chap("소주 밖으로 뻗은 다리", "2장")
sh("closeup", 36, who="m1", side="right", set="home", time="day", emotion="excited", pose="point",
   labels=[lab("답은 소주 밖", "소주", "gold", x=600, y=860, size=120)])
sh("wide", [37, 38], set="office", era="old", wall="sand", time="day", tag="1988년",
   chars=[ch("jjh", 960, "confident", "present", enter="right")],
   lower_third={"name": "장진호", "sub": "진로그룹 회장 (1988년 취임, 보도)", "at": "장진호"},
   labels=[lab("서른여섯 살 회장 (보도)", "서른여섯", "cream", x=960, y=230, size=95)])
sh("table", [39, 40], hand="jjh", items=[{"type": "newspaper", "title": "취임 한 달 (보도)", "text": "술을 넘어 유통으로", "at": "+0.2", "stamp": {"text": "선언", "at": "선언했다고"}}])
sh("title", 41, text="두 번째 '혹'")
sh("wide", [42, 44], set="board", time="day", tag="1992년",
   chars=[ch("jjh", 760, "excited", "present"), ch("emp", 1250, "happy", "point")],
   props=[{"icon": "factory", "x": 1500, "y": 720, "s": 0.7, "at": "쿠어스와"}],
   labels=[lab("진로쿠어스맥주 설립 (보도)", "진로쿠어스맥주를", "gold", x=960, y=230, size=90), lab("1994년 그 맥주 = 카스 (보도)", "카스였다고", "red", x=960, y=380, size=80)],
   stamp={"text": "맥주까지", "at": "카스였다고", "color": "red"})
sh("closeup", 45, who="m1", side="left", set="home", time="day", emotion="shocked", pose="facepalm",
   labels=[lab("소주 1등이 맥주까지", "넘본", "red", x=1350, y=860, size=100)])
sh("chart", [46, 47], board="white", chart={"type": "bar", "values": [4100, 35000], "labels": ["1987년", "1996년"], "suffix": "억", "title": "진로그룹 매출 (보도)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"})
sh("icon", [48, ("n", 50, 0)], icons=[{"name": "trophy", "text": "19위", "label": "재계 순위 (보도)", "at": "+0.2"}, {"name": "building", "text": "24개", "label": "1996년 계열·방계 회사 (보도)", "at": "24개였다고"}, {"name": "shopping", "text": "백화점", "label": "건설 · 화장품 · 광고 (보도)", "at": "백화점과"}])
sh("crowd", [50, 51], count=26, emotion="excited", set="void", highlight="jjh", at="문어발식",
   labels=[lab("문어발식 확장 (보도)", "문어발식", "gold", size=110)])
sh("closeup", 52, who="jjh", side="right", set="office", time="night", emotion="nervous", pose="stressed",
   labels=[lab("빚으로 지은 집", "빚으로", "red", x=600, y=860, size=120)])
sh("counter", [53, 54], value={"from": 0, "to": 60000, "suffix": "%", "at": "+0.3", "color": "red"}, caption="1995년 진로인더스트리즈 부채비율 (보도)", icon="warning",
   compare={"text": "자기 돈 1원에 빚 600원 (계산)", "icon": "coins", "at": "자기"})
sh("walk", 55, set="street", time="dusk", chars=[ch("emp", 0, "tired", "idle")],
   labels=[lab("소주로 번 돈 → 계열사로", "계열사를", "cream", x=1350, y=260, size=90)])
sh("table", [56, 57], items=[{"type": "receipt", "title": "1998년 9월 계열사 지원 (보도)", "rows": [["대여금", "1조 3,262억"], ["지급보증", "7,482억"]], "text": "2조 1,952억", "at": "+0.2", "ring_at": "지급보증이"}])
sh("versus", 58, colors=["#D8F0D8", "#F6C7B6"], left={"who": "emp", "title": "두꺼비가 번 돈", "emotion": "tired", "pose": "push", "at": "+0.3"},
   right={"who": "jjh", "title": "그룹 전체의 빚", "emotion": "worried", "pose": "stressed", "at": "떠받치는"})
sh("skyline", [59, 60], time="night", tag="1997년", labels=[lab("외환위기", "외환위기가", "red", size=150)])

# ── 3장 · 396억 원짜리 어음
chap("396억 원짜리 어음", "3장")
sh("closeup", 61, who="jjh", side="left", set="office", time="night", emotion="worried", pose="think",
   labels=[lab("바닥난 자금 (보도)", "바닥을", "red", x=1350, y=860, size=110)])
sh("table", [62, 63], items=[{"type": "letter", "title": "1997년 4월 21일 (DART)", "text": "부도방지협약 정상화 대상 기업 선정", "at": "+0.2", "stamp": {"text": "유예", "at": "시간을"}}])
sh("counter", 64, value={"from": 0, "to": 4.3, "suffix": "%", "at": "+0.3", "color": "red"}, caption="그룹 자기자본비율 (보도)", icon="chart_down")
sh("table", [("n", 65, 0), ("n", 65, 1)], items=[{"type": "receipt", "title": "1997년 4월 채권단 (보도)", "rows": [["계열 5개사 지원", "804억"], ["회수 유예", "7월까지"]], "text": "시간 벌기", "at": "+0.2", "ring_at": "7월까지"}])
sh("closeup", [65, 67], who="jjh", side="left", set="office", time="night", emotion="shocked", pose="facepalm",
   labels=[lab("어음 396억 원 부도 (보도)", "어음을", "red", x=1350, y=860, size=95)],
   stamp={"text": "부도", "at": "부도", "color": "red"})
sh("wide", [68, 70], set="office", era="old", wall="blue", time="day", tag="1997년 9월 · 서울지방법원",
   chars=[ch("jdg", 960, "calm", "present")],
   labels=[lab("화의 신청 (DART)", "화의를", "gold", x=960, y=230, size=110), lab("경영권은 그대로, 빚만 다시", "경영권은", "cream", x=960, y=380, size=80)])
sh("table", [71, 72], items=[{"type": "contract", "title": "1998년 3월 (DART)", "text": "화의 인가", "at": "+0.2", "stamp": {"text": "인가", "at": "인가했다고"}},
   {"type": "newspaper", "title": "같은 달 (보도)", "text": "핵심 계열사 6개 법정관리", "at": "핵심"}])
sh("title", 73, text="세 번째 '혹'")
sh("wide", [74, 75], set="board", time="day", tag="1998년",
   chars=[ch("emp", 760, "excited", "present")],
   props=[{"icon": "gift", "x": 1400, "y": 760, "s": 0.7, "at": "+0.3"}],
   labels=[lab("참이슬 탄생 (회사 연혁)", "참이슬을", "gold", x=1300, y=250, size=100), lab("대나무 숯 여과", "대나무", "cream", x=1300, y=400, size=80)])
sh("versus", 76, colors=["#FFF3D6", "#D8E8F6"], left={"who": "founder", "title": "진로 = 참 진 + 이슬 로", "emotion": "smile", "pose": "present", "at": "+0.3"},
   right={"who": "emp", "title": "참이슬", "emotion": "happy", "pose": "celebrate", "at": "우리말로"})
sh("crowd", 77, count=22, emotion="happy", set="street", labels=[lab("소주는 계속 팔렸다", "계속", "gold", size=110)])
sh("chart", [78, 79], board="chalk", chart={"type": "bar", "values": [1000, 17000], "labels": ["연평균 영업이익", "남은 빚"], "suffix": "억", "title": "화의 뒤 (보도)", "show_values": True, "highlight": 1, "at": "+0.3"})
sh("icon", 80, icons=[{"name": "coins", "label": "장사는 된다", "at": "+0.2"}, {"name": "warning", "label": "빚이 너무 크다", "at": "빚이"}])
sh("closeup", [81, 82], who="m1", side="left", set="home", time="night", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "왜 지키지 못했을까?", "at": "장사가", "thought": True})

# ── 4장 · 채권자가 된 자문사
chap("채권자가 된 자문사", "4장")
sh("table", [83, 84], items=[{"type": "receipt", "title": "부실 채권", "rows": [["외환위기 뒤", "헐값 매물"]], "text": "빚 문서", "at": "+0.2", "ring_at": "헐값에"}])
sh("wide", [85, 86], set="office", era="modern", wall="grey", time="day", tag="외환위기 뒤",
   chars=[ch("gs", 960, "smug", "present", enter="right")],
   lower_third={"name": "골드만삭스", "sub": "미국 투자은행", "at": "골드만삭스였습니다"},
   labels=[lab("자문사가 채권자로? (진로 측 주장, 보도)", "자문을", "red", x=960, y=230, size=75)])
sh("counter", [87, 88], value={"from": 0, "to": 5400, "suffix": "억 원", "at": "+0.3", "color": "red"}, caption="액면 4억 4,900만 달러 (블룸버그 인용 보도)", icon="moneybag")
sh("icon", [("n", 89, 0), ("n", 89, 1)], icons=[{"name": "moneybag", "text": "1.9~2.4조", "label": "골드만삭스 측이 본 진로 가치 (보도)", "at": "+0.2"}, {"name": "chart_down", "text": "절반", "label": "진로가 매긴 가치는 그 절반? (보도)", "at": "절반에"}])
sh("versus", [89, 90], colors=["#D8E8F6", "#F6C7B6"], left={"who": "jjh", "title": "외자 1조 600억으로 버티기", "emotion": "confident", "pose": "explain", "at": "+0.3"},
   right={"who": "gs", "title": "대주주를 위한 계획", "emotion": "angry", "pose": "arms_crossed", "at": "반박했다고"})
sh("table", [91, 92], items=[{"type": "letter", "title": "2003년 4월 3일 (DART)", "text": "회사정리절차 개시 신청 = 법정관리", "at": "+0.2", "ring_at": "법정관리라고"}])
sh("icon", [93, 94], icons=[{"name": "book", "label": "신청인: 채권자 세나 인베스트먼츠 (DART)", "at": "+0.2"}, {"name": "warning", "label": "골드만삭스 측 신청 (보도)", "at": "언론은"}])
sh("wide", 95, set="office", era="modern", wall="blue", time="day", tag="2003년 5월 14일",
   chars=[ch("jdg", 960, "calm", "present")],
   labels=[lab("법정관리 개시 결정 (DART)", "개시를", "gold", x=960, y=230, size=100)],
   stamp={"text": "개시", "at": "결정합니다", "color": "red"})
sh("title", 96, text="네 번째 '혹'")
sh("chart", [97, 98], board="white", chart={"type": "bar", "values": [64, 36], "labels": ["반대", "그 밖"], "suffix": "%", "title": "법정관리 개시에 대한 채권자 (보도)", "show_values": True, "highlight": 0, "at": "+0.3"},
   labels=[lab("그래도 법원은 개시", "그래도", "red")])
sh("walk", [99, 100], set="street", time="dusk", chars=[ch("jjh", 0, "sad", "idle")],
   labels=[lab("창업 79년 만에 집안의 손을 떠나다 (계산)", "79년", "cream", x=1350, y=260, size=80)])
sh("table", [101, 103], items=[{"type": "newspaper", "title": "2003년 (보도)", "text": "장진호 회장 사기대출 등 혐의 구속", "at": "+0.2"},
   {"type": "receipt", "title": "2004년 선고 (보도)", "rows": [["징역", "2년 6개월"], ["집행유예", "5년"]], "text": "유죄", "at": "형량은"}])
sh("icon", [104, 105], icons=[{"name": "book", "label": "영화 '소주전쟁' (2025년)", "at": "+0.2"}, {"name": "warning", "label": "영화는 각색 · 실제 사실과 다름", "at": "각색된"}])
sh("table", 106, items=[{"type": "contract", "title": "2004년 4월 (DART)", "text": "정리계획안 인가", "at": "+0.2", "stamp": {"text": "인가", "at": "인가했다고"}}])
sh("closeup", 107, who="m1", side="left", set="home", time="day", emotion="thinking", pose="explain",
   labels=[lab("새 주인을 찾는 매물", "매물이", "gold", x=1350, y=860, size=100)])

# ── 5장 · 맥주 회사의 3조 원 베팅
chap("맥주 회사의 3조 원 베팅", "5장")
sh("table", [108, 109], items=[{"type": "receipt", "title": "2004년 진로 (보도)", "rows": [["매출", "6,900억"], ["영업이익", "1,930억"]], "text": "알짜", "at": "+0.2"}])
sh("chart", [110, 111], board="chalk", chart={"type": "bar", "values": [55.3, 92.7], "labels": ["전국", "수도권"], "suffix": "%", "title": "진로 소주 점유율 2004년 (보도)", "show_values": True, "highlight": 1, "at": "+0.3"})
sh("closeup", 112, who="m1", side="right", set="home", time="day", emotion="smug", pose="hips",
   labels=[lab("빚만 빼면 알짜", "빚만", "gold", x=600, y=860, size=110)])
sh("wide", [113, 115], set="board", time="day", tag="2005년 4월 1일",
   chars=[ch("park", 760, "confident", "present", enter="left"), ch("emp", 1300, "nervous", "idle")],
   labels=[lab("우선협상대상자: 하이트맥주 컨소시엄 (DART)", "우선협상대상자로", "gold", x=960, y=230, size=75), lab("1996년 맥주 1위 탈환 (회사 연혁)", "되찾은", "cream", x=960, y=380, size=75)],
   stamp={"text": "맥주 1등 vs 소주 1등", "at": "사려는", "color": "red"})
sh("closeup", [116, ("n", 117, 0)], who="park", side="left", set="office", time="day", emotion="confident", pose="explain",
   lower_third={"name": "박문덕", "sub": "당시 하이트맥주 회장 (2000년 취임)", "at": "박문덕"})
sh("table", [117, 118], hand="park", items=[{"type": "contract", "title": "2005년 (DART)", "text": "계약금 3,428억 → 8월 3일 인수대금 3조 4,288억 원 완납", "at": "+0.2", "stamp": {"text": "완납", "at": "모두"}}])
sh("icon", 119, icons=[{"name": "warning", "text": "3조 4,100억", "label": "보도마다 다른 금액", "at": "+0.2"}])
sh("skyline", [120, 121], time="day", tag="2005년 9월 27일", labels=[lab("회사정리절차 종결 (DART)", "끝났다고", size=100), lab("부도 8년 만 (계산)", "8년", "cream", y=420)])
sh("title", 122, text="다섯 번째 '혹'")
sh("versus", [123, 124], colors=["#D8F0D8", "#F6C7B6"], left={"who": "m1", "title": "적정가 3조 원 (보도)", "emotion": "calm", "pose": "explain", "at": "+0.3"},
   right={"who": "park", "title": "실제 3조 4,288억", "emotion": "nervous", "pose": "stressed", "at": "4,000억"},
   stamp={"text": "+4,000억 넘게 (계산)", "at": "4,000억", "color": "red"})
sh("closeup", 125, who="park", side="right", set="office", time="night", emotion="worried", pose="think",
   labels=[lab("오래 남은 청구서", "청구서로", "red", x=600, y=860, size=110)])
sh("table", [126, 127], items=[{"type": "contract", "title": "재무적 투자자 약정 (보도)", "text": "지분 되사 주기 3,545억 원 (2009년)", "at": "+0.2", "stamp": {"text": "청구서", "at": "3,545억"}}])
sh("crowd", 128, count=18, emotion="nervous", set="void", labels=[lab("비싸게 샀다? (보도)", "비싸게", "red", size=110)])
sh("skyline", [129, 131], time="day", tag="2009~2011년", labels=[lab("2009년 10월 재상장 (보도)", "상장했다고", size=95), lab("2011년 9월 1일 합병 → 하이트진로 (DART)", "하이트진로가", "gold", y=420)])
sh("counter", 132, value={"from": 0, "to": 17279, "suffix": "억 원+", "at": "+0.3", "color": "green"}, caption="합병 회사 연 매출 (보도)", icon="building")
sh("versus", 133, colors=["#D8E8F6", "#FFF3D6"], left={"who": "park", "title": "하이트", "emotion": "confident", "pose": "hips", "at": "+0.3"},
   right={"who": "founder", "title": "진로", "emotion": "sad", "pose": "shrug", "at": "맨"})
sh("closeup", [134, 135], who="m1", side="left", set="home", time="dusk", emotion="thinking", pose="point",
   bubble={"who": "m1", "text": "제값을 했을까?", "at": "제값을", "thought": True})

# ── 6장 · 돌아온 두꺼비
chap("돌아온 두꺼비", "6장")
sh("walk", [136, 137], set="street", time="night", chars=[ch("founder", 0, "sad", "idle")],
   labels=[lab("무대 뒤의 두꺼비", "무대", "cream", x=1350, y=260, size=100)])
sh("counter", 138, value={"from": 0, "to": 200, "suffix": "억 병", "at": "+0.3", "color": "gold"}, caption="참이슬 누적 판매 · 2012년 (회사 연혁)", icon="trophy")
sh("chart", [139, 141], board="white", chart={"type": "bar", "values": [18902, 18856], "labels": ["2016년", "2018년"], "suffix": "억", "title": "연결 매출 (DART)", "show_values": True, "highlight": 1, "at": "+0.3"},
   labels=[lab("제자리걸음", "제자리걸음이었습니다", "red")])
sh("closeup", 142, who="park", side="left", set="office", time="night", emotion="worried", pose="think",
   labels=[lab("2018년 영업이익 904억 (DART)", "904억", "red", x=1350, y=860, size=90)])
sh("counter", 143, value={"from": 0, "to": 16600, "suffix": "원", "at": "+0.3"}, caption="2018년 마지막 거래일 주가 (네이버 증권)", icon="calendar")
sh("table", [144, 146], items=[{"type": "newspaper", "title": "2019년 카드 1 (보도)", "text": "새 맥주 테라 · 101일 만에 1억 병+", "at": "+0.2", "ring_at": "101일"}])
sh("wide", [147, 149], set="street", shop="진로", time="day", tag="2019년 4월",
   chars=[ch("cust", 640, "excited", "point"), ch("emp", 1280, "happy", "celebrate")],
   labels=[lab("카드 2: 두꺼비의 귀환", "두꺼비", "gold", x=960, y=230, size=100), lab("진로이즈백 · 뉴트로 (보도)", "뉴트로", "cream", x=960, y=380, size=80)],
   stamp={"text": "귀환", "at": "진로이즈백이라고", "color": "red"})
sh("title", 150, text="여섯 번째 '혹'")
sh("counter", [151, 152], value={"from": 0, "to": 1104, "suffix": "만 병", "at": "+0.3", "color": "green"}, caption="출시 72일 만 (보도)", icon="gift",
   compare={"text": "1년 목표 1,000만 병을 두 달여 만에", "icon": "target", "at": "목표였던"})
sh("chart", [153, 154], board="chalk", chart={"type": "bar", "values": [1104, 10053], "labels": ["72일", "7개월"], "suffix": "만 병", "title": "진로 누적 판매 (보도)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"})
sh("versus", 155, colors=["#FFF3D6", "#D8E8F6"], left={"who": "m1", "title": "30~40대: 추억", "emotion": "smile", "pose": "hold", "at": "+0.3"},
   right={"who": "cust", "title": "젊은 층: 새로움", "emotion": "excited", "pose": "point", "at": "젊은"})
sh("crowd", [156, 157], count=28, emotion="excited", set="street", labels=[lab("병 밖으로 나온 두꺼비", "뛰쳐나왔습니다", "gold", size=100), lab("굿즈 · 글로벌 모델 광고 (DART)", "굿즈와", "cream", y=420)])
sh("chart", [158, 159], board="white", chart={"type": "bar", "values": [66.1, 14.9], "labels": ["하이트진로", "2위 회사"], "suffix": "%", "title": "2022년 소주 내수 점유율 (보도)", "show_values": True, "highlight": 0, "at": "+0.3"})
sh("closeup", 160, who="m1", side="right", set="home", time="day", emotion="happy", pose="celebrate",
   labels=[lab("숫자도 따라왔다", "따라왔습니다", "green", x=600, y=860, size=110)])
sh("table", [161, 162], items=[{"type": "receipt", "title": "2020년 연결 (DART)", "rows": [["매출", "2조 2,563억"], ["영업이익", "1,985억"]], "text": "2배+", "at": "+0.2", "ring_at": "두"}])
sh("counter", [163, 165], value={"from": 16600, "to": 47050, "suffix": "원", "at": "+0.3", "color": "green"}, caption="2020년 6월 장중 고점 (네이버 증권 월봉)", icon="chart_up",
   compare={"text": "세 배 가까이 (계산)", "icon": "trophy", "at": "세"})
sh("wide", 166, set="office", era="modern", wall="teal", time="day",
   chars=[ch("founder", 760, "excited", "celebrate"), ch("emp", 1250, "happy", "wave")],
   labels=[lab("다시 일어선 두꺼비?", "일으킨", "gold", x=960, y=230, size=110)])

# ── 7장 · 줄지 않은 배당, 줄어든 이익
chap("줄지 않은 배당, 줄어든 이익", "7장")
sh("closeup", 167, who="m1", side="left", set="home", time="dusk", emotion="worried", pose="think",
   labels=[lab("다시 무거워진 숫자", "무거워집니다", "red", x=1350, y=860, size=100)])
sh("chart", [168, 170], board="white", chart={"type": "bar", "values": [22563, 22029, 24976], "labels": ["2020", "2021", "2022"], "suffix": "억", "title": "연결 매출 (DART)", "show_values": True, "highlight": 1, "at": "+0.3"},
   labels=[lab("2023년 영업이익 1,239억 (DART)", "1,239억", "red")])
sh("icon", [171, 173], icons=[{"name": "chart_up", "text": "2조 5,992억", "label": "2024년 매출 (DART)", "at": "+0.2"}, {"name": "trophy", "text": "최대", "label": "최근 10년 매출 (DART 계산)", "at": "10년"}, {"name": "coins", "text": "2,081억", "label": "2024년 영업이익 (DART)", "at": "2,081억"}])
sh("skyline", 174, time="night", tag="2025년", labels=[lab("꺾인 숫자", "꺾입니다", "red", size=140)])
sh("table", [175, 177], items=[{"type": "receipt", "title": "2025년 연결 (DART)", "rows": [["매출", "2조 4,986억 -3.9%"], ["영업이익", "1,723억 -17.2%"], ["순이익", "411억 -57.1%"]], "text": "급감", "at": "+0.2", "ring_at": "순이익은"}])
sh("icon", [178, 179], icons=[{"name": "warning", "label": "무형자산 손상 (DART)", "at": "+0.2"}, {"name": "chart_down", "label": "고물가 · 소비 위축 · 가볍게 마시기 (DART)", "at": "고물가와"}])
sh("title", 180, text="일곱 번째 '혹'")
sh("closeup", 181, who="ceo2", side="right", set="office", time="day", emotion="smug", pose="hips",
   labels=[lab("배당은 그대로", "줄지", "gold", x=600, y=860, size=110)])
sh("counter", [182, 184], value={"from": 0, "to": 117.9, "suffix": "%", "at": "+0.3", "color": "red"}, caption="2025년 배당성향 (DART)", icon="coins",
   compare={"text": "주당 700원 · 총 489억 원 (DART)", "icon": "moneybag", "at": "700원"})
sh("chart", [185, 186], board="chalk", chart={"type": "bar", "values": [50.86, 49.14], "labels": ["하이트진로홀딩스", "그 밖의 주주"], "suffix": "%", "title": "보통주 지분 (DART)", "show_values": True, "highlight": 0, "at": "+0.3"},
   labels=[lab("배당 절반가량 → 지주회사 (계산)", "절반가량은", "gold")])
sh("wide", [187, 189], set="board", time="day", tag="2025년 12월 30일",
   chars=[ch("ceo2", 960, "confident", "present", enter="right")],
   lower_third={"name": "장인섭", "sub": "새 대표이사 (DART)", "at": "장인섭"},
   labels=[lab("내부 출신 부사장 (DART)", "내부", "cream", x=960, y=230, size=95)],
   stamp={"text": "대표 교체", "at": "물러나고", "color": "red"})
sh("icon", [("n", 190, 0), ("n", 190, 2)], icons=[{"name": "gift", "label": "2026년 8월 테라 스파클링 품귀 (DART)", "at": "+0.2"}, {"name": "trophy", "text": "8억 병+", "label": "켈리 누적 · 2026년 9월까지 (DART)", "at": "켈리는"}])
sh("counter", [190, 191], value={"from": 25, "to": 15.7, "suffix": "도", "at": "+0.3", "color": "sky"}, caption="2026년 6월 참이슬 도수 (DART)", icon="chart_down")
sh("table", [192, 194], items=[{"type": "letter", "title": "생산중단 공시 2026.9.9 (DART)", "text": "익산공장 생산 종료 · 10월 16일 · 전주공장으로 이전", "at": "+0.2", "stamp": {"text": "1.68%", "at": "1.68%"}}])
sh("walk", 195, set="street", time="dusk", chars=[ch("emp", 0, "sad", "idle")],
   labels=[lab("주가도 같은 길", "주가도", "red", x=1350, y=260, size=100)])
sh("chart", [196, 197], board="chalk", chart={"type": "bar", "values": [47050, 13830], "labels": ["2020년 6월 고점", "2026년 6월 저점"], "suffix": "원", "title": "장중 주가 (네이버 증권)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"},
   labels=[lab("-70% 넘게 (계산)", "70%", "red")])

# ── 8장 · 1만 6,710원에 걸린 변수
chap("1만 6,710원에 걸린 변수", "8장")
sh("closeup", 198, who="m1", side="left", set="home", time="day", emotion="confident", pose="point",
   labels=[lab("지금 주가에 걸린 변수", "변수입니다", "gold", x=1350, y=860, size=95)])
sh("counter", [199, 200], value={"from": 0, "to": 16710, "suffix": "원", "at": "+0.3"}, caption="2026년 12월 8일 종가 (네이버 증권)", icon="calendar",
   compare={"text": "2018년 말 1만 6,600원과 거의 같은 값", "icon": "hourglass", "at": "두꺼비가"})
sh("icon", [201, ("n", 203, 0)], icons=[{"name": "chart_down", "text": "-64%", "label": "고점 4만 7,050원 대비 (계산)", "at": "+0.2"}, {"name": "building", "text": "1.17조", "label": "시가총액 (네이버 증권 · 계산)", "at": "시가총액은"}, {"name": "chart_up", "text": "1만 9,300원", "label": "52주 최고가 (네이버 증권)", "at": "52주"}])
sh("title", 203, text="여덟 번째 '혹'")
sh("versus", [204, 205], colors=["#FFF3D6", "#F6C7B6"], left={"who": "park", "title": "2005년 진로 인수 3조 4,288억", "emotion": "confident", "pose": "present", "at": "+0.3"},
   right={"who": "ceo2", "title": "지금 회사 전체 약 1조 1,700억", "emotion": "shocked", "pose": "facepalm", "at": "3분의"},
   stamp={"text": "3분의 1 남짓 (계산)", "at": "3분의", "color": "red"})
sh("table", [206, 209], items=[{"type": "receipt", "title": "2026년 3분기 연결 (DART)", "rows": [["매출", "6,324억 -5.5%"], ["영업이익", "577억 +6.2%"], ["순이익", "287억 -15.5%"]], "text": "3분기", "at": "+0.2", "ring_at": "순이익은"}])
sh("icon", [210, 212], icons=[{"name": "book", "label": "분기보고서 숫자 사용 (DART)", "at": "+0.2"}, {"name": "coins", "text": "1,786억", "label": "1~9월 영업이익 (DART)", "at": "1월부터"}, {"name": "target", "text": "8.63%", "label": "외국인 지분율 · PBR 약 1배 (네이버)", "at": "외국인"}])
sh("list", [213, 215], number=1, text="다음 실적", who="m1", emotion="thinking", badge="gold")
sh("counter", [216, 217], value={"from": 0, "to": 92, "suffix": "억 원 손실", "at": "+0.3", "color": "red"}, caption="2025년 4분기 영업손익 (DART 계산)", icon="calendar")
sh("list", 218, number=2, text="배당 700원", who="m1", emotion="worried", badge="sky")
sh("counter", [219, 220], value={"from": 0, "to": 4.2, "suffix": "%", "at": "+0.3", "color": "gold"}, caption="배당 700원 ÷ 1만 6,710원 (계산)", icon="coins")
sh("list", [221, 222], number=3, text="베트남 공장", who="m1", emotion="confident", badge="red")
sh("icon", [223, ("n", 224, 0)], icons=[{"name": "house", "label": "국내는 덜 마시는 시대", "at": "+0.2"}, {"name": "calendar", "top": "출자 마감", "text": "26.12.31", "label": "베트남 법인 · 한 해 연기 (DART)", "at": "베트남"}])
sh("title", 224, text="체크할 숫자 3")
sh("counter", 225, value={"from": 0, "to": 92, "suffix": "억 원 손실", "at": "+0.3", "color": "red"}, caption="① 작년 4분기 영업손익 → 올해는? (DART 계산)", icon="target")
sh("icon", 226, icons=[{"name": "coins", "text": "700원", "label": "② 주당 배당 유지 여부 (DART)", "at": "+0.2"}])
sh("table", 227, items=[{"type": "letter", "title": "③ 기업가치 제고 계획 (DART)", "text": "베트남 생산공장 2026년 말 가동 예정", "at": "+0.2", "ring_at": "베트남"}])
sh("map", 228, places=[{"name": "1924 평남 용강 술도가", "x": 520, "y": 600}, {"name": "지금 · 두꺼비의 다음 길", "x": 1350, "y": 520}], vehicle="car", at="+0.3")
sh("closeup", [229, 230], who="m1", side="left", set="home", time="dusk", emotion="calm", pose="explain",
   stamp={"text": "소주 밖의 빚", "at": "무너뜨린", "color": "red"})
sh("wide", [231, 234], set="office", era="modern", wall="cream", time="day",
   chars=[ch("cust", 600, "smile", "wave"), ch("m1", 960, "happy", "wave"), ch("emp", 1320, "smile", "celebrate")],
   labels=[lab("구독 · 좋아요", "구독과", "lime", x=960, y=230, size=130), lab("출처는 설명란", "출처는", "cream", x=960, y=420)],
   polaroid={"at": "출처는", "who": "cust", "caption": "다시 돌아온 그 두꺼비"})

# 빈 화면 방지(2026-11-20 검수): 그래픽 장면의 첫 요소는 장면 시작 직후에 나오게 하고, 나머지만 대사 낱말에 맞춘다
for d in X:
    k = d.get("kind")
    if k == "icon" and d.get("icons"): d["icons"][0]["at"] = "+0.2"
    if k == "table" and d.get("items"): d["items"][0]["at"] = "+0.2"
    if k == "chart" and d.get("chart"): d["chart"]["at"] = "+0.3"
    if k == "counter" and d.get("value"): d["value"]["at"] = "+0.3"

story = {"title": "진로_v2", "mood": "dramatic", "pattern": 4,
  "pattern_info": {"name": "진로", "question": "두꺼비 소주 진로는 왜 맥주 회사에 팔렸을까?"},
  "cast": {
    "founder": {"skin": "light", "outfit": "suit", "color": "#3A4A3A", "shirt": "#F2F2F2", "tie": "#2E7D4F", "hair": "short", "hair_col": "#2A2420"},
    "jjh": {"skin": "fair", "outfit": "suit", "color": "#2F3540", "shirt": "#F2F2F2", "tie": "#C8A040", "hair": "slick", "hair_col": "#1E1A18"},
    "rival": {"skin": "tan", "outfit": "suit", "color": "#5A4A3A", "shirt": "#E8E8E8", "tie": "#8C2F2F", "hair": "short", "hair_col": "#2A2420"},
    "gs": {"skin": "light", "outfit": "suit", "color": "#1E2A3A", "shirt": "#E8E8E8", "tie": "#5E8CC8", "hair": "slick", "hair_col": "#3A2C22", "glasses": True},
    "jdg": {"skin": "light", "outfit": "suit", "color": "#1E1A18", "shirt": "#F2F2F2", "tie": "#1E1A18", "hair": "bald", "glasses": True},
    "park": {"skin": "tan", "outfit": "suit", "color": "#143E8D", "shirt": "#F2F2F2", "tie": "#0096D6", "hair": "short", "hair_col": "#2A2420"},
    "ceo2": {"skin": "fair", "outfit": "suit", "color": "#2A3A5A", "shirt": "#F2F2F2", "tie": "#0096D6", "hair": "short", "hair_col": "#3A2C22", "glasses": True},
    "m1": {"skin": "fair", "outfit": "hoodie", "color": "#5E8C6A", "hair": "curly", "hair_col": "#3A2C22"},
    "cust": {"skin": "fair", "outfit": "hoodie", "color": "#E39A3B", "hair": "long", "hair_col": "#2A2420"},
    "emp": {"skin": "light", "outfit": "sweater", "color": "#2E7D4F", "hair": "short", "hair_col": "#3A2C22"}},
  "shots": X}
for d in X:
    if d.get("kind") == "walk":
        for c in d.get("chars", []): c.pop("x", None)
json.dump(story, open(os.path.join(P, "story.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(X), "shots")
