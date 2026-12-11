# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlResourceLightningSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlResourceLightningSystem.cpp` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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
from ..ntlresourcelightningsystem import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

def __init__(self, strName):
    m_nSystemType = RESOURCE_SYSTEMTYPE_LIGHTNING

    memset(m_EmitterStandard, 0, len(SNtlLightningEmitterStandard))

    # 사용하지 않는 Rotate값을 EndPoint 값으로 사용한다.
    m_vRotate.x = m_vRotate.y = 0.0
    m_vRotate.z = 5.0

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

    fread(m_EmitterStandard, len(SNtlLightningEmitterStandard), 1, pFile)

    return True
