#!/bin/bash
# Runs one TVTower stress test in its own copy of the game folder.
# usage: run.sh <name> <max-realtime-seconds> <hang-seconds> [game args...]
NAME=$1; MAXSEC=$2; HANGSEC=$3; shift 3
SRC=/home/claude/tvtower
RUN=/home/claude/stress/runs/$NAME
rm -rf "$RUN"; mkdir -p "$RUN"
# lightweight copy: link read-only data, copy the binary
for f in "$SRC"/*; do
  b=$(basename "$f")
  case "$b" in logfiles|savegames|config) ;; *) ln -s "$f" "$RUN/$b";; esac
done
cp -r "$SRC/config" "$RUN/config"
# SYNC_AI=1: game waits for the AI players (realistic AI behaviour at high speed)
if [ -n "$SYNC_AI" ]; then
  sed -i 's#<DEV_SYNC_AI_ON_TIME value="FALSE" />#<DEV_SYNC_AI_ON_TIME value="TRUE" />#' "$RUN/config/DEV.xml"
fi
rm -f "$RUN/TVTower_Linux64"; cp "${BIN:-$SRC/TVTower_Linux64}" "$RUN/TVTower_Linux64"
mkdir -p "$RUN/logfiles" "$RUN/savegames"
cd "$RUN"
DISP=$((100 + RANDOM % 800))
Xvfb :$DISP -screen 0 1024x768x24 >/dev/null 2>&1 & XPID=$!
sleep 2
START=$(date +%s)
if [ -n "$GDB" ]; then
  DISPLAY=:$DISP gdb -q -batch -ex "set pagination off" -ex "handle SIGPIPE nostop noprint" -ex "handle SIG32 nostop noprint" -ex "handle SIGPWR nostop noprint pass" -ex "handle SIGXCPU nostop noprint pass" -ex run -ex "echo \\n=== BACKTRACE ===\\n" -ex "thread apply all bt 25" --args ./TVTower_Linux64 -stresstest "$@" > console.txt 2>&1 & GPID=$!
else
  DISPLAY=:$DISP ./TVTower_Linux64 -stresstest "$@" > console.txt 2>&1 & GPID=$!
fi
STATUS=running
while kill -0 $GPID 2>/dev/null; do
  sleep 5
  NOW=$(date +%s)
  if [ $((NOW-START)) -gt $MAXSEC ]; then STATUS=timeout; kill -9 $GPID; break; fi
  LAST=$(stat -c %Y logfiles/stresstest.csv 2>/dev/null || echo $START)
  if [ $((NOW-LAST)) -gt $HANGSEC ]; then STATUS=hang; kill -ABRT $GPID; sleep 2; kill -9 $GPID 2>/dev/null; break; fi
  # record process memory every 30s
  if [ $(( (NOW-START) % 30 )) -lt 5 ]; then echo "$((NOW-START)) $(ps -o rss= -p $GPID)" >> rss.txt; fi
done
wait $GPID 2>/dev/null; CODE=$?
[ "$STATUS" = running ] && STATUS=exited
kill $XPID 2>/dev/null
echo "status=$STATUS exitcode=$CODE realseconds=$(( $(date +%s)-START )) args=$*" > result.txt
cat result.txt
