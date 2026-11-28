#!/usr/bin/env python3
"""남양유업 v2 스토리보드 (CEO 시리즈 31편 · 패턴4 '몰락의 전말' 20~25분형).
구조: 전성기 → 결정적 실수 → 숫자 붕괴 → 지금. 앞 1/3 흑백 → 뒤로 갈수록 컬러는 vpattern.py skin 이 입힌다."""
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
sh("wide", 0, set="office", era="modern", wall="cream", time="night", tag="2026년 · 서울",
   chars=[ch("m1", 760, "thinking", "think", beats=[{"at": "적자를", "pose": "facepalm", "emotion": "shocked"}])],
   props=[{"icon": "chart_down", "x": 1450, "y": 760, "s": 0.8, "at": "+0"}],
   labels=[lab("왜 5년 연속 적자?", "+0", "red", x=1350, y=260, size=105)])
sh("icon", [1, 2], icons=[{"name": "heart", "label": "분유", "at": "+0.2"}, {"name": "gift", "label": "불가리스", "at": "불가리스"},
   {"name": "trophy", "label": "맛있는우유GT", "at": "맛있는우유gt"}])
sh("counter", 3, value={"from": 0, "to": 1175000, "suffix": "원", "at": "+0.3"}, caption="한때 한 주 117만 5천 원 (2013년 4월 30일 장중 · 보도)", icon="trophy")
sh("closeup", 4, who="m1", side="left", set="home", time="night", emotion="shocked", pose="facepalm",
   labels=[lab("지금은 3분의 1 남짓 (계산)", "3분의", "red", x=1350, y=860, size=90)])
sh("skyline", 5, time="dusk", labels=[lab("남양유업", "남양유업입니다", size=160)])
sh("versus", 6, colors=["#E6E6E6", "#F6C7B6"], left={"who": "hdy", "title": "한 가문 60년", "emotion": "calm", "pose": "present", "at": "+0.3"},
   right={"who": "hnc", "title": "새 주인", "emotion": "confident", "pose": "arms_crossed", "at": "주인을"})
sh("list", 7, number=4, text="전성기 → 실수 → 붕괴 → 지금", who="m1", emotion="confident", badge="red")
sh("icon", 8, icons=[{"name": "chart_up", "label": "지금 주가에 걸린 변수", "at": "+0.2"}, {"name": "target", "label": "숫자로 정리", "at": "숫자로"}])

# ── 1장 · 전성기
chap("전성기", "1장")
sh("walk", [9, 10], set="street", time="day", tag="1964년 3월", chars=[ch("hdy", 0, "confident", "idle")],
   labels=[lab("유제품 회사 설립", "세웁니다", "gold", x=1350, y=260)],
   lower_third={"name": "홍두영", "sub": "창업주", "at": "홍두영이"})
sh("table", 11, items=[{"type": "letter", "title": "회사 이름 '남양'", "text": "창업주 집안 본관에서 (보도)", "at": "+0.2", "ring_at": "본관에서"}])
sh("map", 12, places=[{"name": "서울", "x": 820, "y": 380}, {"name": "천안 첫 공장", "x": 900, "y": 560}], vehicle="car", at="+0.3",
   labels=[lab("1965년 11월 천안공장 완공", "1965년", "gold")])
sh("wide", 13, set="office", era="old", wall="sand", time="day", tag="1967년 1월",
   chars=[ch("hdy", 760, "happy", "present", beats=[{"at": "남양분유를", "pose": "celebrate", "emotion": "excited"}])],
   props=[{"icon": "gift", "x": 1400, "y": 760, "s": 0.8, "at": "남양분유를"}],
   labels=[lab("국내 첫 유아용 조제분유", "국내", "gold", x=1300, y=250, size=85)])
sh("icon", 14, icons=[{"name": "house", "label": "우리 공장에서 만든 가루우유", "at": "+0.2"}])
sh("title", 15, text="첫 번째 '혹'")
sh("crowd", [16, 17], count=26, emotion="happy", set="street", tag="1971년 4월",
   labels=[lab("전국 우량아 선발대회", "우량아", "gold", size=110), lab("주최: 남양유업 (회사 연혁)", "대회였습니다", "cream")])
sh("closeup", 18, who="m1", side="right", set="home", time="day", emotion="smug", pose="point",
   bubble={"who": "m1", "text": "최고의 광고!", "icon": "bulb", "at": "광고는"})
sh("icon", 19, icons=[{"name": "calendar", "top": "~1984", "text": "대회", "label": "1984년까지 (보도)", "at": "+0.2"}])
sh("counter", [20, 21], value={"from": 0, "to": 1000000, "suffix": "명+", "at": "+0.3"}, caption="1970년 한 해 출생아 (보도)", icon="heart")
sh("closeup", 22, who="hdy", side="left", set="office", time="day", emotion="greedy", pose="hips",
   labels=[lab("황금 시장", "황금", "gold", x=1350, y=860, size=120)])
sh("counter", 23, value={"from": 0, "to": 100, "suffix": "억 원", "at": "+0.3"}, caption="1977년 12월 매출 돌파 (회사 연혁)", icon="chart_up")
sh("icon", 24, icons=[{"name": "gift", "label": "남양요구르트 생산", "at": "+0.2"}])
sh("map", 25, places=[{"name": "천안", "x": 900, "y": 470}, {"name": "공주 (1980)", "x": 860, "y": 600}, {"name": "경주 (1988)", "x": 1300, "y": 720}], vehicle="car", at="+0.3",
   labels=[lab("공장이 늘어난다", "공주공장을", "gold")])
sh("chart", 26, board="chalk", chart={"type": "bar", "values": [100, 1000], "labels": ["1977년", "1988년"], "suffix": "억", "title": "매출 돌파 (회사 연혁)", "show_values": True, "highlight": 1, "at": "+0.3"})
sh("table", [27, 28], items=[{"type": "newspaper", "title": "1991년 1월", "text": "발효유 '불가리스' 생산", "at": "+0.2", "ring_at": "불가리스입니다"}])
sh("closeup", 29, who="m1", side="right", set="home", time="night", emotion="worried", pose="think",
   labels=[lab("30년 뒤를 기억하세요", "30년", "red", x=600, y=860, size=95)])
