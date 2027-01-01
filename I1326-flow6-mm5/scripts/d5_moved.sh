# D 5: both moved starts on the second grid, 4 threads each, after the D 4 runs have ended
. /Users/nathan/Source/out-flow6/lib.sh; cd $O
export PATH=/opt/homebrew/bin:$HOME/.local/bin:$PATH
wait-arriba log accept_4.out -p 'ACCEPT RUNS DONE' --existing > /dev/null
dh=$(awk 'NR==3{printf "%.6f", 0.001*$1}' sol/s6_5_G2.txt)
run 4 solve sol/s6_5_G2.txt sol/x_5_G2_up.txt it=30 dh=$dh $G2 tol=1e-13 > logs/s6_5_G2_hup.log 2>&1 &
run 4 solve sol/s6_5_G2.txt sol/x_5_G2_dn.txt it=30 dh=-$dh $G2 tol=1e-13 > logs/s6_5_G2_hdn.log 2>&1 &
wait
tail -n1 logs/s6_5_G2_hup.log logs/s6_5_G2_hdn.log
echo "D5 MOVED DONE"
