#!/usr/bin/env python3
"""모나미 '153 볼펜' v2 스토리보드 (CEO 시리즈 37편 · 생활 추억 브랜드, 20분형, 질문형 제목).
구조: 1960 광신화학공업사·1962 박람회·1963 153(15원, 이름 세 가지 설) → 국민 볼펜(34억 자루 보도, 점유율 41%)
→ 2021 용인 땅 830억 매각(순이익 157억 vs 영업이익 51억) → 영업손실 3년 연속 확대(23→38→59억) → 세 번의 랠리
(2019 불매·2025 트럼프 펜) → 2026 시총 300억 기준 → 애국 매수(1,260→3,730원) → 관리종목·가처분(상폐 절차 유예)
→ 지금 1,003원에 걸린 변수(500억=약 2,646원, 1,000원 선, 법적 다툼, 연간 실적).
실존 인물(송삼석·송하경·송하윤·송재화)은 닮게 그리지 않는 일반 퍼펫 + 이름표만. 두 대통령은 인물로 그리지 않고 신문 소품으로만.
로고·제품 사진 재현 없음(볼펜은 일반 아이콘 소품). 진행 중 법적 다툼은 결과를 단정하지 않는다."""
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
sh("wide", [0, 1], set="street", shop="문구점", time="day", tag="1963 → 2026",
   chars=[ch("m1", 760, "thinking", "think", beats=[{"at": "주가는,", "pose": "point", "emotion": "shocked"}])],
   props=[{"icon": "book", "x": 1450, "y": 760, "s": 0.7, "at": "+0"}],
   labels=[lab("153 볼펜", "+0", "gold", x=1350, y=240, size=120), lab("63년 팔렸는데 주가는?", "63년", "cream", x=1350, y=400, size=75)])
sh("counter", [2, 3], value={"from": 15, "to": 1003, "suffix": "원", "at": "+0.3", "color": "red"}, caption="1963년 볼펜 한 자루 15원 (보도) → 12월 11일 종가 (네이버 증권)", icon="calendar",
   compare={"text": "볼펜 값과 주가가 같은 '원' 단위", "icon": "coins", "at": "1,003원에"})
sh("chart", [4, 6], board="chalk", chart={"type": "bar", "values": [190, 729], "labels": ["시가총액", "주주 몫 자본 (9월 말)"], "suffix": "억", "title": "모나미 (네이버 증권 · DART)", "show_values": True, "highlight": 0, "at": "+0.3"},
   labels=[lab("장부의 4분의 1 (계산)", "4분의", "red")])
sh("icon", [7, 8], icons=[{"name": "chart_up", "text": "x3", "label": "7월 보름 만에 (네이버 계산)", "at": "+0.2"}, {"name": "warning", "label": "석 달 뒤 관리종목 (거래소)", "at": "관리종목이"}])
sh("closeup", 9, who="m1", side="right", set="home", time="day", emotion="shocked", pose="facepalm",
   bubble={"who": "m1", "text": "국민 볼펜이 관리종목?", "at": "숫자만", "thought": True})
sh("list", [10, 11], number=1, text="이름 · 땅 · 트럼프의 펜 · 애국 매수", who="m1", emotion="confident", badge="red")
sh("icon", 12, icons=[{"name": "target", "label": "지금 주가에 걸린 변수", "at": "+0.2"}, {"name": "chart_up", "label": "숫자로 정리", "at": "숫자로"}])

# ── 1장 · 15원짜리 볼펜 한 자루
chap("15원짜리 볼펜 한 자루", "1장")
sh("wide", [13, 15], set="office", era="old", wall="cream", time="day", tag="1960년",
   chars=[ch("song", 960, "confident", "present", enter="left")],
   labels=[lab("광신화학공업사 설립 (공식 연혁)", "광신화학공업사", "gold", x=960, y=230, size=80), lab("회화구류 생산", "회화구류를", "cream", x=960, y=380, size=70)])
sh("closeup", 16, who="song", side="left", set="office", time="day", emotion="calm", pose="explain",
   lower_third={"name": "송삼석", "sub": "창업자 (보도)", "at": "+0.2"})
sh("skyline", [17, 19], time="day", tag="1962년 · 서울 경복궁", labels=[lab("국제산업박람회 (보도)", "국제산업박람회에", "gold", size=110), lab("처음 본 볼펜", "볼펜을", "cream", y=420)])
sh("closeup", [20, 21], who="song", side="right", set="office", time="night", emotion="worried", pose="stressed",
   labels=[lab("잉크도, 볼도 없다", "문제는", "red", x=600, y=860, size=100)])
sh("map", 22, places=[{"name": "일본 오토 볼펜", "x": 1500, "y": 520}, {"name": "서울 모나미", "x": 1250, "y": 600}], vehicle="ship", at="+0.3",
   labels=[lab("기술 전수 (보도)", "전수받았다고", "cream")])
