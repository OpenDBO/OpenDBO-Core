# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlResourceHurricaneSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlResourceHurricaneSystem.cpp` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlResourceHurricaneSystem.cpp
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************
from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ..ntlresourcehurricanesystem import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

def __init__(self, strName):
    m_nSystemType = RESOURCE_SYSTEMTYPE_HURRICANE

    memset(m_EmitterStandard, 0, len(SNtlHurricaneEmitterStandard))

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

    fread(m_EmitterStandard, len(SNtlHurricaneEmitterStandard), 1, pFile)

    return True
