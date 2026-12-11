# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtmipkpatchmatfx/mipkgeneric.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtmipkpatchmatfx/mipkgeneric.c` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Mipmap K Generic Extension.

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from mipkcalc import *  # noqa: F403 (it is fine)

RpAtomic *
def MipKSumKValuesForAtomic(atomic, pData):
    kInfo: "MipKInfo" = None

    RWFUNCTION(RWSTRING("MipKSumKValuesForAtomic"))
    RWASSERT(None != atomic)

    kInfo = pData
    RWASSERT(None != kInfo)

    kInfo.process = MipKProcessMaterial

    MipKSumKValuesForAtomicProcess(atomic, pData)

    RWRETURN(atomic)