sh("wide", [23, 24], set="office", era="old", wall="teal", time="day", tag="1963년 5월 1일 (보도)",
   chars=[ch("song", 760, "excited", "celebrate"), ch("emp", 1250, "happy", "present")],
   props=[{"icon": "book", "x": 1500, "y": 760, "s": 0.6, "at": "+0"}],
   labels=[lab("153 볼펜 생산 개시 (공식)", "153", "gold", x=960, y=230, size=100)])
sh("counter", [25, 26], value={"from": 0, "to": 15, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="1963년 한 자루 값 (보도)", icon="coins",
   compare={"text": "신문 한 부 값 (보도)", "icon": "book", "at": "신문"})
sh("icon", 27, icons=[{"name": "gift", "text": "5개", "label": "부품 수 (보도)", "at": "+0.2"}])
sh("title", 28, text="첫 번째 '혹'")
sh("table", [29, 32], items=[{"type": "newspaper", "title": "영자 신문 2010 (보도)", "text": "15원 + 1963년의 3", "at": "+0.2"},
   {"type": "newspaper", "title": "국내 신문 2025 (보도)", "text": "세 번째 제품", "at": "세"},
   {"type": "letter", "title": "기사 2014 (보도)", "text": "요한복음 물고기 153마리", "at": "요한복음에서", "stamp": {"text": "설 3개", "at": "153마리에서"}}])
sh("closeup", 33, who="m1", side="left", set="home", time="day", emotion="smile", pose="point",
   labels=[lab("이름 하나에 이야기 셋", "이름", "gold", x=1350, y=860, size=95)])
sh("icon", 34, icons=[{"name": "heart", "text": "MON + AMI", "label": "프랑스어 '내 친구' (보도)", "at": "+0.2"}])
sh("table", [35, 36], hand="song", items=[{"type": "contract", "title": "1967년 12월 (DART)", "text": "모나미화학공업 주식회사 설립", "at": "+0.2", "stamp": {"text": "설립", "at": "세워졌다고"}}])
sh("icon", [37, 38], icons=[{"name": "chart_up", "top": "1973.6.26", "text": "상장", "label": "유가증권시장 (DART)", "at": "+0.2"}, {"name": "book", "top": "1974.3", "text": "모나미", "label": "사명 변경 (DART)", "at": "1974년"}])
sh("closeup", 39, who="song", side="right", set="office", time="dusk", emotion="smug", pose="hips",
   labels=[lab("볼펜 이름 = 회사 이름", "집어삼킨", "cream", x=600, y=860, size=95)])
sh("closeup", [40, 41], who="m1", side="right", set="home", time="night", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "몇 자루나 팔렸을까?", "at": "몇", "thought": True})

# ── 2장 · 모두의 필통에 있던 볼펜
chap("모두의 필통에 있던 볼펜", "2장")
sh("title", 42, text="두 번째 '혹'")
sh("counter", [43, 44], value={"from": 0, "to": 34, "suffix": "억 자루", "at": "+0.3", "color": "gold"}, caption="2010년 기준 누적 판매 (보도)", icon="trophy",
   compare={"text": "국민 1명당 수십 자루 (계산)", "icon": "heart", "at": "수십"})
sh("icon", [45, 47], icons=[{"name": "book", "top": "1963", "text": "사인펜", "label": "매직펜도 (공식)", "at": "+0.2"}, {"name": "gift", "text": "프러스펜", "label": "네임펜 · 보드마카 (공식)", "at": "프러스펜,"}])
sh("wide", [48, 50], set="street", shop="성수동 공장", time="day", tag="1963 · 1970 · 1988",
   chars=[ch("emp", 760, "happy", "present"), ch("emp2", 1150, "smile", "idle")],
   labels=[lab("1988 안산 새 공장 (공식)", "안산에", "gold", x=960, y=230, size=85)])
sh("map", [51, 53], places=[{"name": "태국 1989", "x": 1100, "y": 760}, {"name": "상하이 2001", "x": 1250, "y": 520}, {"name": "폴란드 2001", "x": 520, "y": 380}], vehicle="plane", at="+0.3",
   labels=[lab("1990 항소: 파카·워터맨 수입 (공식)", "파카와", "cream")])
sh("table", [54, 55], hand="song", items=[{"type": "contract", "title": "2000년 2월 17일 (DART)", "text": "송삼석 → 장남 송하경 증여", "at": "+0.2", "stamp": {"text": "최대주주", "at": "최대주주는"}}])
sh("closeup", 56, who="hk", side="left", set="office", time="day", emotion="confident", pose="present",
   lower_third={"name": "송하경", "sub": "2대 최대주주 (DART)", "at": "+0.2"},
   labels=[lab("창립 50주년", "50주년을", "gold", x=1350, y=860, size=100)])
