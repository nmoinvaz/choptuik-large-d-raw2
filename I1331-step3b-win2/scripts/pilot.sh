# usage: bash pilot.sh  (solution 1's mode added alone: 4096 and 8192 cells, and 4096 at 10x the amplitude)
B=D:/choptuik-1331control-out/step3b
R=D:/choptuik-1331control-out/step3/run_a.sh
C=D:/choptuik-large-d-raw2/I1331-control-win2
bash $R m_4096 $B/s1/shape.npz 4096 $C $B/s1 3.232e-9 &
bash $R m_8192 $B/s1/shape.npz 8192 $C $B/s1 3.232e-9 &
bash $R m10_4096 $B/s1/shape.npz 4096 $C $B/s1 3.232e-8 &
wait
tail -n 1 $B/s1/m_4096.log $B/s1/m_8192.log $B/s1/m10_4096.log | cut -c1-300
