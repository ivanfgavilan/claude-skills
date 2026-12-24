#!/bin/zsh
# Saca el halo claro que queda al recortar a alguien filmado a contraluz, borra pedazos de pared/lámpara pegados al borde
# (color crema: claro y poco rojo; el interior de la persona queda protegido) y empareja el color con un fondo cálido y oscuro.
# CORTE = altura (px) hasta donde busca pared/lámpara; dejarla ARRIBA de los hombros o les come pedacitos (800 por defecto).
# MANO = instantes en que la mano movida a contraluz deja jirones, ej: MANO='between(t,9.9,10.5)' (solo mitad derecha).
# Uso: limpiar_borde.sh persona.webm salida.webm [segundos desde] [duración]
E="erosion,erosion,erosion,erosion,erosion"
ffmpeg -v error -y -c:v libvpx-vp9 ${3:+-ss} $3 -i $1 ${4:+-t} $4 -filter_complex "[0:v]format=yuva420p,split=3[c][m][k0];[m]alphaextract,format=gray,split[m1][m2];[m2]scale=270:480,gblur=sigma=6,lutyuv=y='if(gt(val,247),255,0)',scale=1080:1920[dentro];
[k0]scale=540:960,format=yuv444p,extractplanes=y+u+v[p1][p2][p3];[p1]split[py][qy];[p2]split[pu][qu];[p3]split[pv][qv];[py]lutyuv=y='if(gt(val,95),255,0)'[ky];[pu]lutyuv=y='if(lt(val,122),255,0)'[ku];[pv]lutyuv=y='if(lt(val,136),255,0)'[kv];[ky][ku]blend=all_mode=darken[k1];[k1][kv]blend=all_mode=darken,drawbox=x=0:y=${CORTE:-800}/2:w=540:h=960:color=black:t=fill[ka];[qy]lutyuv=y='if(gt(val,150),255,0)'[ly];[qu]lutyuv=y='if(lt(val,121),255,0)'[lu];[qv]lutyuv=y='if(lt(val,147),255,0)'[lv];[ly][lu]blend=all_mode=darken[l1];[l1][lv]blend=all_mode=darken,drawbox=x=0:y=0:w=310:h=960:color=black:t=fill[kb];[ka][kb]blend=all_mode=lighten:enable='${MANO:-0}',median=radius=2,dilation,dilation,dilation,dilation,negate,scale=1080:1920[queda];
[queda][dentro]blend=all_mode=lighten[ok];[m1][ok]blend=all_mode=darken,$E,gblur=sigma=2.2,lutyuv=y='clip((val-110)*2.1,0,255)'[a];
[c]format=gbrp,huesaturation=saturation=-0.75:colors=b+c:strength=2,eq=contrast=1.06:brightness=-0.02:saturation=1.03,colorbalance=rm=.045:bm=-.06:rh=.02:bh=-.05,format=yuv420p[k];[k][a]alphamerge,format=yuva420p[v]" -map "[v]" -an -c:v libvpx-vp9 -crf 20 -b:v 0 -g 30 -deadline realtime -cpu-used 6 -row-mt 1 -tile-columns 2 -threads 8 -auto-alt-ref 0 -color_primaries bt709 -color_trc bt709 -colorspace bt709 $2