sh("counter", 30, value={"from": 0, "to": 5000, "suffix": "억 원", "at": "+0.3"}, caption="1999년 매출 돌파 (회사 연혁)", icon="chart_up")
sh("wide", [31, 32], set="board", time="day", tag="2003년 8월",
   chars=[ch("m1", 760, "happy", "present", beats=[{"at": "두", "pose": "point", "emotion": "excited"}])],
   props=[{"icon": "trophy", "x": 1400, "y": 760, "s": 0.7, "at": "+0.5"}],
   labels=[lab("맛있는우유GT 출시", "맛있는우유gt", "gold", x=1300, y=250, size=90), lab("두 번째 '혹'", "두", "red", x=1300, y=420)])
sh("counter", 33, value={"from": 0, "to": 140, "suffix": "억 개", "at": "+0.3"}, caption="맛있는우유GT 20년 누적 판매 (회사 연혁)", icon="trophy")
sh("map", 34, places=[{"name": "천안", "x": 900, "y": 470}, {"name": "공주", "x": 860, "y": 600}, {"name": "경주", "x": 1300, "y": 720}, {"name": "나주", "x": 760, "y": 880}],
   vehicle="car", at="+0.3", labels=[lab("2008년 나주공장 준공", "나주에", "gold")])
sh("counter", 35, value={"from": 0, "to": 10000, "suffix": "억 원", "at": "+0.3", "color": "green"}, caption="2009년 12월 매출 1조 원 달성 (회사 연혁)", icon="trophy")
sh("wide", [36, 37], set="office", era="modern", wall="brick", time="day", tag="2010년 12월",
   chars=[ch("hws", 760, "confident", "present", beats=[{"at": "커피믹스", "pose": "celebrate", "emotion": "excited"}])],
   props=[{"icon": "coins", "x": 1400, "y": 760, "s": 0.7, "at": "프렌치카페입니다"}],
   labels=[lab("커피믹스 '프렌치카페'", "프렌치카페입니다", "gold", x=1300, y=250, size=85)],
   lower_third={"name": "홍원식", "sub": "2대 회장 (보도)", "at": "+0.6"})
sh("icon", 38, icons=[{"name": "trophy", "text": "2위", "label": "6개월 만에 점유율 2위 (회사)", "at": "+0.2"}])
sh("table", [39, 40], hand="hws", items=[{"type": "receipt", "title": "2012년 실적 (보도)", "rows": [["매출", "1조 3,650억"], ["영업이익", "637억"]], "text": "전성기의 정점", "at": "+0.2"}])
sh("chart", [41, 42], board="white", chart={"type": "line", "values": [53088, 69094, 79930, 93650, 110351], "labels": ["2010", "2011", "2011말", "2012말", "2013.4"], "title": "주가 흐름 (수정주가 · 네이버)", "show_values": False, "trend": "up", "at": "+0.3"},
   labels=[lab("장중 117만 5천 원", "117만", "gold")])
sh("closeup", 43, who="m1", side="left", set="home", time="day", emotion="excited", pose="celebrate",
   stamp={"text": "황제주", "at": "황제주였습니다", "color": "red"})
sh("versus", 44, colors=["#FFF3D6", "#D8F0D8"], left={"who": "hdy", "title": "분유 · 우유 · 발효유", "emotion": "happy", "pose": "present", "at": "+0.3"},
   right={"who": "hws", "title": "커피까지", "emotion": "smug", "pose": "hips", "at": "커피까지"})
sh("title", [45, 46], text="최고가 그 무렵, 무슨 일이?")

# ── 2장 · 녹음 파일 (첫 번째 실수)
chap("녹음 파일", "2장")
sh("table", [47, 48], items=[{"type": "phone", "messages": ["녹음 파일 공유됨", "영업사원 → 대리점주 막말"], "at": "+0.2"}],
   labels=[lab("2013년 5월 초", "2013년", "red")])
sh("wide", [49, 50], set="street", shop="대리점", time="night",
   chars=[ch("sales", 620, "angry", "point"), ch("dealer", 1250, "nervous", "stressed", beats=[{"at": "떠넘겼다는", "pose": "facepalm", "emotion": "sad"}])],
   props=[{"icon": "gift", "x": 1000, "y": 780, "s": 0.6, "at": "물건까지"}, {"icon": "gift", "x": 1080, "y": 700, "s": 0.6, "at": "억지로"}],
   labels=[lab("밀어내기", "밀어내기였습니다", "red", x=960, y=230, size=130)])
sh("closeup", 51, who="dealer", side="left", set="home", time="night", emotion="sad", pose="stressed",
   labels=[lab("물건값은 대리점주 몫 (보도)", "대리점주가", "red", x=1350, y=860, size=85)])
sh("crowd", 52, count=28, emotion="angry", set="street", labels=[lab("불매운동", "불매운동이", "red", size=130)])
sh("wide", 53, set="board", time="day", tag="2013년 5월 9일",
   chars=[ch("ceo13", 960, "sad", "present", beats=[{"at": "고개를", "pose": "facepalm"}])],
   labels=[lab("대국민 사과 기자회견", "기자회견을", "cream", x=960, y=230, size=90)],
   lower_third={"name": "당시 대표이사", "sub": "2013년 (보도)", "at": "대표이사가"})
sh("closeup", 54, who="ceo13", side="left", set="office", time="day", emotion="embarrassed", pose="facepalm",
   labels=[lab("잘못된 관행 인정 (보도)", "인정했다고", "cream", x=1350, y=860, size=90)])
sh("title", 55, text="사과로 끝나지 않았다")
sh("wide", 56, set="office", era="modern", wall="blue", time="day", tag="2013년 7월",
   chars=[ch("ftc", 960, "confident", "present", enter="left")], lower_third={"name": "공정거래위원회", "sub": "조사 결과 발표", "at": "공정거래위원회가"})
sh("table", 57, hand="ftc", items=[{"type": "letter", "title": "공정위 조사 결과", "text": "2007년~2013년 5월 · 구입 강제", "at": "+0.2"},
   {"type": "receipt", "title": "확인된 대리점", "rows": [["대리점", "1,849개"]], "text": "전반에서 확인 (보도)", "at": "1,849개"}])
