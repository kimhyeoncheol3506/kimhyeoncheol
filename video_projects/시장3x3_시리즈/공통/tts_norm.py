import json,sys
sys.path.insert(0,"/home/user/kimhyeoncheol/.claude/skills/ko-tts-pronounce"); import ko_tts
for a,b in [("01_대본/대본데이터.json","01_대본/_tts_본편.json"),("01_대본/short1.json","01_대본/_tts_short1.json")]:
    D=json.load(open(a))
    for s in D["sections"]:
        for x in s["sentences"]: x[0]=ko_tts.normalize(x[0]).replace("만 천","만 일천")
    json.dump(D,open(b,"w"),ensure_ascii=False,indent=1)
