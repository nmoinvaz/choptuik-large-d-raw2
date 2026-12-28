big: 44757 busy samples
     87.5%  add_prod
      5.4%  _platform_memmove
      2.7%  eliminate
      1.6%  finish
    add_prod by source line: big.rs:973 82%, big.rs:969 8%, big.rs:960 2%, big.rs:968 2%
    memmove by caller: simd.rs:316 47%, ladder.rs:851 29%, ladder.rs:163 12%, ladder.rs:170 11%
cpp: 23307 busy samples
     98.1%  dot(Fx
      1.0%  eliminate
      0.2%  __udivmodti4
      0.2%  muli
    memmove by caller: mpfr_mul  (in libmpfr.6.dylib) + 1756  [0x102b672d0] 50%, std::vector<Fx>::__assign_with_size[abi:nqe230107]<std::_Cla 50%
