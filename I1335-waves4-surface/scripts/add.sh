# . add.sh, then: addrw PRIORITY SAMPLE L DXI TAG [ring_waves options]   queue one ring_waves.py rates run; its csv is rw/<sample>_l<L>_<TAG>.csv
O=C:/Users/nathan/Source/out-waves4
add(){ n=$1; shift; echo "sh $O/job.sh $n $*" > $O/queue2/$n; }
addrw(){ p=$1; bg=$2; l=$3; dxi=$4; tag=$5; shift 5; b=$(basename $bg .npz); add ${p}_${b}_l${l}_$tag ring_waves.py rates $bg $l --cfl=0.2 --dxi=$dxi --nochecks --diss=100 --csv=$O/rw/${b}_l${l}_$tag.csv "$@"; }
work(){ for i in $(seq $1); do nohup sh $O/worker2.sh > $O/logs/worker.$(date +%s).$i.log 2>&1 < /dev/null & done; }
addspec () 
{ 
    p=$1;
    bg=$2;
    l=$3;
    N=$4;
    nt=$5;
    k=$6;
    tag=D$7_l${l}_N${N}_nt${nt}_k$k;
    add ${p}_spec_$tag waves_higher.py spectrum $bg $l --out=$O/spec/$tag.csv --degrees=$N --nt=$nt --kappa=$k --top=16
}
ring () 
{ 
    p=$1;
    bg=$2;
    l=$3;
    dxi=$4;
    xmin=$5;
    it=$6;
    tag=$7;
    shift 7;
    b=$(basename $bg .npz);
    n=${p}_${b}_l${l}_$tag;
    add $n ring_waves.py rates $bg $l --cfl=0.2 --dxi=$dxi --nochecks --diss=1000 --xmin=$xmin --iters=$it --csv=$O/rw/${b}_l${l}_$tag.csv "$@"
}
