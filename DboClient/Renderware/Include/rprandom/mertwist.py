# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rprandom/mertwist.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rprandom/mertwist.c` (199 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Random number generation

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rprandom import *  # noqa: F403 (it is fine)

#
# This is the ``Mersenne Twister'' random number generator MT19937, which
# generates pseudorandom integers uniformly distributed in 0..(2^32 - 1)
# starting from any odd seed in 0..(2^32 - 1).  This version is a recode
#
# According to the URL <http://www.math.keio.ac.jp/~matumoto/emt.html>
# (and paraphrasing a bit in places), the Mersenne Twister is ``designed
# with consideration of the flaws of various existing generators,'' has
# a period of 2^19937 - 1, gives a sequence that is 623-dimensionally
# equidistributed, and ``has passed many stringent tests, including the
# die-hard test of G. Marsaglia and the load test of P. Hellekalek and
# S. Wegenkittl.''  It is efficient in memory usage (typically using 2506
# to 5012 bytes of static data, depending on data type sizes, and the code
# is quite short as well).  It generates random numbers in batches of 624
# at a time, so the caching and pipelining of modern systems is exploited.
# It is also divide- and mod- free.

# length of state vector
N = (624)
# a period parameter
M = (397)
# a magic constant
K = (0x9908B0DF)
# mask all but highest bit of u
hiBit = lambda u: ((u) & 0x80000000)
# mask all but lowest bit of u
loBit = lambda u: ((u) & 0x00000001)
# mask     the highest bit of u
loBits = lambda u: ((u) & 0x7FFFFFFF)
# move hi bit of u to hi bit of v
mixBits = lambda u, v: (hiBit(u)|loBits(v))

# state vector + 1 extra to not violate ANSI C
state = [None] * N + 1  # was RwUInt32[N + 1]

# next random value is computed from here
next: "RwUInt32" = None

# can *next++ this many times before reloading
left = -1

seedMTMacro = lambda seed: None
MACRO_START \
{ \
x = (seed | 1) & 0xFFFFFFFF; \
s = state
\
j = N
\
\
# \
# We initialize state[0..(N-1)] via the generator                  \
# \
# x_new = (69069 * x_old) mod 2^32                               \
# \
# from Line 15 of Table 1, p. 106, Sec. 3.3.4 of Knuth's           \
# _The Art of Computer Programming_, Volume 2, 3rd ed.             \
\
\
while True:  # was: for(left = 0, *s++ = x; --j; *s++ = x & 0xFFFFFFFFU)  TODO(snake): figure out what this loop does
    \
{ \
x *= 69069
\
\
\
MACRO_STOP

reloadMTMacro = lambda result: None
MACRO_START \
{ \
p0 = state
\
p2 = state + 2
\
pM = state + M
\
register RwUInt32 s0
\
register RwUInt32 s1
\
register RwInt32 j
\
\
if left < -1:
    \
seedMTMacro(4357); \
\
left = N - 1
\
next = state + 1
\
\
while True:  # was: for(s0 = state[0], s1 = state[1], j = N - M + 1;                   \ --j;                                                           \ s0 = s1, s1 = *p2++)  TODO(snake): figure out what this loop does
    \
{ \
*p0 += 1 = \
*pM += 1 ^ (mixBits(s0, s1) >> 1) ^ (loBit(s1) ? K : 0); \
\
\
while True:  # was: for(pM = state, j = M; --j; s0 = s1, s1 = *p2++)  TODO(snake): figure out what this loop does
    \
{ \
*p0 += 1 = \
*pM += 1 ^ (mixBits(s0, s1) >> 1) ^ (loBit(s1) ? K : 0); \
\
\
s1 = state[0]
\
*p0 = *pM ^ (mixBits(s0, s1) >> 1) ^ (loBit(s1) ? K : 0); \
s1 ^= (s1 >> 11); \
s1 ^= (s1 << 7) & 0x9D2C5680; \
s1 ^= (s1 << 15) & 0xEFC60000; \
\
result = (s1 ^ (s1 >> 18)); \
\
MACRO_STOP

randomMTMacro = lambda result, _left: None
MACRO_START \
{ \
if _left -= 1 < 0:
    \
{ \
reloadMTMacro(result); \
\
else:
    \
{ \
result = *next += 1
\
result ^= (result >> 11); \
result ^= (result << 7) & 0x9D2C5680; \
result ^= (result << 15) & 0xEFC60000; \
result = (result ^ (result >> 18)); \
\
\
MACRO_STOP

#
# \ingroup rprandom
# \ref RpRandomSeedMT is used to initialize the Mersenne Twister
# random number generator  using the specified seed value.
#
# Note that this function does not return the old seed.  Therefore, if it
# is required to reproduce a sequence of random numbers, the seed must be
# set with a user-defined value before any numbers are generated.  The seed
# can then be used again to generate the same numbers.
#
# The random number plugin must be attached before using this function.
#
# \param seed  The seed value for random number generation.
#
# \see RpRandomMT
void
def RpRandomSeedMT(seed):
    RWAPIFUNCTION(RWSTRING("RpRandomSeedMT"))

    seedMTMacro(seed)

    RWRETURNVOID()

#
# \ingroup rprandom
# \ref RpRandomMT is used to generate ``Mersenne Twister'' (MT19937)
# random numbers.
# The Mersenne Twister generator produces pseudorandom integers
# uniformly distributed in 0..(2^32 - 1) starting from
# any odd seed in 0..(2^32 - 1).
#
# According to the URL <http://www.math.keio.ac.jp/~matumoto/emt.html>
# (and paraphrasing a bit in places), the Mersenne Twister is ``designed
# with consideration of the flaws of various existing generators,'' has
# a period of 2^19937 - 1, gives a sequence that is 623-dimensionally
# equidistributed, and ``has passed many stringent tests, including the
# die-hard test of G. Marsaglia and the load test of P. Hellekalek and
# S. Wegenkittl.''  It is efficient in memory usage (typically using 2506
# to 5012 bytes of static data, depending on data type sizes, and the code
# is quite short as well).  It generates random numbers in batches of 624
# at a time, so the caching and pipelining of modern systems is exploited.
# It is also divide- and mod- free.
#
# The random number plugin must be attached before using this function.
#
# \return a RwUInt32 value containing a pseudo-random number
#
# \see RpRandomSeedMT
RwUInt32
def RpRandomMT():
    result: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpRandomMT"))

    randomMTMacro(result, left)

    RWRETURN(result)
