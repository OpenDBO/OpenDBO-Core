# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlProfiler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlProfiler.h` (229 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlProfiler.h
#
#	Begin		:	2006-07-11
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature


# profile 설정시
__NTL_FUNCTION_PROFILE__ = True


# #ifdef __NTL_FUNCTION_PROFILE__  (preprocessor? i barely know her)


#////////////////////////////////////////////////////////////////////////
#	ProflieNode
#////////////////////////////////////////////////////////////////////////
class CNtlProfileNode:
    # public:  (we are all consenting adults here)

    def __init__(self, lpszNodeName, pParent): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Destroy(self) -> None: ...

    def Reset(self) -> None: ...

    def Call(self) -> None: ...

    def Return(self) -> "bool": ...


    # public:  (we are all consenting adults here)

    def GetParent(self) -> "CNtlProfileNode":
        return m_pParent

    def GetChild(self) -> "CNtlProfileNode":
        return m_pChild

    def GetSibling(self) -> "CNtlProfileNode":
        return m_pSibling

    def GetName(self) -> "char":
        return m_lpszNodeName

    def GetTotalCall(self) -> "DWORD":
        return m_dwTotalCalls

    def GetTotalTime(self) -> "float":
        return m_fTotalTime

    def GetSubNode(self, lpszNodeName) -> "CNtlProfileNode": ...


    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...


    # protected:  (we are all consenting adults here)

    self.m_lpszNodeName: "char" = None

    self.m_dwTotalCalls: "DWORD" = None

    self.m_fTotalTime: "float" = None

    self.m_dwRecursionCounter: "DWORD" = None

    self.m_startTime: "__int64" = None


    self.m_pParent: "CNtlProfileNode" = None

    self.m_pChild: "CNtlProfileNode" = None

    self.m_pSibling: "CNtlProfileNode" = None


#////////////////////////////////////////////////////////////////////////
#
#////////////////////////////////////////////////////////////////////////
class CNtlProfileIterator:
    # friend class CNtlProfiler  (python has no friends)

    # protected:  (we are all consenting adults here)

    def __init__(self, start): ...

    # public:  (we are all consenting adults here)

    def First(self) -> None: ...

    def Next(self) -> None: ...

    def IsDone(self) -> "bool": ...

    def EnterChild(self, index) -> None: ...

    def EnterParent(self) -> None: ...


    # public:  (we are all consenting adults here)

    def GetName(self) -> "char":
        return m_pCurChild.GetName()

    def GetTotalCall(self) -> "DWORD":
        return m_pCurChild.GetTotalCall()

    def GetTotalTime(self) -> "float":
        return m_pCurChild.GetTotalTime()


    def GetParentName(self) -> "char":
        return m_pCurParent.GetName()

    def GetParentTotalCall(self) -> "DWORD":
        return m_pCurParent.GetTotalCall()

    def GetParentTotalTime(self) -> "float":
        return m_pCurParent.GetTotalTime()


    # private:  (we are all consenting adults here)

    self.m_pCurParent: "CNtlProfileNode" = None

    self.m_pCurChild: "CNtlProfileNode" = None


#////////////////////////////////////////////////////////////////////////
#
#////////////////////////////////////////////////////////////////////////
class CNtlProfiler:
    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def OpenProfiler(self, lpszFileName) -> "int": ...

    def CloseProfiler(self) -> None: ...

    def Reset(self) -> None: ...

    def StartProfile(self, lpszNodeName) -> None: ...

    def StopProfile(self) -> None: ...

    def GetTimeSinceReset(self) -> "float": ...

    def GetIterator(self) -> "CNtlProfileIterator":
        return CNtlProfileIterator( m_root )

    def ReleaseIterator(self, iterator) -> None:
        del iterator


    # public:  (we are all consenting adults here)

    def GetInstance(self) -> "CNtlProfiler": ...


    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_root: "CNtlProfileNode" = None

    self.m_pCurNode: "CNtlProfileNode" = None

    self.m_resetTime: "__int64" = None

    self.m_file: "FILE" = None


#////////////////////////////////////////////////////////////////////////
#
#////////////////////////////////////////////////////////////////////////
class CNtlProfileHelper:
    # public:  (we are all consenting adults here)

    def __init__(self, lpszNodeName):
        CNtlProfiler.GetInstance().StartProfile( lpszNodeName )

    def __del__(self):
        CNtlProfiler.GetInstance().StopProfile()


# #endif // __NTL_FUNCTION_PROFILE__



# #ifdef __NTL_FUNCTION_PROFILE__

NTL_PROFILE = CNtlProfileHelper __profile_helper__(__FUNCTION__)

# #else

NTL_PROFILE = True

# #endif
