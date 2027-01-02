from exp import *
for k in (1, 2, 3, 5, 6):
    for M in (128, 192, 256):
        for marks in ((0.998, 0.999), (0.9998, 0.9999)):
            if M == 256 and k < 5: continue
            t = time.time(); r = march(k, M, marks)
            print(k, M, marks, None if r is None else ('radius %.1e field %.1e steps %d' % r), f'{time.time()-t:.1f}s', flush=True)
