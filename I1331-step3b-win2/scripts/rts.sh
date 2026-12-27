# usage: bash rts.sh  (the shooting states and vectors of D 12, from the raw repository)
cd /d/choptuik-large-d-raw
git show origin/main:I1326-ninth-mm5/newton/nodes/s2/s2_D12_M33_J200_a0.08.npz > /d/choptuik-1331control-out/step3b/st/s2_D12_series.npz
git show origin/main:I1326-ninth-mm5/newton/nodes/s2/s2_D12_M33_J200_a0.08.txt > /d/choptuik-1331control-out/step3b/st/s2_D12_series.txt