sh("counter", 58, value={"from": 0, "to": 123, "suffix": "억 원", "at": "+0.3", "color": "red"}, caption="공정위 과징금 부과 발표 (2013년 7월 · 보도)", icon="warning")
sh("icon", 59, icons=[{"name": "handshake", "label": "대리점협의회와 협상 타결", "at": "+0.2"}])
sh("closeup", 60, who="m1", side="right", set="home", time="day", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "세 번째 '혹'", "icon": "shopping", "at": "세"})
sh("chart", 61, board="white", chart={"type": "bar", "values": [29, 22], "labels": ["2012년 6월", "2013년 6월"], "suffix": "억", "title": "한 대형마트 남양 유제품 판매액 (보도)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"})
sh("closeup", 62, who="m1", side="left", set="home", time="night", emotion="worried", pose="stressed",
   labels=[lab("성적표가 뒤집힌다", "뒤집힙니다", "red", x=1350, y=860, size=100)])
sh("versus", [63, 64], colors=["#D8F0D8", "#F6C7B6"], left={"who": "hws", "title": "2012년 +637억", "emotion": "happy", "pose": "celebrate", "at": "+0.3"},
   right={"who": "hws", "title": "2013년 -175억", "emotion": "shocked", "pose": "facepalm", "at": "175억"},
   stamp={"text": "적자 전환", "at": "돌아섰다고", "color": "red"})
sh("counter", 65, value={"from": 13650, "to": 12000, "suffix": "억 원대", "at": "+0.3", "color": "red"}, caption="매출 1조 3,650억 → 1조 2천억 원대 (보도)", icon="chart_down")
sh("table", 66, items=[{"type": "receipt", "title": "2014년 (보도)", "rows": [["영업손실", "261억"]], "text": "2년째 적자", "at": "+0.2"}])
sh("icon", 67, icons=[{"name": "calendar", "top": "2013", "text": "3Q", "label": "적자 시작", "at": "+0.2"}, {"name": "calendar", "top": "2015", "text": "1Q", "label": "겨우 멈춤 (보도)", "at": "2015년"}])
sh("closeup", [68, 69], who="dealer", side="right", set="street", time="night", emotion="angry", pose="arms_crossed",
   stamp={"text": "갑질", "at": "갑질이라는", "color": "red"})
sh("icon", 70, icons=[{"name": "warning", "label": "불매는 한 번으로 끝나지 않았다", "at": "+0.2"}])
sh("crowd", 71, count=22, emotion="angry", set="void", labels=[lab("불매 여론 재점화 (보도)", "다시", "red", size=95)])
sh("table", 72, items=[{"type": "newspaper", "title": "로고 숨기기 의혹?", "text": "소비자 사이 소문", "at": "+0.2", "ring_at": "로고를"}])
sh("closeup", 73, who="m1", side="right", set="home", time="day", emotion="calm", pose="explain",
   stamp={"text": "사실 아님", "at": "아닌", "color": "red"}, labels=[lab("언론중재위 (보도)", "언론중재위원회를", "cream", x=600, y=860, size=90)])
sh("walk", 74, set="street", time="dusk", chars=[ch("hws", 0, "worried", "idle")],
   labels=[lab("떨어지지 않는 꼬리표", "꼬리표는", "red", x=1350, y=260)])

# ── 3장 · 새는 독
chap("새는 독", "3장")
sh("closeup", [75, 76], who="m1", side="left", set="home", time="day", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "회복했을까?", "at": "회복했을까요", "thought": True})
sh("chart", [77, 78], board="chalk", chart={"type": "bar", "values": [201, 418], "labels": ["2015", "2016"], "suffix": "억", "title": "영업이익 (보도)", "show_values": True, "highlight": 1, "trend": "up", "at": "+0.3"})
sh("closeup", 79, who="hws", side="left", set="office", time="day", emotion="worried", pose="think",
   labels=[lab("이익이 계속 준다", "줄어듭니다", "red", x=1350, y=860, size=100)])
sh("chart", [80, 81], board="white", chart={"type": "bar", "values": [51, 86, 4], "labels": ["2017", "2018", "2019 (연결)"], "suffix": "억", "title": "영업이익 (보도)", "show_values": True, "highlight": 2, "trend": "down", "at": "+0.3"},
   labels=[lab("4억 원", "4억", "red")])
sh("closeup", 82, who="hws", side="right", set="office", time="night", emotion="nervous", pose="stressed",
   labels=[lab("1조 매출 · 이익 4억", "4억", "red", x=600, y=860, size=100)])
sh("counter", 83, value={"from": 13650, "to": 10308, "suffix": "억 원", "at": "+0.3", "color": "red"}, caption="매출 2012년 → 2019년 (보도)", icon="chart_down")
sh("icon", 84, icons=[{"name": "chart_up", "label": "경쟁사는 반대로", "at": "+0.2"}])
sh("versus", 85, colors=["#F6C7B6", "#D8F0D8"], left={"who": "hws", "title": "남양 2019년 1조 308억", "emotion": "worried", "pose": "stressed", "at": "+0.3"},
   right={"who": "rival", "title": "매일 1조 3,917억 · 이익 895억", "emotion": "happy", "pose": "celebrate", "at": "매일유업의"})
sh("icon", 86, icons=[{"name": "trophy", "label": "유업계 1위 자리를 내줬다 (평가)", "at": "+0.2"}])
sh("walk", [87, 88], set="street", time="dusk", chars=[ch("m1", 0, "sad", "idle")],
   labels=[lab("아기가 줄었다", "아기가", "red", x=1350, y=260, size=110)])
