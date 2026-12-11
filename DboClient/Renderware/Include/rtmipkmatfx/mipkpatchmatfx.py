# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtmipkmatfx/mipkpatchmatfx.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtmipkmatfx/mipkpatchmatfx.c` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Mipmap K Patch MatFX Extension.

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

    kInfo.process = MipKProcessMaterialFX

    patchMesh = RpPatchAtomicGetPatchMesh(atomic)
    if None != patchMesh:
        MipKSumKValuesForPatchProcess(atomic, pData)
    else:
        MipKSumKValuesForAtomicProcess(atomic, pData)

    RWRETURN(atomic)
