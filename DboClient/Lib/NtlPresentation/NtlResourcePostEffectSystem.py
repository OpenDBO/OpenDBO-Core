# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlResourcePostEffectSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlResourcePostEffectSystem.cpp` (83 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlResourceLightningSystem.cpp
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlResourcePostEffectSystem import *  # noqa: F403 (it is fine)

def __init__(self, strName):
    m_nSystemType = RESOURCE_SYSTEMTYPE_POST_EFFECT

    ZeroMemory(m_EmitterPrtCol, len(RpPrtStdEmitterPrtColor))
    ZeroMemory(m_EmitterPrtMultiCol, len(RpPrtAdvPrtMultiColorEmitter))

def __del__(self):
    Destroy()


#------------------------------------------------------------------
#	FuncName	: Destroy
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Destroy(self) -> None:
    # Multi Color Delete
    if IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        if m_EmitterPrtMultiCol.numCol > 0:
            NTL_ARRAY_DELETE(m_EmitterPrtMultiCol.list)

    CNtlResourceComponentSystem.Destroy()

#------------------------------------------------------------------
#	FuncName	: Load
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Load(self, pFile) -> "RwBool":
    CNtlResourceComponentSystem.Load(pFile)
    CNtlResourceComponentSystem.Load(pFile, m_strTextureName)

    fread(m_EmitterStandard, len(SNtlPostEffectEmitterStandard), 1, pFile)

    # Color
    if IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        fread(m_EmitterPrtCol, len(RpPrtStdEmitterPrtColor), 1, pFile)

    # Multi Color
    if IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        fread(m_EmitterPrtMultiCol.offsetTime, len(RwUInt32), 1, pFile)
        fread(m_EmitterPrtMultiCol.offsetStartCol, len(RwUInt32), 1, pFile)
        fread(m_EmitterPrtMultiCol.offsetDeltaCol, len(RwUInt32), 1, pFile)
        fread(m_EmitterPrtMultiCol.numCol, len(RwUInt32), 1, pFile)
        if m_EmitterPrtMultiCol.numCol > 0:
            m_EmitterPrtMultiCol.list = NTL_NEW RpPrtAdvEmtPrtColorItem[m_EmitterPrtMultiCol.numCol]
            fread(m_EmitterPrtMultiCol.list, len(RpPrtAdvEmtPrtColorItem), m_EmitterPrtMultiCol.numCol, pFile)

    return True
