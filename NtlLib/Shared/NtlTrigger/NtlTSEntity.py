# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSEntity.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSEntity.cpp` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSEntity import *  # noqa: F403 (it is fine)
from NtlTSRecv import *  # noqa: F403 (it is fine)


#
# Entity


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_pParent( 0 )

def GetParent(self) -> "CNtlTSEntity":
    return m_pParent

def SetParent(self, pParent) -> "CNtlTSEntity":
    pOld = m_pParent
    m_pParent = pParent
    return pOld

def GetRoot(self) -> "CNtlTSEntity":
    if m_pParent:
        return m_pParent.GetRoot()

    return self

def SearchSelf(self, pTSRecv, pParam) -> "NTL_TSRESULT":
    if pTSRecv:
        return pTSRecv.Search( self, pParam )
    return NTL_TSRESULT_TYPE_ERROR

def RunSelf(self, pTSRecv, pParam) -> "NTL_TSRESULT":
    if pTSRecv:
        return pTSRecv.Run( self, pParam )
    return NTL_TSRESULT_TYPE_ERROR

def MakeAllObjectList(self, defObjList) -> None:
    defObjList.push_back( self )
