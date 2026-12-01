#!/bin/bash
# CEO 편 한 편 빌드(녹음 → 타이밍 → 패턴 → 렌더 → 스킨 → 소리 → 마감 → 받아쓰기 검수).
#   setsid nohup bash neural-studio/tools/ceo/build.sh <프로젝트 폴더 이름> > /tmp/claude-0/hft/build_<이름>.out 2>&1 < /dev/null & disown
#   재녹음:  bash neural-studio/tools/ceo/build.sh <이름> retake   (rerecord.json 필요)
# 진행 기록: /tmp/claude-0/hft/q.log (TTS_START·BUILT·BUILD_FAIL·RETAKE_DONE)
R=/home/user/kimhyeoncheol; NS=$R/neural-studio; S=$R/.claude/skills/reachmora-2d-longform
N=$1; P=$NS/projects/$N; H=/tmp/claude-0/hft; mkdir -p $H; L=$H/q.log
export QWEN_TTS_HOME=$HOME/.cache/yeouido-tts
log(){ echo "$1 $N $(date -u +%H:%M)" >> $L; }
fail(){ log "$1"; exit 1; }
if [ "$2" = retake ]; then
  nice python3 $NS/tools/rm_retake.py $P --takes ${RT_TAKES:-6} --model ${RT_MODEL:-medium} > $H/rt_$N.log 2>&1 || fail RETAKE_FAIL
  cd $S && nice python3 -m engine audio $P > $H/remix_$N.log 2>&1 && nice python3 -m engine final $P --title v2 >> $H/remix_$N.log 2>&1 || fail RETAKE_FAIL
  log RETAKE_DONE; exit 0
fi
log TTS_START
nice python3 $NS/tools/rm_tts.py $P > $H/tts_$N.log 2>&1 || fail TTS_FAIL
python3 $S/tools/ko_timing.py $P --wavs $P/tts >> $H/tts_$N.log 2>&1 || fail TTS_FAIL
{ ! grep -q '"pattern"' $P/story.json || python3 $NS/tools/vpattern.py apply $P; } >> $P/work_build.log 2>&1
cd $S
{ nice python3 -m engine plan $P && nice python3 -m engine render $P --jobs ${JOBS:-2}; } >> $P/work_build.log 2>&1 || fail BUILD_FAIL
rm -rf $P/work/segs
{ ! grep -q '"pattern"' $P/story.json || [ -f $P/work/SKINNED ] || python3 $NS/tools/vpattern.py skin $P; } >> $P/work_build.log 2>&1 || fail BUILD_FAIL
{ nice python3 -m engine audio $P && nice python3 -m engine final $P --title v2; } >> $P/work_build.log 2>&1 || fail BUILD_FAIL
touch $P/BUILT; log BUILT
nice python3 $NS/tools/ceo/wc_check.py $P > $H/wc_$N.log 2> $H/wc_$N.err; log WC_DONE