sh("table", [57, 59], items=[{"type": "receipt", "title": "2010년 9월 (DART)", "rows": [["안산 공장 부지", "203억"]], "text": "매각", "at": "+0.2", "ring_at": "203억"},
   {"type": "letter", "title": "사업보고서 (DART)", "text": "생산 부문 아웃소싱", "at": "아웃소싱을"}])
sh("chart", [60, 63], board="white", chart={"type": "bar", "values": [43, 42, 41], "labels": ["2022년", "2023년", "2024년"], "suffix": "%", "title": "주요 문구 5개사 중 모나미 매출 비중 (DART)", "show_values": True, "highlight": 2, "trend": "down", "at": "+0.3"},
   labels=[lab("2024년 단독 매출 947억 (DART)", "947억", "cream")])
sh("closeup", 64, who="m1", side="right", set="home", time="day", emotion="thinking", pose="explain",
   labels=[lab("1등, 그러나 몫은 줄어", "1등", "gold", x=600, y=860, size=100)])
sh("icon", [65, 66], icons=[{"name": "laptop", "label": "문서 자동화 (DART)", "at": "+0.2"}, {"name": "chart_down", "label": "인구 감소 → 필기 수요 감소 (DART)", "at": "인구"}])
sh("walk", 67, set="street", time="dusk", chars=[ch("song", 0, "calm", "idle")],
   labels=[lab("창업자 2022년 별세 (보도)", "2022년에", "cream", x=1350, y=260, size=85)])
sh("closeup", 68, who="m1", side="left", set="home", time="night", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "볼펜 말고 무엇으로?", "at": "무엇으로", "thought": True})

# ── 3장 · 땅을 판 해의 이익
chap("땅을 판 해의 이익", "3장")
sh("icon", [69, 71], icons=[{"name": "trophy", "top": "2014", "text": "153 리미티드", "label": "고급 필기구 (공식)", "at": "+0.2"}, {"name": "gift", "top": "2017 · 2018", "text": "골드 · 네오", "label": "153 만년필 (공식)", "at": "골드,"}])
sh("wide", [72, 73], set="street", shop="컨셉스토어", time="day", tag="2015년",
   chars=[ch("cust", 760, "excited", "celebrate"), ch("emp", 1200, "smile", "present")],
   labels=[lab("문구 업계 첫 컨셉스토어 (공식)", "컨셉스토어를", "gold", x=960, y=230, size=80)])
sh("table", [74, 77], items=[{"type": "contract", "title": "2022년 3월 주총 (DART)", "text": "사업 목적: 화장품 제조·판매", "at": "+0.2", "stamp": {"text": "추가", "at": "정관에"}},
   {"type": "letter", "title": "모나미코스메틱 (공식)", "text": "용인 공장 신축 · 색조 OEM/ODM", "at": "모나미코스메틱"}])
sh("closeup", 78, who="m1", side="right", set="home", time="day", emotion="thinking", pose="think",
   labels=[lab("장부를 움직인 건?", "장부를", "cream", x=600, y=860, size=100)])
sh("table", [79, 80], hand="hk", items=[{"type": "contract", "title": "2021년 9월 30일 (DART)", "text": "용인 수지구 동천동 땅·건물", "at": "+0.2", "stamp": {"text": "830억", "at": "830억"}}])
sh("title", 81, text="세 번째 '혹'")
sh("chart", [82, 85], board="chalk", chart={"type": "bar", "values": [157, 51], "labels": ["순이익", "영업이익"], "suffix": "억", "title": "2021년 연결 (DART)", "show_values": True, "highlight": 1, "at": "+0.3"},
   labels=[lab("이유: 투자부동산 처분이익 (DART)", "투자부동산", "gold")])
sh("counter", [86, 88], value={"from": 1322, "to": 1495, "suffix": "억 원", "at": "+0.3", "color": "green"}, caption="2022년 매출 · 최근 5년 최대 (DART)", icon="chart_up",
   compare={"text": "영업이익 63억 (DART)", "icon": "coins", "at": "영업이익도"})
sh("closeup", [89, 90], who="hk", side="left", set="office", time="day", emotion="worried", pose="think",
   labels=[lab("순이익 33억 · 기저효과 (DART)", "33억", "red", x=1350, y=860, size=90)])
sh("wide", [91, 92], set="street", shop="용인 새 공장", time="dusk", tag="2022년 11월",
   chars=[ch("emp", 760, "smile", "present"), ch("hk", 1200, "confident", "idle")],
   labels=[lab("물류창고 · 생산공장 신축 (DART)", "물류창고와", "gold", x=960, y=230, size=80)])
sh("closeup", 93, who="m1", side="right", set="home", time="night", emotion="worried", pose="think",
   bubble={"who": "m1", "text": "숫자가 거꾸로?", "at": "거꾸로", "thought": True})

