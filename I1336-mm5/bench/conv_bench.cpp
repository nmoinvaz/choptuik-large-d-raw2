// The C++ solver's Cauchy sums on the data of the Rust bench examples/conv_bench.rs: ./conv_bench [g] [j] [reps]
#include <arm_neon.h>
#include <mpfr.h>

#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
typedef uint64_t u64;
#include "ladder_dd.h"
namespace narrow {
#include "ladder_f64.h"
}

static double value(long i, long l, long which) { return (double)((i * 131 + l * 17 + which * 7919) % 1009 - 504) / 1009.0; }
static Fx third(double v) {
    Fx r = divi(Fx{v, 0}, 3);
    return r;
}

template <class T, class Make, class Conv>
static void run(const char* name, int g, int j, int reps, Make make, Conv cv) {
    int s = j + 3;
    std::vector<T> x((size_t)g * s), y((size_t)g * s), out(g);
    for (int i = 0; i < g; i++)
        for (int l = 0; l < s; l++) x[(size_t)i * s + l] = make(value(i, l, 0)), y[(size_t)i * s + l] = make(value(i, l, 1));
    for (int r = 0; r < reps; r++) {
        double check = 0;
        auto t = std::chrono::steady_clock::now();
        for (int k = 0; k <= j; k++) {
            for (int i = 0; i < g; i++) out[i] = cv(&x[(size_t)i * s], &y[(size_t)i * s], k);
            check += *(double*)&out[1];
        }
        double sec = std::chrono::duration<double>(std::chrono::steady_clock::now() - t).count();
        double terms = (double)g * ((double)(j + 1) * (j + 2) / 2);
        printf("cpp %s run %d: %.4f s, %.4f ns per term, check %.17e\n", name, r, sec, sec / terms * 1e9, check);
    }
}

int main(int argc, char** argv) {
    int g = argc > 1 ? atoi(argv[1]) : 88, j = argc > 2 ? atoi(argv[2]) : 2000, reps = argc > 3 ? atoi(argv[3]) : 3;
    run<Fx>("dd", g, j, reps, third, [](const Fx* a, const Fx* b, int k) { return conv(a, b, k, 0); });
    run<double>("f64", g, j, reps, [](double v) { return v / 3.0; },
                [](const double* a, const double* b, int k) { return narrow::conv(a, b, k, 0); });
}
