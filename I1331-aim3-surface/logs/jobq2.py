"""jobq2.py FOLDER:MARGIN:SPEC ...: float64 borders two at a time, jobq.py's job"""
import sys
from concurrent.futures import ThreadPoolExecutor
import jobq

if __name__ == '__main__':
    import os
    os.chdir(jobq.ROOT)
    with ThreadPoolExecutor(2) as ex:
        list(ex.map(lambda a: jobq.one(*a.split('|')), sys.argv[1:]))
    print('done', flush=True)