# ── 4장 · 3년 연속 커진 적자
chap("3년 연속 커진 적자", "4장")
sh("counter", [94, 95], value={"from": 63, "to": -23, "suffix": "억 원", "at": "+0.3", "color": "red"}, caption="2023년 영업손익 (DART)", icon="chart_down",
   compare={"text": "적자 전환", "icon": "warning", "at": "적자로"})
sh("chart", [96, 97], board="white", chart={"type": "bar", "values": [-23, -38, -59], "labels": ["2023년", "2024년", "2025년"], "suffix": "억", "title": "연결 영업손익 (DART)", "show_values": True, "highlight": 2, "trend": "down", "at": "+0.3"})
sh("title", 98, text="네 번째 '혹'")
sh("chart", [99, 100], board="chalk", chart={"type": "bar", "values": [1415, 1331, 1310], "labels": ["2023년", "2024년", "2025년"], "suffix": "억", "title": "연결 매출 (DART)", "show_values": True, "highlight": 2, "trend": "down", "at": "+0.3"},
   labels=[lab("영업손실 3년 연속 확대", "3년", "red")])
sh("table", [101, 102], items=[{"type": "letter", "title": "공시가 밝힌 이유 (DART)", "text": "매출액 감소 · 매출원가율 증가", "at": "+0.2", "ring_at": "매출원가율"}])
sh("counter", [103, 104], value={"from": 0, "to": -107, "suffix": "억 원", "at": "+0.3", "color": "red"}, caption="2025년 순손익 (DART)", icon="moneybag",
   compare={"text": "환율 변동성 증가 (DART)", "icon": "warning", "at": "환율"})
sh("table", [105, 106], items=[{"type": "receipt", "title": "2025년 결산 배당 (DART)", "rows": [["주당", "30원"], ["총액", "약 5억 7,000만"]], "text": "적자 속 배당", "at": "+0.2", "ring_at": "30원,"}])
sh("closeup", [107, 108], who="m1", side="left", set="home", time="day", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "적자는 어디서?", "at": "적자는", "thought": True})
sh("chart", [109, 112], board="white", chart={"type": "bar", "values": [4, 0.4, -54], "labels": ["문구", "컴퓨터 소모품", "기타(특판·온라인·화장품)"], "suffix": "억", "title": "2026년 1~9월 부문 영업손익 (DART)", "show_values": True, "highlight": 2, "at": "+0.3"},
   labels=[lab("적자 대부분은 문구 밖 (계산)", "대부분이", "red")])
sh("icon", 113, icons=[{"name": "factory", "text": "20%", "label": "화장품 공장 가동률 (보도)", "at": "+0.2"}])
sh("table", [114, 116], items=[{"type": "contract", "title": "2025년 11월 11일 합병 (DART)", "text": "항소 · 모나미이미징솔루션즈 흡수", "at": "+0.2", "stamp": {"text": "합병", "at": "흡수합병했습니다"}}])
sh("wide", [117, 119], set="office", era="modern", wall="blue", time="day", tag="2026년 3월 31일",
   chars=[ch("hk", 600, "calm", "wave"), ch("hy", 960, "confident", "present", enter="right"), ch("jh", 1320, "smile", "idle")],
   lower_third={"name": "송하윤", "sub": "대표이사 (DART)", "at": "송하윤"},
   labels=[lab("송재화 사장 사내이사 선임 (DART)", "송재화", "cream", x=960, y=230, size=75)])
sh("counter", [120, 122], value={"from": 0, "to": 1954, "suffix": "원", "at": "+0.3"}, caption="2025년 마지막 거래일 종가 (네이버 증권)", icon="calendar",
   compare={"text": "그런데 불붙은 날들", "icon": "warning", "at": "불이"})

# ── 5장 · 세 번 뛰고 세 번 내려온 주가
chap("세 번 뛰고 세 번 내려온 주가", "5장")
sh("wide", [123, 124], set="street", shop="문구점", time="day", tag="2019년 여름",
   chars=[ch("cust", 760, "angry", "arms_crossed"), ch("cust2", 1200, "excited", "point")],
   labels=[lab("불매운동 → 국산 문구 (보도)", "불매운동이", "gold", x=960, y=230, size=85)])
sh("chart", [125, 126], board="chalk", chart={"type": "bar", "values": [2500, 8950], "labels": ["7월 초", "8월 6일 장중"], "suffix": "원", "title": "2019년 모나미 주가 (보도 · 네이버)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"},
   labels=[lab("그리고 다시 제자리", "다시", "red")])
sh("skyline", [127, 128], time="day", tag="2025년 8월 25일 · 미국 백악관", labels=[lab("한미 정상회담", "한미", "gold", size=120)])
sh("table", [129, 130], items=[{"type": "newspaper", "title": "보도", "text": "방명록 서명 펜을 칭찬", "at": "+0.2", "ring_at": "칭찬했다고"},
   {"type": "letter", "title": "보도된 말", "text": "펜 두께가 마음에 든다", "at": "두께가"}])
