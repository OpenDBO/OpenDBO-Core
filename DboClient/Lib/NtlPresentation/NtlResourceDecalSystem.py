# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlResourceDecalSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlResourceDecalSystem.cpp` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlResourceDecalSystem import *  # noqa: F403 (it is fine)
from NtlResourceEffect import *  # noqa: F403 (it is fine)

def __init__(self, strName):
    m_nSystemType = RESOURCE_SYSTEMTYPE_DECAL

    ZeroMemory(m_EmitterPrtRotate, len(RpPrtStdEmitterPrt2DRotate))

def __del__(self):
    Destroy()


#------------------------------------------------------------------
#	FuncName	: Destroy
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Destroy(self) -> None:
    CNtlResourceImVertexSystem.Destroy()

#------------------------------------------------------------------
#	FuncName	: Load
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Load(self, pFile) -> "RwBool":
    CNtlResourceImVertexSystem.Load(pFile)

    # YOffset 추가 (버전 8)
    if CNtlResourceEffect.m_nVersion > 0x00000007:
        fread(m_EmitterStandard, len(SNtlDecalEmitterStandard), 1, pFile)
    else:
        fread(m_EmitterStandard, len(SNtlDecalEmitterStandard_Old), 1, pFile)
        m_EmitterStandard.fYOffset = 0.02

    fread(m_EmitterPrtRotate, len(RpPrtStdEmitterPrt2DRotate), 1, pFile)
    fread(m_EmitterUVAnim, len(SNtlPrtStdEmitterPrtUVAnim), 1, pFile)

    return True
