import sys, time, cProfile, pstats
sys.path.insert(0, 'D:/choptuik-whytwo/solver/newmath')
import why_two as w
dirs = {"in": "D:/choptuik-whytwo-out/in/states", "d5": "D:/choptuik-whytwo-out/in/holes"}
t=time.time(); bg = w.Bg(w.state_path(3.96, dirs)); print('bg', time.time()-t)
for J in (12, 16):
    t=time.time(); p = w.Why(bg, 2.0, J=J); print('init', time.time()-t)
    t=time.time(); p.build(); print(J,'build', time.time()-t)
    t=time.time(); f={}; M=p.matching(0.01+0.64j, f); print(J,'match first', time.time()-t)
    t=time.time(); M=p.matching(0.01+0.64j, f); print(J,'match', time.time()-t)
pr=cProfile.Profile(); pr.enable(); M=p.matching(0.01+0.64j, f); p2=w.Why(bg,2.1,J=16); p2.build(); pr.disable()
st=pstats.Stats(pr); st.sort_stats('tottime').print_stats(14)