sh("counter", [131, 132], value={"from": 1982, "to": 2575, "suffix": "원", "at": "+0.3", "color": "green"}, caption="2025년 8월 26일 종가 · 상한가 (네이버 증권)", icon="chart_up",
   compare={"text": "하루 +29.92% (보도)", "icon": "trophy", "at": "29.92%"})
sh("icon", 133, icons=[{"name": "chart_up", "text": "3,190원", "label": "8월 27일 장중 (네이버)", "at": "+0.2"}])
sh("title", 134, text="다섯 번째 '혹'")
sh("versus", [135, 137], colors=["#F6C7B6", "#D8E8F6"], left={"who": "m1", "title": "모나미가 만든 펜? 아님 (보도)", "emotion": "shocked", "pose": "facepalm", "at": "+0.3"},
   right={"who": "emp2", "title": "수제 만년필 공방 제작 · 연결고리는 펜심? (보도)", "emotion": "calm", "pose": "explain", "at": "공방이"},
   stamp={"text": "확인 안 됨", "at": "확인되지", "color": "red"})
sh("closeup", 138, who="m1", side="right", set="home", time="day", emotion="shocked", pose="point",
   labels=[lab("펜 한 자루에 하루 30%", "펜", "gold", x=600, y=860, size=95)])
sh("chart", [139, 140], board="white", chart={"type": "bar", "values": [1982, 2575, 1954], "labels": ["8월 25일", "8월 26일", "12월 30일"], "suffix": "원", "title": "2025년 모나미 종가 (네이버 증권)", "show_values": True, "highlight": 2, "at": "+0.3"},
   labels=[lab("랠리 전 자리로", "랠리", "red")])
sh("versus", [141, 142], colors=["#FFF3D6", "#E6E6E6"], left={"who": "cust", "title": "불매운동 · 대통령의 펜", "emotion": "excited", "pose": "celebrate", "at": "+0.3"},
   right={"who": "hk", "title": "영업손실은 해마다 확대 (DART)", "emotion": "worried", "pose": "stressed", "at": "영업손실은"})
sh("closeup", [143, 145], who="m1", side="left", set="home", time="night", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "세 번째 불씨는 규정?", "at": "규정이었습니다", "thought": True})

# ── 6장 · 300억 원이라는 선
chap("300억 원이라는 선", "6장")
sh("table", [146, 148], items=[{"type": "contract", "title": "2026년 5월 13일 금융위 (보도)", "text": "상장규정 개정 승인", "at": "+0.2", "stamp": {"text": "승인", "at": "승인합니다"}}])
sh("chart", [149, 151], board="chalk", chart={"type": "bar", "values": [200, 300, 500], "labels": ["~2026년 6월", "2026년 7월 1일", "2027년 1월 1일"], "suffix": "억", "title": "코스피 시가총액 상장 유지 기준 (보도)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"},
   labels=[lab("반년씩 앞당김 (보도)", "앞당긴", "red")])
sh("table", [152, 155], items=[{"type": "receipt", "title": "새 규칙 (보도)", "rows": [["30거래일 미달", "관리종목"], ["90거래일 중 45일 연속", "못 넘으면 상폐 대상"]], "text": "시가총액", "at": "+0.2", "ring_at": "45거래일"},
   {"type": "letter", "title": "동전주 규정 신설 (보도)", "text": "1,000원 미만 30거래일 → 관리종목", "at": "동전주"}])
sh("counter", [156, 157], value={"from": 0, "to": 1588, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="300억 원 ÷ 1,889만 7,307주 (DART 계산)", icon="target")
sh("closeup", 158, who="m1", side="right", set="home", time="day", emotion="worried", pose="think",
   labels=[lab("6월 말 1,200원 (네이버)", "1,200원", "red", x=600, y=860, size=100)])
sh("title", 159, text="여섯 번째 '혹'")
sh("chart", [160, 161], board="white", chart={"type": "bar", "values": [248, 300], "labels": ["7월 7일 시가총액", "새 기준"], "suffix": "억", "title": "모나미 시가총액 (보도 · 계산)", "show_values": True, "highlight": 0, "at": "+0.3"},
   labels=[lab("52억 부족 (계산)", "52억", "red")])
sh("walk", 162, set="street", time="night", chars=[ch("hy", 0, "worried", "idle")],
   labels=[lab("63년 국민 볼펜, 퇴출 위기", "쫓겨날", "red", x=1350, y=260, size=85)])
sh("versus", [163, 164], colors=["#E6E6E6", "#F6C7B6"], left={"who": "hk", "title": "3년째 적자", "emotion": "tired", "pose": "think", "at": "+0.3"},
   right={"who": "an1", "title": "올라온 기준선", "emotion": "calm", "pose": "explain", "at": "기준선이"})
sh("closeup", [165, 166], who="m1", side="left", set="home", time="night", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "온라인에서 무슨 일이?", "at": "온라인에서", "thought": True})

