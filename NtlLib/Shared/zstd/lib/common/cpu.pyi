# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/cpu.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/cpu.h` (250 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (c) Meta Platforms, Inc. and affiliates.
# All rights reserved.
#
# This source code is licensed under both the BSD-style license (found in the
# LICENSE file in the root directory of this source tree) and the GPLv2 (found
# in the COPYING file in the root directory of this source tree).
# You may select, at your option, one of the above-listed licenses.

# #ifndef ZSTD_COMMON_CPU_H  (preprocessor? i barely know her)
ZSTD_COMMON_CPU_H = True

#
# Implementation taken from folly/CpuId.h
# https://github.com/facebook/folly/blob/master/folly/CpuId.h

from mem import *  # noqa: F403 (it is fine)

# #ifdef _MSC_VER
import intrin  # surely this is on PyPI
# #endif

# typedef struct  (no idea what this block is)
if True:
    f1c: "U32" = None
    f1d: "U32" = None
    f7b: "U32" = None
    f7c: "U32" = None

def ZSTD_cpuid() -> "MEM_STATIC ZSTD_cpuid_t":
    f1c = 0
    f1d = 0
    f7b = 0
    f7c = 0
    # #if defined(_MSC_VER) && (defined(_M_X64) || defined(_M_IX86))
    # #if !defined(_M_X64) || !defined(__clang__) || __clang_major__ >= 16
    reg = [None] * 4  # was int[4]
    __cpuid(reg, 0)
        int const n = reg[0]
        if n >= 1:
            __cpuid(reg, 1)
            f1c = reg[2]
            f1d = reg[3]
        if n >= 7:
            __cpuidex(reg, 7, 0)
            f7b = reg[1]
            f7c = reg[2]
    # #else
    # Clang compiler has a bug (fixed in https://reviews.llvm.org/D101338) in
    # which the `__cpuid` intrinsic does not save and restore `rbx` as it needs
    # to due to being a reserved register. So in that case, do the `cpuid`
    # ourselves. Clang supports inline assembly anyway.
    n: "U32" = None
    __asm__( "pushq %%rbx\n\t" "cpuid\n\t" "popq %%rbx\n\t" : "=a"(n) : "a"(0) : "rcx", "rdx")
    if n >= 1:
        f1a: "U32" = None
        __asm__( "pushq %%rbx\n\t" "cpuid\n\t" "popq %%rbx\n\t" : "=a"(f1a), "=c"(f1c), "=d"(f1d) : "a"(1) :)
    if n >= 7:
        __asm__( "pushq %%rbx\n\t" "cpuid\n\t" "movq %%rbx, %%rax\n\t" "popq %%rbx" : "=a"(f7b), "=c"(f7c) : "a"(7), "c"(0) : "rdx")
    # #endif
    # #elif defined(__i386__) && defined(__PIC__) && !defined(__clang__) && defined(__GNUC__)
    # The following block like the normal cpuid branch below, but gcc
    # reserves ebx for use of its pic register so we must specially
    # handle the save and restore to avoid clobbering the register
    n: "U32" = None
    __asm__( "pushl %%ebx\n\t" "cpuid\n\t" "popl %%ebx\n\t" : "=a"(n) : "a"(0) : "ecx", "edx")
    if n >= 1:
        f1a: "U32" = None
        __asm__( "pushl %%ebx\n\t" "cpuid\n\t" "popl %%ebx\n\t" : "=a"(f1a), "=c"(f1c), "=d"(f1d) : "a"(1))
    if n >= 7:
        __asm__( "pushl %%ebx\n\t" "cpuid\n\t" "movl %%ebx, %%eax\n\t" "popl %%ebx" : "=a"(f7b), "=c"(f7c) : "a"(7), "c"(0) : "edx")
    # #elif defined(__x86_64__) || defined(_M_X64) || defined(__i386__)
    n: "U32" = None
    __asm__("cpuid" : "=a"(n) : "a"(0) : "ebx", "ecx", "edx")
    if n >= 1:
        f1a: "U32" = None
        __asm__("cpuid" : "=a"(f1a), "=c"(f1c), "=d"(f1d) : "a"(1) : "ebx")
    if n >= 7:
        f7a: "U32" = None
        __asm__("cpuid" : "=a"(f7a), "=b"(f7b), "=c"(f7c) : "a"(7), "c"(0) : "edx")
    # #endif
    if True:  # scoped block (python does not have those, so here is an if)
        cpuid: "ZSTD_cpuid_t" = None
        cpuid.f1c = f1c
        cpuid.f1d = f1d
        cpuid.f7b = f7b
        cpuid.f7c = f7c
        return cpuid

X = lambda name, r, bit: None
MEM_STATIC int ZSTD_cpuid_##name(ZSTD_cpuid_t const cpuid) { \
return ((cpuid.r) & (1 << bit)) != 0; \

