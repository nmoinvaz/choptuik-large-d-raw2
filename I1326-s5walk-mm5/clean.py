#!/usr/bin/env python3
"""clean.py IN OUT [--fit=8:24] [--leave=3] [--zero]   or   clean.py --show IN...

The harmonics of a state on 128 times must fall like exp(-d k). d is the slope of ln of the largest size over the periodic fields
against the harmonic k in the range --fit. Each field and node gets its own line of that slope, through its largest point in the
range. From the first k above the range where a size is more than --leave times its line, every size above the line is put on the
line (phase kept), or set to 0 with --zero. mu is not touched. --show prints d and the envelope and writes nothing."""
import struct
import sys

import numpy as np

ODD = np.array([0, 0, 1] + [0, 0, 0, 0, 0, 1, 1] * 9 + [0, 0, 0, 1])


def read(path):
    with open(path) as f:
        rows = f.read().split("\n")
    i = next(k for k, s in enumerate(rows) if s.startswith("n "))
    pairs = [[struct.unpack(">d", bytes.fromhex(x))[0] for x in s.split()] for s in rows[i + 1:] if s]
    return rows[: i + 1], np.array(pairs)


def spectrum(chunk, odd):
    """The complex coefficients and their harmonics k: whole for a periodic field, half-odd for an antiperiodic one."""
    if not odd:
        return np.fft.rfft(chunk), np.arange(len(chunk) // 2 + 1.0)
    a = np.fft.rfft(np.hstack([chunk, -chunk]))[1::2]
    return a, np.arange(len(a)) + 0.5


def back(a, odd, m):
    if not odd:
        return np.fft.irfft(a, m)
    full = np.zeros(m + 1, complex)
    full[1::2] = a
    return np.fft.irfft(full, 2 * m)[:m]


def slope(c, lo, hi):
    """d from the envelope of the periodic fields, the largest misfit in ln, and the envelope."""
    env = np.max([np.abs(spectrum(chunk, 0)[0]) for chunk, odd in zip(c, ODD) if not odd], axis=0) / c.shape[1]
    k = np.arange(lo, hi + 1)
    line = np.polyfit(k, np.log(env[k]), 1)
    return -line[0], np.abs(np.log(env[k]) - np.polyval(line, k)).max(), env


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opt = dict(a[2:].split("=") if "=" in a else (a[2:], "") for a in sys.argv[1:] if a.startswith("--"))
    lo, hi = (int(x) for x in opt.get("fit", "8:24").split(":"))
    leave = float(opt.get("leave", 3))
    if "show" in opt:
        for path in args:
            v = read(path)[1]
            d, miss, env = slope(v[:-1].sum(axis=1).reshape(70, -1), lo, hi)
            print(f"{path.split('out-s5walk/')[-1]:26s} d {d:.3f} misfit {miss:.2f} | "
                  + " ".join(f"{h}:{env[h]:.0e}" for h in range(8, 49, 4)))
        return
    head, v = read(args[0])
    m = 128
    c = v[:-1].sum(axis=1).reshape(70, m)
    d, miss, _ = slope(c, lo, hi)
    new, firsts = c.copy(), []
    for i, (chunk, odd) in enumerate(zip(c, ODD)):
        a, k = spectrum(chunk, odd)
        size = np.abs(a)
        fit = (k >= lo) & (k <= hi)
        line = np.exp(np.max(np.log(size[fit] + 1e-300) + d * k[fit]) - d * k)
        over = np.flatnonzero((k > hi) & (size > leave * line))
        if len(over) == 0:
            continue
        first = over[0]
        firsts.append(k[first])
        factor = np.ones_like(size)
        tail = np.arange(len(k)) >= first
        factor[tail] = 0.0 if "zero" in opt else np.minimum(1.0, line[tail] / np.maximum(size[tail], 1e-300))
        new[i] = chunk + back(a * (factor - 1.0), odd, m)
    change = (new - c).ravel()
    hi_, lo_ = v[:-1, 0], v[:-1, 1]
    s = hi_ + change
    t = s - hi_
    err = (hi_ - (s - t)) + (change - t) + lo_
    top = s + err
    out = np.column_stack([top, err - (top - s)])
    with open(args[1], "w") as f:
        f.write("\n".join(head) + "\n")
        for a, b in np.vstack([out, v[-1:]]):
            f.write(f"{struct.pack('>d', a).hex()} {struct.pack('>d', b).hex()}\n")
    print(f"clean: d {d:.3f} (misfit {miss:.2f} on k {lo}..{hi}), {len(firsts)} of 70 cut"
          + (f", first k {min(firsts):g} median {np.median(firsts):g}" if firsts else "")
          + f", largest change {np.abs(change).max():.1e}")


if __name__ == "__main__":
    main()
