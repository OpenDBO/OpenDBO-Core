# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh2D/HighestCommonFactor.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh2D/HighestCommonFactor.cpp` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

#Note: Discovered by J. Stein in 1967. Another source says discovered by R. Silver and J. Tersian in 1962 and published by G. Stein in 1967.
#
#The algorithm uses the following observations.
#If u and v are both even, gcd(u,v) = 2 gcd(u/2, v/2).
#If u is even and v is odd, gcd(u,v) = gcd(u/2, v).
#Otherwise both are odd, and gcd(u,v) = gcd(|u-v|/2, v). (Euclid's algorithm with a division by 2 since the difference of two odd numbers is even.)
#
#Here is the algorithm. It is especially efficient for operations on binary representations.
#
#g = 1
#while u is even and v is even
# u = u/2 (right shift)
# v = v/2
# g = 2*g (left shift)
#now u or v (or both) are odd
#while u > 0
# if u is even, u = u/2
# else if v is even, v = v/2
# else
#  t = |u-v|/2
#  if u < v, then v = t else u = t
#return g*v
#
#Called Algorithm B in [Knuth98, vol. 2, Sect. 4.5.2].

from platform_common.Header import *  # noqa: F403 (it is fine)
from HighestCommonFactor import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)

tUnsigned32
def HighestCommonFactor(u, v):
    if u == 0:
        assertD(v != 0)
        return v
    if v == 0:
        assertD(u != 0)
        return u

    g = 1
    while (u & 1) == 0 and (v & 1) == 0:
        u /= 2
        v /= 2
        g *= 2

    while u > 0:
        if (u & 1) == 0:
            u = u/2
        elif (v & 1) == 0:
            v = v/2
        elif u < v:
            v -= u
            v /= 2
        else:
            u -= v
            u /= 2

    return v * g

tSigned32
def HighestCommonFactor(u, v):
    if u < 0:
        u = -u
    if v < 0:
        v = -v
    return tSigned32(HighestCommonFactor(tUnsigned32(u), tUnsigned32(v)))