# cpuid(1): Processor Info and Feature Bits.
C = lambda name, bit: X(name, f1c, bit)
def C(sse3):
    def C(pclmuldq):
        def C(dtes64):
            def C(monitor):
                def C(dscpl):
                    def C(vmx):
                        def C(smx):
                            def C(eist):
                                def C(tm2):
                                    def C(ssse3):
                                        def C(cnxtid):
                                            def C(fma):
                                                def C(cx16):
                                                    def C(xtpr):
                                                        def C(pdcm):
                                                            def C(pcid):
                                                                def C(dca):
                                                                    def C(sse41):
                                                                        def C(sse42):
                                                                            def C(x2apic):
                                                                                def C(movbe):
                                                                                    def C(popcnt):
                                                                                        def C(tscdeadline):
                                                                                            def C(aes):
                                                                                                def C(xsave):
                                                                                                    def C(osxsave):
                                                                                                        def C(avx):
                                                                                                            def C(f16c):
                                                                                                                def C(rdrand):
                                                                                                                    # #undef C
                                                                                                                    D = lambda name, bit: X(name, f1d, bit)
                                                                                                                    def D(fpu):
                                                                                                                        def D(vme):
                                                                                                                            def D(de):
                                                                                                                                def D(pse):
                                                                                                                                    def D(tsc):
                                                                                                                                        def D(msr):
                                                                                                                                            def D(pae):
                                                                                                                                                def D(mce):
                                                                                                                                                    def D(cx8):
                                                                                                                                                        def D(apic):
                                                                                                                                                            def D(sep):
                                                                                                                                                                def D(mtrr):
                                                                                                                                                                    def D(pge):
                                                                                                                                                                        def D(mca):
                                                                                                                                                                            def D(cmov):
                                                                                                                                                                                def D(pat):
                                                                                                                                                                                    def D(pse36):
                                                                                                                                                                                        def D(psn):
                                                                                                                                                                                            def D(clfsh):
                                                                                                                                                                                                def D(ds):
                                                                                                                                                                                                    def D(acpi):
                                                                                                                                                                                                        def D(mmx):
                                                                                                                                                                                                            def D(fxsr):
                                                                                                                                                                                                                def D(sse):
                                                                                                                                                                                                                    def D(sse2):
                                                                                                                                                                                                                        def D(ss):
                                                                                                                                                                                                                            def D(htt):
                                                                                                                                                                                                                                def D(tm):
                                                                                                                                                                                                                                    def D(pbe):
                                                                                                                                                                                                                                        # #undef D

                                                                                                                                                                                                                                        # cpuid(7): Extended Features.
                                                                                                                                                                                                                                        B = lambda name, bit: X(name, f7b, bit)
                                                                                                                                                                                                                                        def B(bmi1):
                                                                                                                                                                                                                                            def B(hle):
                                                                                                                                                                                                                                                def B(avx2):
                                                                                                                                                                                                                                                    def B(smep):
                                                                                                                                                                                                                                                        def B(bmi2):
                                                                                                                                                                                                                                                            def B(erms):
                                                                                                                                                                                                                                                                def B(invpcid):
                                                                                                                                                                                                                                                                    def B(rtm):
                                                                                                                                                                                                                                                                        def B(mpx):
                                                                                                                                                                                                                                                                            def B(avx512f):
                                                                                                                                                                                                                                                                                def B(avx512dq):
                                                                                                                                                                                                                                                                                    def B(rdseed):
                                                                                                                                                                                                                                                                                        def B(adx):
                                                                                                                                                                                                                                                                                            def B(smap):
                                                                                                                                                                                                                                                                                                def B(avx512ifma):
                                                                                                                                                                                                                                                                                                    def B(pcommit):
                                                                                                                                                                                                                                                                                                        def B(clflushopt):
                                                                                                                                                                                                                                                                                                            def B(clwb):
                                                                                                                                                                                                                                                                                                                def B(avx512pf):
                                                                                                                                                                                                                                                                                                                    def B(avx512er):
                                                                                                                                                                                                                                                                                                                        def B(avx512cd):
                                                                                                                                                                                                                                                                                                                            def B(sha):
                                                                                                                                                                                                                                                                                                                                def B(avx512bw):
                                                                                                                                                                                                                                                                                                                                    def B(avx512vl):
                                                                                                                                                                                                                                                                                                                                        # #undef B
                                                                                                                                                                                                                                                                                                                                        C = lambda name, bit: X(name, f7c, bit)
                                                                                                                                                                                                                                                                                                                                        def C(prefetchwt1):
                                                                                                                                                                                                                                                                                                                                            def C(avx512vbmi):
                                                                                                                                                                                                                                                                                                                                                pass  # TODO(snake): port the rest of this
                                                                                                                                                                                                                                                                                                                                                # #undef C

                                                                                                                                                                                                                                                                                                                                                # #undef X

                                                                                                                                                                                                                                                                                                                                                # #endif /* ZSTD_COMMON_CPU_H */
