#!/bin/bash
# solution 6: one step with tables of 80 digits from the stored states, two layouts at each D
cd ~/Source/out-1326low6; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=5 OMP_NUM_THREADS=5 OPENBLAS_NUM_THREADS=5
for s in D8.25_M137_N26+26+26+26+26+25+25+44_1.2_0.00683 D8.25_M137_N25+25+25+25+24+24+24+24+47_1.2_0.00683 \
         D8_M145_N25+25+25+24+24+24+24+24+46_1.2_0.00563 D8_M145_N27+27+27+27+27+26+26+26+48_1.2_0.00563 \
         D8.5_M129_N26+26+26+26+26+26+26+46_1.2_0.00816 D8.5_M129_N25+25+25+25+25+25+24+24+48_1.2_0.00816 \
         D8.8_M113_N26+26+25+25+25+25+42_1.2_0.00994 D8.8_M113_N28+28+28+28+27+27+44_1.2_0.00994 \
         D9.1_M105_N26+26+25+25+25+25+43_1.2_0.0119 D9.4_M97_N28+28+28+28+28+42_1.2_0.0141 \
         D8_M153_N26+26+26+26+26+25+25+25+25+51_1.2_0.00563 D8_M161_N26+26+26+26+26+25+25+25+25+51_1.2_0.00563; do
  gtimeout 1800 nice -n 10 ~/Source/venv-1328s4/bin/python -u tool11/log_inputs.py step "st/r6_${s}_n1.npz" --out=step11.jsonl; echo "rc $? $s $(date -u +%T)"
done > st6.log 2>&1
echo "end $(date -u +%T)" > st6.rc
