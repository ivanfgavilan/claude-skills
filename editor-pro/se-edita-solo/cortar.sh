# cortes: crudo 53.6-56.6 | 89.5-93.95 | 128.95-132.4  (t = raw-53.6 | raw-86.5 | raw-121.5)
IN=CRUDO.mov; C="-ss 53.6 -t 3 -i $IN -ss 89.5 -t 4.45 -i $IN -ss 128.95 -t 3.45 -i $IN"
X="-c:v libx264 -crf 14 -preset fast -g 15 -pix_fmt yuv420p -color_range tv -color_primaries bt709 -color_trc bt709 -colorspace bt709"
GR="hqdn3d=1.2:1:2:2,curves=all='0/0 0.12/0.09 0.4/0.47 0.62/0.67 0.82/0.77 1/0.96',eq=saturation=1.38,selectivecolor=blues=.35 .12 -.25 .22:cyans=.35 .08 -.2 .2:blacks=0 0 .12 .05:reds=.12 -.2 .16 0:magentas=.25 -.45 .2 0,colorbalance=rm=.05:bm=-.04:rh=.03:bh=-.02:bs=-.2:rs=.05:gs=.02,vignette=PI/6"
ffmpeg -v error -y ${=C} -filter_complex "[0:v][1:v][2:v]concat=n=3:v=1:a=0,fps=30,scale=in_range=full:out_range=tv,split[p][q];[q]crop=560:996:225:712,scale=1120:1992:flags=lanczos,unsharp=5:5:0.5,split[r][s];[s]${GR}[t]" -map "[p]" ${=X} public/crudo.mp4 -map "[r]" ${=X} public/cerca.mp4 -map "[t]" ${=X} public/color.mp4 &
ffmpeg -v error -y ${=C} -filter_complex "[0:a]afade=t=out:st=2.96:d=0.04[a];[1:a]afade=t=in:d=0.03,afade=t=out:st=4.41:d=0.04[b];[2:a]afade=t=in:d=0.03[c];[a][b][c]concat=n=3:v=0:a=1,highpass=f=80" -ar 48000 -ac 1 voz.wav; wait
