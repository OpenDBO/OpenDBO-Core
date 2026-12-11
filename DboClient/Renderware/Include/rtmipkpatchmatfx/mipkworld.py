# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtmipkpatchmatfx/mipkworld.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtmipkpatchmatfx/mipkworld.c` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Mipmap K World Generic Extension.

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from mipkcalc import *  # noqa: F403 (it is fine)

RpWorldSector *
def MipKSumKValuesForSector(sector, pData):
    kInfo: "MipKInfo" = None

    RWFUNCTION(RWSTRING("MipKSumKValuesForSector"))
    RWASSERT(None != sector)

    kInfo = pData
    RWASSERT(None != kInfo)

    kInfo.process = MipKProcessMaterial

    MipKSumKValuesForSectorProcess(sector, pData)

    RWRETURN(sector)

RwBool
def MipKProcessMaterial(material, texture):
    process: "RwBool" = None

    RWFUNCTION(RWSTRING("MipKProcessMaterial"))

    process = (RpMaterialGetTexture(material) == texture)

    RWRETURN(process)
