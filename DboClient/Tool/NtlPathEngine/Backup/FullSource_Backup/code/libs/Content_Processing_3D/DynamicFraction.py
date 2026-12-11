# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/DynamicFraction.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/DynamicFraction.cpp` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2000-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from DynamicFraction import *  # noqa: F403 (it is fine)

def __init__(self, value):
    numerator(value),
denominator((not numerator.isZero()))

float
def asFloat(self):
    if isZero():
        return 0.
    return numerator.asFloat() / denominator.asFloat()

def __operator__2b__(di1, di2) -> "cDynamicFraction":
    result = di1
    return result+=di2
def __operator__2d__(di1, di2) -> "cDynamicFraction":
    result = di1
    return result-=di2
def __operator__2a__(di1, di2) -> "cDynamicFraction":
    result = di1
    return result*=di2
def __operator__2f__(di1, di2) -> "cDynamicFraction":
    result = di1
    return result/=di2

def dividebyhcf(self) -> None:
    assertD(not isZero())
    remainderflag: "int" = None
    if denominator.isIdentity() or numerator.isIdentity():
        return
    #.. optimise - obtain quotients directly from hcf algorithm
    hcf = highestcommonfactor(numerator,denominator)
    if hcf.isIdentity():
        return
    # #ifdef ASSERTIONS_ON  (preprocessor? i barely know her)
    #.. useful for debugging
    #.. slows down debug verion
    beforedivide: "cDynamicInteger" = None
    beforedivide=numerator
    # #endif
    #.. optimise - drop out early from division as it is known there will be no remainder?
    remainderflag=numerator.divideBy(hcf)
    assertD(remainderflag==0)
    # #ifdef ASSERTIONS_ON
    #.. useful for debugging
    #.. slows down debug verion
    beforedivide=denominator
    # #endif
    remainderflag=denominator.divideBy(hcf)
    assertD(remainderflag==0)
