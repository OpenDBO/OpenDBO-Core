# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtmipkmatfx/mipkpatch.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtmipkmatfx/mipkpatch.c` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Mipmap K Patch Extension.

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rppatch import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from mipkcalc import *  # noqa: F403 (it is fine)

RpAtomic *
def MipKSumKValuesForAtomic(atomic, pData):
    kInfo: "MipKInfo" = None

    patchMesh: "RpPatchMesh" = None

    RWFUNCTION(RWSTRING("MipKSumKValuesForAtomic"))
    RWASSERT(None != atomic)

    kInfo = pData
    RWASSERT(None != kInfo)

    kInfo.process = MipKProcessMaterial

    patchMesh = RpPatchAtomicGetPatchMesh(atomic)
    if None != patchMesh:
        MipKSumKValuesForPatchProcess(atomic, pData)
    else:
        MipKSumKValuesForAtomicProcess(atomic, pData)

    RWRETURN(atomic)
