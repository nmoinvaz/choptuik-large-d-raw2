import sys; from log_colloc import *
for f in sys.argv[1:]:
    q=np.load(f); s=Log(str(q["D"]),int(q["M"]),int(q["N"]),str(q["uend"]),str(q["u0"]),str(q["bend"]) if "bend" in q else "0"); print(f, "leave at uend %.4f, cone local %.4f mean %.4f"%leave(s,DD(q["h"],q["l"])))
