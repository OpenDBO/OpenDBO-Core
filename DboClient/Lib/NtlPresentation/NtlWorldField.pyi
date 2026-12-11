# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldField.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldField.h` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#
#  ntlworldfield.h
#
#  copyright (c) 2005 ntl Ltd.
#
#  author : woody1019
#
#  purpose : manage field
#
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


# pragma once: Python only imports a module once, so this is now a feature


from ntlworldcommon import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# definition : CNtlWorldField
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
class CNtlWorldField:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...
    def Init(self, Pos) -> None: ...
    def Free(self) -> None: ...

    # private:  (we are all consenting adults here)
    self.m_SPos: "RwV3d" = None
    self.m_TexAttr: "sCUR_FIELD_TEX_INFO" = None
    self.m_pProp: "sNTL_FIELD_PROP" = None

    # public:  (we are all consenting adults here)
    def GetSPos(self) -> "RwV3d":
        return m_SPos
    def GetTexAttr(self) -> "sCUR_FIELD_TEX_INFO":
        return m_TexAttr
    def GetProp(self) -> "sNTL_FIELD_PROP":
        return m_pProp
    def SetTexAttrDefault(self) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def CreateFieldInMemory(self, FieldIdx) -> "RwBool": ...
    def CreateFieldFromFile(self, FieldIdx) -> "RwBool": ...
    def DeleteFieldInMemory(self, FieldIdx) -> "RwBool": ...
    def DeleteFieldIntoFile(self, FieldIdx) -> "RwBool": ...

    #	static BYTE* Name

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# definition : CNtlWorldField
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
class CNtlWorldField:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...
    def Init(self, Pos) -> None: ...
    def Free(self) -> None: ...

    # private:  (we are all consenting adults here)
    self.m_SPos: "RwV3d" = None
    self.m_TexAttr: "sCUR_FIELD_TEX_INFO" = None
    self.m_pProp: "sNTL_FIELD_PROP" = None

    # public:  (we are all consenting adults here)
    def GetSPos(self) -> "RwV3d":
        return m_SPos
    def GetTexAttr(self) -> "sCUR_FIELD_TEX_INFO":
        return m_TexAttr
    def GetProp(self) -> "sNTL_FIELD_PROP":
        return m_pProp
    def SetTexAttrDefault(self) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def CreateFieldInMemory(self, FieldIdx) -> "RwBool": ...
    def CreateFieldFromFile(self, FieldIdx) -> "RwBool": ...
    def DeleteFieldInMemory(self, FieldIdx) -> "RwBool": ...
    def DeleteFieldIntoFile(self, FieldIdx) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
