# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/HintCommon.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/HintCommon.cpp` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from HintCommon import *  # noqa: F403 (it is fine)

#/////////////////////////////////////////////////////////////////////////////
# Class : CHint
#/////////////////////////////////////////////////////////////////////////////

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_uiHintType( eHINT_TYPE_INVALID )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetType(self) -> "CHint.eHintType":
    return m_uiHintType

def SetType(self, uiHintType) -> "VOID":
    m_uiHintType = uiHintType

#/////////////////////////////////////////////////////////////////////////////
# Class : CHelpHint
#/////////////////////////////////////////////////////////////////////////////

def __init__(self, uiEventType, uiTableIndex, byType=CHint.eHINT_TYPE_HELP */):
    super().__init__()  # was a C++ initializer list: m_uiEventType(uiEventType)
    def m_uiTableIndex(uiTableIndex) -> ",":
        CHint.m_uiHintType = byType

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetEventType(self) -> "RwUInt32":
    return m_uiEventType

def GetTableIndex(self) -> "RwUInt32":
    return m_uiTableIndex

#/////////////////////////////////////////////////////////////////////////////
# Class : CStringHint
#/////////////////////////////////////////////////////////////////////////////

def __init__(self, pwcTitle, pwcBuffer, bImmediate=False */, fLifeTime=0.0 */, byType=CHint.eHINT_TYPE_STRING*/):
    super().__init__()  # was a C++ initializer list: m_bImmediate(bImmediate)
    def m_fLifeTime(fLifeTime) -> ",":
        CHint.m_uiHintType = byType
        wcscpy_s( m_awcTitle, MAX_HINT_STRING_TITLE_LEN, pwcTitle )
        wcscpy_s( m_awcBuffer, MAX_HINT_STRING_BUFFER_LEN, pwcBuffer )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetTitle(self) -> "WCHAR":
    return m_awcTitle

def GetBuffer(self) -> "WCHAR":
    return m_awcBuffer

def GetImmdiate(self) -> "RwBool":
    return m_bImmediate

def GetLifeTime(self) -> "RwReal":
    return m_fLifeTime
