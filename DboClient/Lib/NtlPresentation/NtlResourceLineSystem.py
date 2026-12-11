# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlResourceLineSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlResourceLineSystem.cpp` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlResourceEffect import *  # noqa: F403 (it is fine)
from NtlResourceLineSystem import *  # noqa: F403 (it is fine)

def __init__(self, strName):
    super().__init__()  # was a C++ initializer list: CNtlResourceImVertexSystem(strName)
    m_nSystemType = RESOURCE_SYSTEMTYPE_LINE


def __del__(self):
    Destroy()

def Destroy(self) -> None:
    if CNtlResourceEffect.m_nVersion > 0x00000003:
        NTL_ARRAY_DELETE(m_EmitterPrtMultiRotate.list)

    CNtlResourceImVertexSystem.Destroy()

def Load(self, pFile) -> "RwBool":
    CNtlResourceImVertexSystem.Load(pFile)

    fread(m_EmitterStandard, len(SNtlLineEmitterStandard), 1, pFile)

    #  // Converting
    if CNtlResourceEffect.m_nVersion == 0x00000003:
        fread(m_EmitterSphere, len(SNtlPrtStdEmitterPrtSphere), 1, pFile)
        fread(m_EmitterPrtRotate, len(SNtlPrtStdEmitterPrtRotate), 1, pFile)
        fread(m_EmitterPrtMultiRotate.numRotate, len(RwUInt32), 1, pFile)
        # NOTE: SNtlAdvMultiRotateEmitter has a pointer member (SNtlAdvEmtPrtRotateItem* list)
        # which is 8 bytes on x64 vs 4 bytes on x86. Skip the x86 pointer field (4 bytes).
        __dummyRotate: "RwUInt32" = None
        fread(__dummyRotate, len(RwUInt32), 1, pFile)
        return True

    if IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGSPHERE):
        fread(m_EmitterSphere, len(SNtlPrtStdEmitterPrtSphere), 1, pFile)

    if IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        fread(m_EmitterPrtRotate, len(SNtlPrtStdEmitterPrtRotate), 1, pFile)

    if IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTIROTATE):
        fread(m_EmitterPrtMultiRotate.numRotate, len(RwUInt32), 1, pFile)
        if m_EmitterPrtMultiRotate.numRotate > 0:
            m_EmitterPrtMultiRotate.list = NTL_NEW SNtlAdvEmtPrtRotateItem[m_EmitterPrtMultiRotate.numRotate]
            NTL_ASSERTE(m_EmitterPrtMultiRotate.list)
            fread(m_EmitterPrtMultiRotate.list, len(SNtlAdvEmtPrtRotateItem), m_EmitterPrtMultiRotate.numRotate, pFile)

    return True
