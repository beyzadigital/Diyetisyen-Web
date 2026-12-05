#!/bin/bash
# Her sahne icin 3 sn zoompan klibi uretir, birlestirir, sesi ekler
set -e
cd "$(dirname "$0")"
AUD=/root/.claude/uploads/78cd1765-fd20-5918-87e7-c7cca8f7cc78/82006452-merve_adam_tonu_v4.mp3
Z=0.0017; MAX=1.18
move() { # n frames -> zoompan expression
  if [ $1 -eq 20 ]; then echo "z='min(zoom+0.0030,1.30)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"; return; fi  # son sahne: karaktere belirgin zoom-in
  case $(( ($1-1) % 5 )) in
    0) echo "z='min(zoom+$Z,$MAX)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'";;               # yavas zoom-in merkez
    1) echo "z=1.18:x='(iw-iw/zoom)*on/$2':y='ih/2-(ih/zoom/2)'";;                             # soldan saga pan
    2) echo "z='if(eq(on,0),$MAX,max(zoom-$Z,1.0))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'";; # zoom-out
    3) echo "z='min(zoom+$Z,$MAX)':x='iw/2-(iw/zoom/2)':y='(ih-ih/zoom)*0.25'";;                # zoom-in ustte (yuz)
    4) echo "z=1.18:x='(iw-iw/zoom)*(1-on/$2)':y='ih/2-(ih/zoom/2)'";;                         # sagdan sola pan
  esac
}
for i in $(seq 1 20); do
  n=$(printf %02d $i); F=90; [ $i -eq 20 ] && F=104
  ffmpeg -v error -y -i scenes/s$n.png -vf "scale=1620:2880:force_original_aspect_ratio=increase,crop=1620:2880,zoompan=$(move $i $F):d=$F:s=1080x1920:fps=30,format=yuv420p" -c:v libx264 -preset medium -crf 18 clips/c$n.mp4
done
for i in $(seq 1 20); do echo "file 'clips/c$(printf %02d $i).mp4'"; done > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -i "$AUD" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest reels_final.mp4