sh("title", 89, text="네 번째 '혹'")
sh("counter", 90, value={"from": 0, "to": 254341, "suffix": "명", "at": "+0.3", "color": "red"}, caption="2025년 출생아 수 (국가데이터처)", icon="heart")
sh("chart", 91, board="white", chart={"type": "bar", "values": [1000000, 254341], "labels": ["1970년 (100만+ · 보도)", "2025년 (국가데이터처)"], "suffix": "명", "title": "한 해 출생아 수", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"},
   labels=[lab("4분의 1 수준 (계산)", "4분의", "red")])
sh("closeup", 92, who="hdy", side="left", set="office", time="dusk", emotion="worried", pose="think",
   labels=[lab("기둥이 흔들렸다", "기둥이", "red", x=1350, y=860, size=100)])
sh("skyline", 93, time="night", tag="2020년", labels=[lab("코로나", "코로나가", "red", size=140)])
sh("counter", 94, value={"from": 0, "to": -767, "suffix": "억 원", "at": "+0.3", "color": "red"}, caption="2020년 연결 영업손실 (보도)", icon="chart_down")
sh("table", 95, items=[{"type": "letter", "title": "손익구조 변경 공시 (DART)", "text": "내수 경기 침체 · 코로나 여파", "at": "+0.2"}])
sh("icon", 96, icons=[{"name": "chart_down", "label": "매출 9천억 원대로", "at": "+0.2"}])
sh("title", 97, text="가장 비싼 발표")

# ── 4장 · 결정적 실수
chap("결정적 실수", "4장")
sh("wide", 98, set="board", time="day", tag="2021년 4월 13일 · 서울",
   chars=[ch("res", 700, "confident", "present", beats=[{"at": "심포지엄", "pose": "point", "emotion": "excited"}]), ch("m1", 1280, "shocked", "idle")],
   labels=[lab("한 심포지엄", "심포지엄", "cream", x=960, y=230, size=90)])
sh("counter", 99, value={"from": 0, "to": 77.8, "suffix": "%", "at": "+0.3", "color": "red"}, caption="불가리스 '코로나 바이러스 저감' 발표 (보도)", icon="warning")
sh("closeup", [100, 101], who="m1", side="left", set="home", time="day", emotion="shocked", pose="facepalm",
   labels=[lab("다섯 번째 '혹'", "다섯", "red", x=1350, y=700, size=90), lab("사람 ✕ · 원숭이 폐 세포 (보도)", "원숭이", "cream", x=1350, y=860, size=80)])
sh("closeup", 102, who="m1", side="right", set="home", time="day", emotion="excited", pose="hold",
   bubble={"who": "m1", "text": "마시면 막는다?", "icon": "gift", "at": "마시면"})
sh("crowd", 103, count=26, emotion="excited", set="street", labels=[lab("불가리스 품절 (보도)", "동났다고", "gold", size=110)])
sh("chart", 104, board="white", chart={"type": "line", "values": [34795, 37778], "labels": ["4월 12일", "4월 13일"], "title": "남양유업 종가 (수정주가 · 네이버)", "show_values": False, "trend": "up", "at": "+0.3"},
   labels=[lab("하루 8%+ (보도)", "8%", "green")])
sh("title", 105, text="반박은 곧바로")
sh("closeup", 106, who="gov", side="left", set="office", time="day", emotion="calm", pose="explain",
   labels=[lab("사람 효과 예상 어려움", "예상하기", "cream", x=1350, y=860, size=90)], lower_third={"name": "질병관리청", "sub": "반박", "at": "질병관리청은"})
sh("table", 107, hand="gov", items=[{"type": "contract", "title": "식약처 고발", "text": "식품표시광고법 위반 혐의", "at": "+0.2", "stamp": {"text": "고발", "at": "고발합니다"}}])
sh("icon", 108, icons=[{"name": "gift", "text": "7", "label": "7개 제품 중", "at": "+0.2"}, {"name": "target", "label": "1개만 세포 시험", "at": "하나를"}])
sh("closeup", 109, who="hws", side="right", set="office", time="night", emotion="sad", pose="facepalm",
   labels=[lab("회사 사과 (보도)", "사과했다고", "cream", x=600, y=860, size=100)])
sh("crowd", 110, count=24, emotion="angry", set="void", labels=[lab("불매 다시", "불매운동은", "red", size=120)])
sh("map", [111, 112], places=[{"name": "세종공장", "x": 900, "y": 520}, {"name": "전국 매장", "x": 1300, "y": 700}], vehicle="car", at="+0.3",
   labels=[lab("영업정지 2개월 사전 통보", "영업정지", "red"), lab("제품의 약 40% 생산 (보도)", "40%를", "cream")])
sh("counter", 113, value={"from": 0, "to": 828600000, "suffix": "원", "at": "+0.3"}, caption="2021년 7월 영업정지 대신 과징금 8억 2,860만 원 (보도)", icon="moneybag")
sh("closeup", 114, who="dealer", side="right", set="street", time="day", emotion="worried", pose="think",
   labels=[lab("낙농가 · 대리점 피해 우려", "낙농가와", "cream", x=600, y=860, size=85)])
sh("wide", 115, set="office", era="modern", wall="grey", time="day", tag="2021년 5월 4일",
   chars=[ch("hws", 960, "sad", "present", beats=[{"at": "기자회견을", "pose": "facepalm"}])],
   labels=[lab("대국민 사과 기자회견", "기자회견을", "cream", x=960, y=230, size=95)])
sh("closeup", 116, who="hws", side="left", set="office", time="day", emotion="sad", pose="facepalm",
   stamp={"text": "회장직 사퇴", "at": "물러나겠다고", "color": "red"})
sh("table", 117, hand="hws", items=[{"type": "letter", "title": "2021년 5월 4일 발언 (보도)", "text": "자식에게도 경영권 안 물려준다", "at": "+0.2", "ring_at": "자식에게도"}])
sh("closeup", 118, who="m1", side="left", set="home", time="dusk", emotion="thinking", pose="point",
   bubble={"who": "m1", "text": "판다는 신호?", "at": "신호로"})

# ── 5장 · 팔겠다, 안 판다
chap("팔겠다, 안 판다", "5장")
sh("table", [119, 120], hand="hws", items=[{"type": "contract", "title": "주식 매매계약 (DART 2021.5.27)", "text": "홍원식 외 2인 → 보통주 37만 8,938주", "at": "+0.2"}])
sh("wide", 121, set="office", era="modern", wall="blue", time="day",
   chars=[ch("hnc", 960, "confident", "present", enter="right")],
   lower_third={"name": "한앤코19호 유한회사", "sub": "사모펀드 한앤컴퍼니가 세운 회사", "at": "한앤코19호"})
sh("counter", 122, value={"from": 0, "to": 3107, "suffix": "억 원", "at": "+0.3"}, caption="계약 금액 (DART)", icon="moneybag")
sh("title", 123, text="여섯 번째 '혹'")
sh("counter", 124, value={"from": 0, "to": 820000, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="한 주 계약 가격 82만 원 (DART 계산 · 보도)", icon="moneybag")
sh("versus", 125, colors=["#D8F0D8", "#E6E6E6"], left={"who": "hnc", "title": "계약가 82만 원", "emotion": "confident", "pose": "point", "at": "+0.3"},
   right={"who": "m1", "title": "그날 종가 43만 9천 원", "emotion": "shocked", "pose": "idle", "at": "종가는"},
   stamp={"text": "+86.8%", "at": "86.8%", "color": "red"})
sh("chart", 126, board="chalk", chart={"type": "line", "values": [43643, 56667], "labels": ["5월 27일", "5월 28일"], "title": "종가 (수정주가 · 네이버)", "show_values": False, "trend": "up", "at": "+0.3"},
   labels=[lab("하루 약 30% (계산)", "30%", "green")])
sh("icon", 127, icons=[{"name": "building", "label": "가족 지분 52.63%", "at": "+0.2"}, {"name": "lock", "label": "주인이 바뀐다", "at": "주인이"}])
sh("title", 128, text="이상한 일")
sh("wide", [129, 130], set="board", time="day", tag="2021년 7월 30일 · 임시주총",
   chars=[ch("hws", 640, "calm", "arms_crossed"), ch("hnc", 1300, "nervous", "idle", beats=[{"at": "미뤄집니다", "pose": "shrug", "emotion": "shocked"}])],
   labels=[lab("안건 전부 연기 (DART)", "미뤄집니다", "red", x=960, y=230, size=95)])
sh("table", 131, items=[{"type": "letter", "title": "임시주총 결과 (DART)", "text": "연기 사유: 거래 종결 준비에 시간 필요", "at": "+0.2"}])
sh("closeup", 132, who="hws", side="right", set="office", time="night", emotion="angry", pose="arms_crossed",
   stamp={"text": "계약 해제", "at": "해제를", "color": "red"}, labels=[lab("8월 31일 자정 (DART)", "자정", "cream", x=600, y=860, size=90)])
sh("icon", 133, icons=[{"name": "calendar", "top": "2021", "text": "8.31", "label": "대금 지급 마지막 기한", "at": "+0.2"}])
sh("closeup", 134, who="hnc", side="left", set="office", time="night", emotion="angry", pose="point",
   labels=[lab("8월 23일 가처분 + 주식양도 소송", "8월", "gold", x=1350, y=860, size=80)])
sh("icon", 135, icons=[{"name": "warning", "label": "맞소송: 손해배상 청구", "at": "+0.2"}])
sh("versus", 136, colors=["#BFD9F2", "#F6C7B6"], left={"who": "hnc", "title": "넘겨라", "emotion": "angry", "pose": "point", "at": "+0.3"},
   right={"who": "hws", "title": "안 판다", "emotion": "angry", "pose": "arms_crossed", "at": "팔지"})
sh("table", [137, 138], hand="judge", items=[{"type": "newspaper", "title": "1심 2022.9.22 (DART)", "text": "돈 받는 동시에 주식 넘겨라", "at": "+0.2", "stamp": {"text": "패소", "at": "판결합니다"}}])
sh("closeup", 139, who="hws", side="left", set="office", time="night", emotion="sad", pose="stressed",
   labels=[lab("2023.2.9 항소심도 패소 (DART)", "항소심에서도", "red", x=1350, y=860, size=85)])
sh("wide", [140, 141], set="office", era="old", wall="plum", time="day", tag="2024년 1월 4일 · 대법원",
   chars=[ch("judge", 960, "calm", "present", beats=[{"at": "최종", "pose": "hold"}])],
   stamp={"text": "상고 기각", "at": "받아들이지", "color": "red"},
   labels=[lab("한앤코 최종 승소", "최종", "gold", x=960, y=230, size=100)])
sh("counter", [142, 143], value={"from": 0, "to": 864, "suffix": "일", "at": "+0.3"}, caption="일곱 번째 '혹' · 소송 제기부터 확정까지 (보도)", icon="hourglass")
sh("table", 144, items=[{"type": "receipt", "title": "홍 회장 측 손해배상 소송 (DART)", "rows": [["1심", "2022.12.22 패소"], ["항소", "2023.1.27 각하"]], "text": "끝", "at": "+0.2"}])
sh("map", [145, 146], places=[{"name": "창업주 가문", "x": 520, "y": 560}, {"name": "한앤코19호", "x": 1400, "y": 520}], vehicle="car", at="+0.3",
   labels=[lab("2024년 1월 30일 · 지분 52.63% 이전 (DART)", "2024년", "gold")])
sh("walk", 147, set="street", time="dusk", tag="1964 → 2024", chars=[ch("hws", 0, "sad", "idle")],
   labels=[lab("가문 경영의 끝", "막을", "red", x=1350, y=260, size=110)])

# ── 6장 · 숫자 붕괴
chap("숫자 붕괴", "6장")
sh("closeup", 148, who="m1", side="right", set="home", time="night", emotion="calm", pose="explain",
   bubble={"who": "m1", "text": "한 줄로!", "icon": "chart_down", "at": "한"})
sh("chart", [149, 150], board="chalk", chart={"type": "bar", "values": [-767, -779], "labels": ["2020 (보도)", "2021 (DART)"], "suffix": "억", "title": "연결 영업손실", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"})
sh("closeup", 151, who="m1", side="left", set="home", time="night", emotion="shocked", pose="facepalm",
   labels=[lab("2022년 -868억 (DART)", "868억", "red", x=1350, y=860, size=110)])
sh("chart", [152, 153], board="white", chart={"type": "bar", "values": [-868, -715, -98], "labels": ["2022", "2023", "2024"], "suffix": "억", "title": "연결 영업손실 (DART)", "show_values": True, "highlight": 2, "at": "+0.3"})
sh("counter", 154, value={"from": 0, "to": -3227, "suffix": "억 원", "at": "+0.3", "color": "red"}, caption="5년 영업손실 합계 (계산)", icon="chart_down")
sh("versus", 155, colors=["#F6C7B6", "#E6E6E6"], left={"who": "m1", "title": "5년 적자 3,227억", "emotion": "shocked", "pose": "facepalm", "at": "+0.3"},
   right={"who": "hnc", "title": "인수 대금 3,107억", "emotion": "calm", "pose": "hold", "at": "3,107억"})
sh("table", [156, 158], items=[{"type": "receipt", "title": "매출 (DART · 보도)", "rows": [["2012년", "1조 3,650억"], ["2025년", "9,141억"]], "text": "4,500억 넘게 감소 (계산)", "at": "+0.2", "ring_at": "4,500억"}])
sh("chart", [159, 160], board="white", chart={"type": "bar", "values": [9141, 18435], "labels": ["남양유업", "매일유업"], "suffix": "억", "title": "2025년 매출 (네이버 증권)", "show_values": True, "highlight": 1, "at": "+0.3"},
   labels=[lab("약 2배", "2배입니다", "red")])
sh("closeup", 161, who="m1", side="left", set="home", time="day", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "주가는?", "at": "주가는", "thought": True})
sh("closeup", 162, who="hws", side="left", set="office", time="day", emotion="smug", pose="hips",
   labels=[lab("2012.12.28 종가 94만 2천 원 (보도)", "94만", "gold", x=1350, y=860, size=85)])
sh("counter", 163, value={"from": 942000, "to": 326500, "suffix": "원", "at": "+0.3", "color": "red"}, caption="2021년 4월 16일 종가 (보도)", icon="chart_down")
sh("chart", 164, board="chalk", chart={"type": "bar", "values": [7209, 2619], "labels": ["2012년 말", "2021.4.16"], "suffix": "억", "title": "남양유업 시가총액 (보도)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"})
sh("icon", 165, icons=[{"name": "chart_up", "label": "매일유업 쪽 시가총액은 늘었다 (보도)", "at": "+0.2"}])
sh("crowd", 166, count=20, emotion="calm", set="void", highlight="hws", at="등을",
   labels=[lab("시장이 등을 돌렸다", "등을", "red", size=110)])

# ── 7장 · 새 주인
chap("새 주인", "7장")
sh("closeup", [167, 168], who="m1", side="right", set="home", time="day", emotion="thinking", pose="think",
   bubble={"who": "m1", "text": "무엇부터?", "at": "무엇부터", "thought": True})
sh("wide", [169, 170], set="office", era="modern", wall="teal", time="day", tag="2024년 3월 29일",
   chars=[ch("hnc", 620, "calm", "arms_crossed"), ch("m1", 1300, "thinking", "idle")],
   labels=[lab("집행임원 제도 도입 (DART)", "집행임원", "gold", x=960, y=230, size=85), lab("이사회 = 감독 · 집행임원 = 경영", "감독하고", "cream", x=960, y=400, size=70)])
sh("closeup", 171, who="kse", side="right", set="office", time="day", emotion="confident", pose="present",
   lower_third={"name": "김승언", "sub": "대표집행임원 (DART)", "at": "김승언"})
sh("title", 172, text="과거와의 정리")
sh("table", 173, hand="kse", items=[{"type": "contract", "title": "고소장 (DART 2024.8.2)", "text": "전 회장 등 횡령·배임 혐의", "at": "+0.2", "stamp": {"text": "고소", "at": "고소했다고"}}])
sh("icon", 174, icons=[{"name": "book", "text": "기소", "label": "검찰, 재판에 넘김", "at": "+0.2"}])
sh("wide", 175, set="office", era="old", wall="plum", time="day", tag="2026년 1월 29일 · 서울중앙지법",
   chars=[ch("judge", 700, "calm", "present"), ch("hws", 1300, "sad", "stressed")],
   labels=[lab("형사 1심 선고", "1심", "cream", x=960, y=230, size=100)])
sh("closeup", 176, who="hws", side="left", set="office", time="day", emotion="sad", pose="stressed",
   labels=[lab("1심: 징역 3년 (DART)", "징역", "red", x=1350, y=700, size=100), lab("추징금 43억 7,658만 원", "추징금", "cream", x=1350, y=860, size=75)])
sh("table", 177, items=[{"type": "receipt", "title": "1심이 인정한 배임 (DART)", "rows": [["회사 콘도", "개인 사용"], ["가족", "법인차량 · 운전 직원 · 법인카드"]], "text": "배임 인정", "at": "+0.2"}])
sh("icon", 178, icons=[{"name": "lock", "label": "법정 구속은 안 됨 (보도)", "at": "+0.2"}])
sh("closeup", [179, 180], who="m1", side="left", set="home", time="day", emotion="calm", pose="explain",
   stamp={"text": "미확정 · 2심 중", "at": "확정되지", "color": "red"})
sh("icon", 181, icons=[{"name": "hourglass", "label": "결과는 단정할 수 없다", "at": "+0.2"}])
sh("title", 182, text="여덟 번째 '혹': 퇴직금")
sh("counter", [183, 184], value={"from": 0, "to": 44357754000, "suffix": "원", "at": "+0.3"}, caption="홍 전 회장 퇴직금 청구액 443억 5,775만 원 (DART 2024.6.12)", icon="moneybag")
sh("table", 185, hand="judge", items=[{"type": "newspaper", "title": "2026.8.27 1심 (DART)", "text": "퇴직금 청구 기각", "at": "+0.2", "stamp": {"text": "기각", "at": "기각합니다"}}])
sh("versus", 186, colors=["#E6E6E6", "#F6C7B6"], left={"who": "hws", "title": "청구 443억 → 기각", "emotion": "shocked", "pose": "facepalm", "at": "+0.3"},
   right={"who": "kse", "title": "오히려 11억 7,242만 원 반환", "emotion": "calm", "pose": "hold", "at": "11억"},
   stamp={"text": "1심", "at": "판결했습니다", "color": "red"})
sh("icon", 187, icons=[{"name": "hourglass", "label": "이 사건도 2심 진행 중 (DART)", "at": "+0.2"}])
sh("title", 188, text="오늘 가장 놀라운 숫자")
sh("table", 189, hand="hws", items=[{"type": "cash", "text": "피해변제 공탁금", "at": "+0.2"}])
sh("counter", 190, value={"from": 0, "to": 8270572053, "suffix": "원", "at": "+0.3", "color": "gold"}, caption="회사가 받은 피해변제 공탁금 82억 7,057만 원 (DART)", icon="moneybag")
sh("wide", 191, set="street", time="day",
   chars=[ch("kse", 700, "happy", "present", beats=[{"at": "특별배당으로", "pose": "celebrate"}]), ch("m1", 1250, "shocked", "idle", beats=[{"at": "특별배당으로", "pose": "celebrate", "emotion": "excited"}])],
   props=[{"icon": "money", "x": 960, "y": 780, "s": 0.7, "at": "특별배당으로"}],
   labels=[lab("전액 주주 특별배당", "특별배당으로", "gold", x=960, y=230, size=110)])
sh("closeup", 192, who="m1", side="right", set="home", time="day", emotion="shocked", pose="celebrate",
   labels=[lab("옛 주인 돈 → 주주 배당", "배당으로", "gold", x=600, y=860, size=95)])
sh("table", 193, items=[{"type": "receipt", "title": "2025년 결산 배당 (DART)", "rows": [["보통주 1주", "1,428원"], ["배당 총액", "112억 7,399만"]], "text": "일반 + 특별배당", "at": "+0.2"}])
sh("counter", [194, 195], value={"from": 0, "to": 158.61, "suffix": "%", "at": "+0.3", "color": "gold"}, caption="2025년 배당성향 (DART)", icon="coins",
   compare={"text": "번 돈보다 많이 나눔", "icon": "gift", "at": "+1.0"})
sh("icon", [196, 197], icons=[{"name": "lock", "label": "자기주식 매입 · 소각", "at": "+0.2"}, {"name": "calendar", "top": "2026", "text": "7월", "label": "보통주 32만 6,553주 소각", "at": "32만"}])
sh("table", [198, 199], items=[{"type": "contract", "title": "주식분할 (DART)", "text": "액면가 5,000원 → 500원 · 1주 → 10주", "at": "+0.2", "stamp": {"text": "1→10", "at": "500원으로"}}])
sh("closeup", 200, who="hws", side="right", set="office", time="dusk", emotion="sad", pose="shrug",
   labels=[lab("황제주는 옛말", "옛말이", "cream", x=600, y=860, size=110)])
sh("title", 201, text="그럼 실적은?")
sh("counter", [202, 203], value={"from": -98, "to": 52, "suffix": "억 원", "at": "+0.3", "color": "green"}, caption="2025년 연결 영업이익 (DART)", icon="chart_up",
   compare={"text": "2019년 이후 첫 연간 흑자", "icon": "trophy", "at": "2019년"})
sh("closeup", 204, who="kse", side="left", set="office", time="day", emotion="confident", pose="explain",
   bubble={"who": "kse", "text": "비용!", "icon": "coins", "at": "비용이었습니다"})
sh("chart", 205, board="white", chart={"type": "bar", "values": [2607, 1875], "labels": ["2023년", "2025년"], "suffix": "억", "title": "판매관리비 (보도)", "show_values": True, "highlight": 1, "trend": "down", "at": "+0.3"},
   labels=[lab("-28.1%", "28.1%", "green")])
sh("icon", 206, icons=[{"name": "chart_down", "label": "매출은 2년 연속 감소", "at": "+0.2"}])
sh("chart", 207, board="chalk", chart={"type": "bar", "values": [9968, 9528, 9141], "labels": ["2023", "2024", "2025"], "suffix": "억", "title": "연결 매출 (DART)", "show_values": True, "highlight": 2, "trend": "down", "at": "+0.3"})
sh("table", 208, hand="kse", items=[{"type": "receipt", "title": "2026년 3분기 (보도)", "rows": [["매출", "2,576억"], ["영업이익", "35억"]], "text": "1년 전보다 이익 2배+ (보도)", "at": "+0.2"}])
sh("chart", 209, board="white", chart={"type": "bar", "values": [17, 25, 5, 13, 35], "labels": ["25.3Q", "25.4Q", "26.1Q", "26.2Q", "26.3Q"], "suffix": "억", "title": "분기 영업이익 (네이버 증권)", "show_values": True, "highlight": 4, "at": "+0.3"},
   labels=[lab("5개 분기 연속 흑자", "5개", "green")])
sh("walk", 210, set="street", time="day", chars=[ch("kse", 0, "happy", "idle")],
   labels=[lab("바다 건너", "바다", "sky", x=1350, y=260, size=120)])
sh("map", 211, places=[{"name": "한국 공장", "x": 1350, "y": 520}, {"name": "바다 건너 시장", "x": 520, "y": 600}], vehicle="ship", at="+0.3",
   labels=[lab("1~9월 수출 약 697억 > 지난해 396억 (보도)", "697억", "gold")])
sh("counter", 212, value={"from": 4.1, "to": 9.4, "suffix": "%", "at": "+0.3", "color": "green"}, caption="매출 중 수출 비중 (1~9월, 보도)", icon="chart_up")
sh("closeup", [213, 214], who="m1", side="right", set="home", time="day", emotion="worried", pose="shrug",
   labels=[lab("1~9월 영업이익 53억 · 매출의 1% 미만 (계산)", "53억", "red", x=600, y=860, size=75)])

# ── 8장 · 지금 주가에 걸린 변수
chap("지금", "8장")
sh("title", 215, text="지금 주가에 걸린 변수")
sh("counter", [216, 217], value={"from": 0, "to": 42500, "suffix": "원", "at": "+0.3"}, caption="2026년 11월 27일 종가 기준 (네이버 증권)", icon="calendar",
   compare={"text": "보통주 시가총액 약 2,411억 원", "icon": "building", "at": "보통주"})
sh("versus", 218, colors=["#E6E6E6", "#D8F0D8"], left={"who": "m1", "title": "지금 42만 5천 원 (환산·계산)", "emotion": "worried", "pose": "idle", "at": "+0.3"},
   right={"who": "hnc", "title": "2021년 계약가 82만 원", "emotion": "calm", "pose": "hold", "at": "82만"})
sh("icon", 219, icons=[{"name": "book", "text": "0.34", "label": "주가순자산비율 0.34배 (네이버)", "at": "+0.2"}])
sh("list", 220, number=1, text="다음 실적", who="m1", emotion="thinking", badge="gold")
sh("icon", 221, icons=[{"name": "calendar", "top": "2027", "text": "미정", "label": "2026년 연간 실적 발표일 미공시", "at": "+0.2"}])
sh("closeup", 222, who="m1", side="right", set="home", time="day", emotion="calm", pose="explain",
   labels=[lab("지난 2년: 2월 10일 · 2월 12일 (DART)", "2월", "cream", x=600, y=860, size=80)])
sh("list", 223, number=2, text="재판", who="m1", emotion="worried", badge="red")
sh("table", 224, items=[{"type": "receipt", "title": "진행 중 (2026.11 기준)", "rows": [["형사 재판", "2심 진행 중"], ["퇴직금 소송", "2심 진행 중"]], "text": "결과 단정 금지", "at": "+0.2"}])
sh("list", 225, number=3, text="시장 그 자체", who="m1", emotion="sad", badge="sky")
sh("crowd", 226, count=12, emotion="calm", set="street", labels=[lab("우유 매출 감소 · 적은 출생아", "우유", "cream", size=90)])
sh("title", 227, text="체크할 숫자 3")
sh("counter", [228, 229], value={"from": 0, "to": 35, "suffix": "억 원", "at": "+0.3", "color": "green"}, caption="① 분기 영업이익 · 2026년 3분기 (보도)", icon="chart_up")
sh("counter", [230, 231], value={"from": 0, "to": 9.4, "suffix": "%", "at": "+0.3"}, caption="② 수출 비중 · 10% 넘을까 (보도)", icon="target")
sh("chart", [232, 233], board="chalk", chart={"type": "bar", "values": [9968, 9528, 9141], "labels": ["2023", "2024", "2025"], "suffix": "억", "title": "③ 연간 매출, 다시 늘까 (DART)", "show_values": True, "highlight": 2, "at": "+0.3"})
sh("map", 234, places=[{"name": "1971 · 아기 대회", "x": 1350, "y": 520}, {"name": "지금 · 바다 건너 손님", "x": 520, "y": 600}], vehicle="ship", at="+0.3")
sh("closeup", 235, who="m1", side="left", set="home", time="dusk", emotion="calm", pose="explain",
   stamp={"text": "신뢰", "at": "신뢰였고", "color": "red"})
sh("wide", [236, 239], set="office", era="modern", wall="cream", time="day",
   chars=[ch("hdy", 600, "smile", "wave"), ch("m1", 960, "happy", "wave"), ch("kse", 1320, "smile", "celebrate")],
   labels=[lab("구독 · 좋아요", "구독과", "lime", x=960, y=230, size=130), lab("출처는 설명란", "출처는", "cream", x=960, y=420)],
   polaroid={"at": "출처는", "who": "m1", "caption": "무너뜨린 건 우유가 아니라 신뢰"})

# 빈 화면 방지(2026-11-20 검수): 그래픽 장면의 첫 요소는 장면 시작 직후에 나오게 하고, 나머지만 대사 낱말에 맞춘다
for d in X:
    k = d.get("kind")
    if k == "icon" and d.get("icons"): d["icons"][0]["at"] = "+0.2"
    if k == "table" and d.get("items"): d["items"][0]["at"] = "+0.2"
    if k == "chart" and d.get("chart"): d["chart"]["at"] = "+0.3"
    if k == "counter" and d.get("value"): d["value"]["at"] = "+0.3"

story = {"title": "남양유업_v2", "mood": "dramatic", "pattern": 4,
  "pattern_info": {"name": "남양유업", "question": "모두가 아는 우유 회사, 왜 5년 연속 적자?"},
  "cast": {
    "hdy": {"skin": "tan", "outfit": "suit", "color": "#3A3A3A", "shirt": "#F2F2F2", "tie": "#B61917", "hair": "short", "hair_col": "#D8D8D8", "glasses": True},
    "hws": {"skin": "light", "outfit": "suit", "color": "#2E2D2C", "shirt": "#F2F2F2", "tie": "#7A1F2B", "hair": "slick", "hair_col": "#8A8480"},
    "ceo13": {"skin": "fair", "outfit": "suit", "color": "#4A4A52", "shirt": "#F2F2F2", "tie": "#2E6FB8", "hair": "short", "hair_col": "#2A2420"},
    "sales": {"skin": "tan", "outfit": "suit", "color": "#5A5A5A", "shirt": "#E8E8E8", "tie": "none", "hair": "short", "hair_col": "#1E1A18"},
    "dealer": {"skin": "olive", "outfit": "sweater", "color": "#A8743A", "hair": "short", "hair_col": "#3A2C22", "hat": "cap", "hat_col": "#2F5A46"},
    "ftc": {"skin": "light", "outfit": "suit", "color": "#1F3A6B", "shirt": "#F2F2F2", "tie": "#E0C020", "hair": "bun", "hair_col": "#3A2C22"},
    "res": {"skin": "fair", "outfit": "suit", "color": "#F2F2F2", "shirt": "#DDE6F0", "tie": "#B61917", "hair": "short", "hair_col": "#2A2420", "glasses": True},
    "gov": {"skin": "light", "outfit": "suit", "color": "#2A3F8F", "tie": "#F2F2F2", "hair": "long", "hair_col": "#2A2420"},
    "hnc": {"skin": "fair", "outfit": "suit", "color": "#1F2A44", "shirt": "#F2F2F2", "tie": "#5E8C6A", "hair": "slick", "hair_col": "#1E1A18"},
    "judge": {"skin": "tan", "outfit": "suit", "color": "#151515", "shirt": "#F2F2F2", "tie": "none", "hair": "bald", "glasses": True},
    "kse": {"skin": "light", "outfit": "suit", "color": "#2F3E5C", "shirt": "#F2F2F2", "tie": "#B61917", "hair": "short", "hair_col": "#2A2420", "glasses": True},
    "rival": {"skin": "fair", "outfit": "suit", "color": "#2E6FB8", "shirt": "#F2F2F2", "tie": "#F2F2F2", "hair": "curly", "hair_col": "#3A2C22"},
    "m1": {"skin": "fair", "outfit": "hoodie", "color": "#5E8C6A", "hair": "curly", "hair_col": "#3A2C22"}},
  "shots": X}
for d in X:
    if d.get("kind") == "walk":
        for c in d.get("chars", []): c.pop("x", None)
json.dump(story, open(os.path.join(P, "story.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(X), "shots")
