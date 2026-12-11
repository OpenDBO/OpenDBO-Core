# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtmipkmatfx/mipkworldmatfx.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtmipkmatfx/mipkworldmatfx.c` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Mipmap K World MatFX Extension.

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rpmatfx import *  # noqa: F403 (it is fine)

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

    kInfo.process = MipKProcessMaterialFX

    MipKSumKValuesForSectorProcess(sector, pData)

    RWRETURN(sector)

RwBool
def MipKProcessMaterialFX(material, texture):
    effect: "RpMatFXMaterialFlags" = None

    process: "RwBool" = None

    RWFUNCTION(RWSTRING("MipKProcessMaterialFX"))

    effect = RpMatFXMaterialGetEffects(material)

    process = (RpMaterialGetTexture(material) == texture)

    match effect:
        case rpMATFXEFFECTBUMPMAP:
            process |=
        ( RpMatFXMaterialGetBumpMapBumpedTexture(material) == texture )
        break
        case rpMATFXEFFECTENVMAP:
            process |=
        ( RpMatFXMaterialGetEnvMapTexture(material) == texture )
        break
        case rpMATFXEFFECTBUMPENVMAP:
            process |=
        ( RpMatFXMaterialGetBumpMapBumpedTexture(material) == texture )
        process |=
        ( RpMatFXMaterialGetEnvMapTexture(material) == texture )
        break
        case rpMATFXEFFECTDUAL:
            process |=
        ( RpMatFXMaterialGetDualTexture(material) == texture )
        break
        case rpMATFXEFFECTNULL:
            case _:
                break

    RWRETURN(process)
