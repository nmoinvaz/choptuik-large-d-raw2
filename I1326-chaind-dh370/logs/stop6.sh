wait-arriba log --pattern 'sol 4 D 34.116 batch exit' --timeout 8h $HOME/Source/out-chaind/new/I1326-chaind-dh370/logs/lane6.log
process-arriba kill --full 'lane[6]\.sh' --tree >> $HOME/Source/out-chaind/new/I1326-chaind-dh370/logs/stop6.log 2>&1
sleep 3
process-arriba kill --full 'mode_finite\.py (batch|spectrum).*[s]2_' --tree >> $HOME/Source/out-chaind/new/I1326-chaind-dh370/logs/stop6.log 2>&1
echo "stopped lane6 $(date -u +%H:%M:%S)" >> $HOME/Source/out-chaind/new/I1326-chaind-dh370/logs/stop6.log