# ── 7장 · 개미가 산 국민 볼펜
chap("개미가 산 국민 볼펜", "7장")
sh("table", [167, 169], items=[{"type": "newspaper", "title": "7월 보도", "text": "상폐 위기 한성기업 응원 매수", "at": "+0.2"},
   {"type": "phone", "title": "온라인 커뮤니티 (보도)", "text": "돈쭐 매수 → 모나미", "at": "돈쭐"}])
sh("wide", [170, 171], set="street", shop="문구점", time="day", tag="2026년 7월",
   chars=[ch("cust", 640, "excited", "celebrate"), ch("cust2", 1000, "happy", "hold"), ch("m1", 1360, "excited", "point")],
   labels=[lab("제품도 사고, 주식도 사자 (보도)", "주식도", "gold", x=960, y=230, size=80)])
sh("counter", [172, 174], value={"from": 1310, "to": 2145, "suffix": "원", "at": "+0.3", "color": "green"}, caption="7월 10일 종가 +25.66% (네이버 증권)", icon="chart_up",
   compare={"text": "시가총액 약 405억 · 기준선 위로 (보도)", "icon": "trophy", "at": "405억"})
sh("closeup", [175, 176], who="jh", side="right", set="office", time="day", emotion="smile", pose="present",
   lower_third={"name": "송재화", "sub": "사장 · 창업자 손자 (보도)", "at": "+0.2"},
   bubble={"who": "jh", "text": "더 좋은 제품으로 보답 (보도)", "at": "응원해"})
sh("icon", [177, 178], icons=[{"name": "warning", "text": "투자경고", "label": "7월 14일 지정 (거래소)", "at": "+0.2"}])
sh("title", 179, text="일곱 번째 '혹'")
sh("chart", [180, 181], board="chalk", chart={"type": "bar", "values": [1260, 3730], "labels": ["7월 1일", "7월 16일"], "suffix": "원", "title": "모나미 종가 (네이버 증권)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"},
   labels=[lab("보름 만에 +196% (계산)", "196%", "green")])
sh("counter", [182, 184], value={"from": 3730, "to": 4475, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="7월 16일 장중 · 52주 최고 (네이버 증권)", icon="trophy",
   compare={"text": "종가 기준 시가총액 약 705억 (계산)", "icon": "moneybag", "at": "705억"})
sh("icon", [185, 186], icons=[{"name": "lock", "text": "7월 17일", "label": "하루 매매 정지 (거래소)", "at": "+0.2"}, {"name": "warning", "label": "실적 변화 없는 테마성 수급 (보도)", "at": "전문가들은"}])
sh("chart", [187, 189], board="white", chart={"type": "bar", "values": [3730, 1517, 1588], "labels": ["7월 16일", "7월 31일", "300억 선"], "suffix": "원", "title": "모나미 종가 (네이버 · 계산)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"})
sh("walk", [190, 191], set="street", time="dusk", chars=[ch("cust", 0, "sad", "idle")],
   labels=[lab("9월 30일 1,127원 (네이버)", "1,127원까지", "red", x=1350, y=260, size=85)])
sh("closeup", [192, 193], who="m1", side="right", set="home", time="night", emotion="worried", pose="think",
   bubble={"who": "m1", "text": "30일을 채우면?", "at": "30일을", "thought": True})

# ── 8장 · 관리종목, 그리고 법원
chap("관리종목, 그리고 법원", "8장")
sh("table", [194, 195], items=[{"type": "letter", "title": "9월 22일 (거래소)", "text": "관리종목 지정 우려 예고 · 300억 미달 25거래일", "at": "+0.2", "ring_at": "25거래일"}])
sh("table", [196, 197], items=[{"type": "contract", "title": "10월 2일 (거래소)", "text": "관리종목 지정 · 사유: 시가총액 미달", "at": "+0.2", "stamp": {"text": "관리종목", "at": "관리종목으로"}}])
sh("icon", [198, 199], icons=[{"name": "hourglass", "text": "90 / 45", "label": "90거래일 중 45일 연속 300억 (거래소)", "at": "+0.2"}, {"name": "warning", "label": "못 넘으면 상장폐지 사유", "at": "못"}])
sh("closeup", 200, who="m1", side="left", set="home", time="day", emotion="shocked", pose="point",
   labels=[lab("같은 날, 법원에서", "법원에서", "gold", x=1350, y=860, size=100)])
sh("title", 201, text="여덟 번째 '혹'")
sh("wide", [202, 205], set="office", era="modern", wall="cream", time="day", tag="2026년 10월 2일 · 서울남부지법 (보도)",
   chars=[ch("an1", 760, "calm", "explain"), ch("emp", 1200, "excited", "celebrate")],
   labels=[lab("주연테크 · 케이엠제약 가처분 인용 (보도)", "주연테크와", "gold", x=960, y=230, size=75), lab("관리종목 지정 정지는 기각", "관리종목", "cream", x=960, y=380, size=70)])
sh("table", [206, 208], items=[{"type": "letter", "title": "10월 7일 거래소 안내 (공시)", "text": "관리종목 유지 · 상장폐지 절차 유예", "at": "+0.2", "stamp": {"text": "유예", "at": "유예한다는"}}])
sh("versus", [209, 211], colors=["#D8E8F6", "#FFF3D6"], left={"who": "hy", "title": "모나미: 직접 소송 아님", "emotion": "calm", "pose": "explain", "at": "+0.3"},
   right={"who": "an1", "title": "거래소: 이의신청으로 다툼 (보도)", "emotion": "confident", "pose": "point", "at": "거래소는"})
sh("closeup", 212, who="m1", side="right", set="home", time="day", emotion="thinking", pose="think",
   labels=[lab("진행 중 · 결과 미정", "진행", "red", x=600, y=860, size=100)])
sh("counter", [213, 214], value={"from": 1127, "to": 775, "suffix": "원", "at": "+0.3", "color": "red"}, caption="11월 4일 장중 · 52주 최저 (네이버 증권)", icon="chart_down")
sh("table", [215, 216], hand="hy", items=[{"type": "letter", "title": "11월 9일 기업가치 제고 계획 (공시)", "text": "상장유지조건 진단 · 유동성 개선", "at": "+0.2", "ring_at": "상장유지조건"}])
sh("table", [217, 220], items=[{"type": "letter", "title": "11월 25일 (거래소)", "text": "관리종목 지정 우려 예고 · 종가 1,000원 미만 25거래일", "at": "+0.2", "stamp": {"text": "동전주", "at": "주가였습니다"}}])
sh("title", 221, text="아홉 번째 '혹'")
sh("counter", [222, 223], value={"from": 0, "to": 27, "suffix": "거래일", "at": "+0.3", "color": "red"}, caption="10월 22일~11월 27일 종가 1,000원 미만 (네이버 계산)", icon="hourglass",
   compare={"text": "30거래일까지 사흘", "icon": "warning", "at": "사흘이"})
sh("chart", [224, 225], board="white", chart={"type": "bar", "values": [904, 1027, 995, 1003], "labels": ["11월 25일", "11월 30일", "12월 4일", "12월 11일"], "suffix": "원", "title": "모나미 종가 (네이버 증권)", "show_values": True, "highlight": 1, "at": "+0.3"},
   labels=[lab("1,000원 선 줄타기", "1,000원", "gold")])
sh("closeup", 226, who="m1", side="left", set="home", time="night", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "지금 걸린 건?", "at": "무엇이", "thought": True})

