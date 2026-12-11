# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlResourceImVertexSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlResourceImVertexSystem.cpp` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlResourceImVertexSystem.cpp
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************
from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ..ntlresourceImVertexsystem import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

def __init__(self, strName):
    m_nSystemType = RESOURCE_SYSTEMTYPE_NONE

    memset(m_EmitterPrtSize, 0, len(SNtlPrtStdEmitterPrtSize))
    memset(m_EmitterPrtCol, 0, len(RpPrtStdEmitterPrtColor))
    m_EmitterPrtCol.prtStartCol.red = m_EmitterPrtCol.prtStartCol.green = m_EmitterPrtCol.prtStartCol.blue = m_EmitterPrtCol.prtStartCol.alpha = 255
    m_EmitterPrtCol.prtEndCol = m_EmitterPrtCol.prtStartCol

    memset(m_EmitterPrtMultiCol, 0, len(RpPrtAdvPrtMultiColorEmitter))
    memset(m_EmitterPrtMultiSize, 0, len(SNtlAdvMultiSizeEmitter))

def __del__(self):
    Destroy()


#------------------------------------------------------------------
#	FuncName	: Destroy
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Destroy(self) -> None:
    NTL_ARRAY_DELETE(m_EmitterPrtMultiCol.list)
    NTL_ARRAY_DELETE(m_EmitterPrtMultiSize.list)

#------------------------------------------------------------------
#	FuncName	: Load
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Load(self, pFile) -> "RwBool":
    CNtlResourceComponentSystem.Load(pFile)

    CNtlResourceComponentSystem.Load(pFile, m_strTextureName)


    if IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        fread(m_EmitterPrtCol, len(RpPrtStdEmitterPrtColor), 1, pFile)

    if IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        fread(m_EmitterPrtSize, len(SNtlPrtStdEmitterPrtSize), 1, pFile)

    if IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        fread(m_EmitterPrtMultiCol.numCol, len(RwUInt32), 1, pFile)
        if m_EmitterPrtMultiCol.numCol > 0:
            m_EmitterPrtMultiCol.list = NTL_NEW RpPrtAdvEmtPrtColorItem[m_EmitterPrtMultiCol.numCol]
            NTL_ASSERTE(m_EmitterPrtMultiCol.list)
            fread(m_EmitterPrtMultiCol.list, len(RpPrtAdvEmtPrtColorItem), m_EmitterPrtMultiCol.numCol, pFile)
    if IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        fread(m_EmitterPrtMultiSize.numSize, len(RwUInt32), 1, pFile)
        if m_EmitterPrtMultiSize.numSize > 0:
            m_EmitterPrtMultiSize.list = NTL_NEW SNtlAdvEmtPrtSizeItem[m_EmitterPrtMultiSize.numSize]
            NTL_ASSERTE(m_EmitterPrtMultiSize.list)
            fread(m_EmitterPrtMultiSize.list, len(SNtlAdvEmtPrtSizeItem), m_EmitterPrtMultiSize.numSize, pFile)

    # Finish Action
    if IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTFINISH):
        fread(m_EmitterPrtFinish, len(SNtlPrtStdEmitterPrtFinish), 1, pFile)

    return True
