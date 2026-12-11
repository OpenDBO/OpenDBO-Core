# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtmipkmatfx/mipkmatfx.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtmipkmatfx/mipkmatfx.c` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Mipmap K MatFX Extension.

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

    kInfo.process = MipKProcessMaterialFX

    MipKSumKValuesForAtomicProcess(atomic, pData)

    RWRETURN(atomic)