# ── 9장 · 지금 주가에 걸린 변수
chap("지금 주가에 걸린 변수", "9장")
sh("closeup", 227, who="m1", side="left", set="home", time="day", emotion="confident", pose="point",
   labels=[lab("지금 주가에 걸린 변수", "변수입니다", "gold", x=1350, y=860, size=95)])
sh("counter", [228, 229], value={"from": 0, "to": 1003, "suffix": "원", "at": "+0.3"}, caption="2026년 12월 11일 종가 (네이버 증권)", icon="calendar",
   compare={"text": "시가총액 약 190억 (계산)", "icon": "moneybag", "at": "시가총액은"})
sh("icon", [230, 233], icons=[{"name": "chart_up", "text": "775~4,475", "label": "52주 범위 원 (네이버 증권)", "at": "+0.2"},
   {"name": "chart_down", "text": "-73.1%", "label": "7월 16일 종가 대비 (계산)", "at": "73.1%"}, {"name": "book", "text": "0.26배", "label": "주가순자산비율 (네이버)", "at": "주가순자산비율은"}])
sh("table", [234, 237], items=[{"type": "receipt", "title": "2026년 1~9월 연결 (DART)", "rows": [["매출", "949억 (전년 979억)"], ["영업손실", "55억 (전년 45억)"], ["순손실", "81억"]], "text": "아직 적자", "at": "+0.2", "ring_at": "55억"}])
sh("list", [238, 239], number=1, text="500억 원", who="m1", emotion="worried", badge="red")
sh("counter", [240, 241], value={"from": 1003, "to": 2646, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="500억 원 ÷ 1,889만 7,307주 (계산)", icon="target",
   compare={"text": "지금 주가의 약 2.6배 (계산)", "icon": "chart_up", "at": "2.6배입니다"})
sh("closeup", 242, who="m1", side="right", set="home", time="day", emotion="thinking", pose="think",
   labels=[lab("적용 방식은 지켜봐야", "지켜봐야", "cream", x=600, y=860, size=95)])
sh("list", [243, 245], number=2, text="1,000원 선", who="m1", emotion="worried", badge="sky")
sh("list", [246, 248], number=3, text="법원", who="m1", emotion="thinking", badge="gold")
sh("list", 249, number=4, text="연간 실적", who="m1", emotion="confident", badge="red")
sh("table", [250, 252], items=[{"type": "letter", "title": "지난해 일정 (DART)", "text": "2월 23일 연간 실적 공시", "at": "+0.2"},
   {"type": "receipt", "title": "2026년 연간 발표일", "rows": [["공시", "미정"]], "text": "4년 연속 적자?", "at": "4년"}])
sh("title", 253, text="체크할 숫자 3")
sh("counter", 254, value={"from": 0, "to": 2646, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="① 시가총액 500억 원 환산 (계산)", icon="target")
sh("counter", 255, value={"from": 0, "to": 1000, "suffix": "원", "at": "+0.3", "color": "red"}, caption="② 종가 1,000원 선 (거래소 규정)", icon="warning")
sh("chart", 256, board="white", chart={"type": "bar", "values": [-23, -38, -59], "labels": ["2023년", "2024년", "2025년"], "suffix": "억", "title": "③ 연간 영업손익 → 2026년은? (DART)", "show_values": True, "highlight": 2, "at": "+0.3"})
sh("map", [257, 258], places=[{"name": "1963 볼펜 15원", "x": 520, "y": 600}, {"name": "2026.12.11 주가 1,003원", "x": 1350, "y": 560}], vehicle="car", at="+0.3")
sh("closeup", 259, who="m1", side="left", set="home", time="dusk", emotion="calm", pose="explain",
   stamp={"text": "화제 말고 장부", "at": "숙제는", "color": "red"})
sh("wide", [260, 263], set="office", era="modern", wall="cream", time="day",
   chars=[ch("cust", 600, "smile", "wave"), ch("m1", 960, "happy", "wave"), ch("emp", 1320, "smile", "celebrate")],
   labels=[lab("구독 · 좋아요", "구독과", "lime", x=960, y=230, size=130), lab("출처는 설명란", "출처는", "cream", x=960, y=420)],
   polaroid={"at": "출처는", "who": "cust", "caption": "15원짜리 볼펜에서 시작한 63년"})

# 빈 화면 방지(2026-11-20 검수): 그래픽 장면의 첫 요소는 장면 시작 직후에 나오게 하고, 나머지만 대사 낱말에 맞춘다
for d in X:
    k = d.get("kind")
    if k == "icon" and d.get("icons"): d["icons"][0]["at"] = "+0.2"
    if k == "table" and d.get("items"): d["items"][0]["at"] = "+0.2"
    if k == "chart" and d.get("chart"): d["chart"]["at"] = "+0.3"
    if k == "counter" and d.get("value"): d["value"]["at"] = "+0.3"

story = {"title": "모나미_153볼펜_v2", "mood": "dramatic", "pattern": 4,
  "pattern_info": {"name": "모나미", "question": "63년 팔린 153 볼펜, 모나미 주가는 왜 1,000원?"},
  "cast": {
    "song": {"skin": "light", "outfit": "suit", "color": "#3A3A3A", "shirt": "#F2F2F2", "tie": "#231916", "hair": "short", "hair_col": "#8A8A8A", "glasses": True},
    "hk": {"skin": "fair", "outfit": "suit", "color": "#2F3540", "shirt": "#F2F2F2", "tie": "#8C2F2F", "hair": "slick", "hair_col": "#3A3330", "glasses": True},
    "hy": {"skin": "light", "outfit": "suit", "color": "#3A4A5A", "shirt": "#F2F2F2", "tie": "#C8A040", "hair": "short", "hair_col": "#2A2420"},
    "jh": {"skin": "fair", "outfit": "suit", "color": "#4A5A4A", "shirt": "#E8E8E8", "tie": "none", "hair": "short", "hair_col": "#2A2420"},
    "an1": {"skin": "fair", "outfit": "suit", "color": "#5A4A3A", "shirt": "#E8E8E8", "tie": "#C8A040", "hair": "bun", "hair_col": "#2A2420", "glasses": True},
    "m1": {"skin": "fair", "outfit": "hoodie", "color": "#5E8C6A", "hair": "curly", "hair_col": "#3A2C22"},
    "cust": {"skin": "fair", "outfit": "hoodie", "color": "#E39A3B", "hair": "long", "hair_col": "#2A2420"},
    "cust2": {"skin": "light", "outfit": "sweater", "color": "#3B6EA5", "hair": "short", "hair_col": "#2A2420"},
    "emp": {"skin": "light", "outfit": "sweater", "color": "#2E7D4F", "hair": "short", "hair_col": "#3A2C22"},
    "emp2": {"skin": "fair", "outfit": "hoodie", "color": "#8C5A9E", "hair": "bun", "hair_col": "#3A2C22"}},
  "shots": X}
for d in X:
    if d.get("kind") == "walk":
        for c in d.get("chars", []): c.pop("x", None)
json.dump(story, open(os.path.join(P, "story.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(X), "shots")
