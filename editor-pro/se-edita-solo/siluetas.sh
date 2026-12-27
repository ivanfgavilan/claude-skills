# siluetas de los tramos con texto por detras
SEL="between(n,476,494)+between(n,613,629)+between(n,725,743)+between(n,874,932)"
ffmpeg -v error -y -i pc/cerca.mp4 -vf "select='$SEL',setpts=N/30/TB,scale=720:-2" -r 30 -c:v libx264 -crf 12 -pix_fmt yuv420p c/sg.mp4
npx hyperframes remove-background c/sg.mp4 -o c/sm.webm 2>&1 | tail -1
V9=(-c:v libvpx-vp9 -crf 18 -b:v 0 -g 10 -deadline good -cpu-used 4 -row-mt 1 -auto-alt-ref 0 -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709)
i=1; for r in "0 19 476" "19 17 613" "36 19 725" "55 59 874"; do set -- ${=r}
ffmpeg -v error -y -c:v libvpx-vp9 -i c/sm.webm -i pc/color.mp4 -filter_complex "[0]format=yuva420p,alphaextract,trim=start_frame=${1}:end_frame=$(($1+$2)),setpts=PTS-STARTPTS,scale=1120:1992,format=gray,erosion=coordinates=66,gblur=sigma=1.2,lut=y='clip((val-50)*1.45,0,255)'[m];[1]trim=start_frame=${3}:end_frame=$(($3+$2)),setpts=PTS-STARTPTS[c];[c][m]alphamerge,format=yuva420p[o]" -map "[o]" -r 30 $V9 pc/s$i.webm & i=$((i+1)); done; wait
