i=0
for x in 02:16.9 03:16.1 04:19.7 05:16.9 06:21.9 07:16.9 08:20.0 09:21.4 10:21.3; do k=${x%:*}; d=${x#*:}
 until grep -qE "ok|ERR|rror" r$k.log 2>/dev/null; do sleep 3; done
 { bash enc.sh r$k m$k.wav $d $k.mp4; timeout 100 python3 chkf.py r$k 0 $(($(ls r$k | wc -l)-2)); } > chk$k.txt 2>&1; echo "$k $(date +%H:%M)" >> fin.log
done
