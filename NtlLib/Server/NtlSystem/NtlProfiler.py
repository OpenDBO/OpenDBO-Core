# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlProfiler.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlProfiler.cpp` (415 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlProfiler.cpp
#
#	Begin		:	2006-07-10
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from NtlError import *  # noqa: F403 (it is fine)

from NtlProfiler import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetProfileTickCount(pCounter) -> None:
    QueryPerformanceCounter( pCounter )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetProfileTickRate() -> "float":
    fFrequency = -1.0

    if -1.0 == fFrequency:
        frequence = 0
        QueryPerformanceFrequency ( (LARGE_INTEGER *) frequence )
        fFrequency = frequence

    return fFrequency


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, lpszNodeName, pParent):
    super().__init__()  # was a C++ initializer list: 
        pass  # TODO(snake): port the rest of this
    m_lpszNodeName( lpszNodeName ),
m_pParent( pParent )
    Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    m_dwTotalCalls = 0

    m_fTotalTime = 0.0

    m_startTime = 0

    m_dwRecursionCounter = 0

    m_pChild = None

    m_pSibling = None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    if m_pSibling:
        SAFE_DELETE( m_pSibling )

    if m_pChild:
        SAFE_DELETE( m_pChild )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Reset(self) -> None:
    m_dwTotalCalls = 0
    m_fTotalTime = 0.0

    if m_pChild:
        m_pChild.Reset()

    if m_pSibling:
        m_pSibling.Reset()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Call(self) -> None:
    m_dwTotalCalls += 1

    if m_dwRecursionCounter += 1 == 0:
        GetProfileTickCount( m_startTime )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	: Recursive가 아니면 true
#-----------------------------------------------------------------------------------
def Return(self) -> "bool":
    if m_dwRecursionCounter -= 1 == 0 and m_dwTotalCalls != 0:
        time: "__int64" = None

        GetProfileTickCount( time )
        time -= m_startTime

        m_fTotalTime += time / GetProfileTickRate()

    return ( m_dwRecursionCounter == 0 )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetSubNode(self, lpszNodeName) -> "CNtlProfileNode":
    # Find SubNode
    pChild = m_pChild
    while pChild:
        if pChild.GetName() == lpszNodeName:
            return pChild

        pChild = pChild.m_pSibling


    # Create New Node
    pNewNode = CNtlProfileNode( lpszNodeName, self )
    if None == pNewNode:
        NTL_ASSERT( 0 )
        return None

    pNewNode.m_pSibling = pChild
    pChild = pNewNode

    return pNewNode


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, start):
    m_pCurParent = start
    m_pCurChild = m_pCurParent.GetChild()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def First(self) -> None:
    m_pCurChild = m_pCurParent.GetChild()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Next(self) -> None:
    m_pCurChild = m_pCurChild.GetSibling()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def IsDone(self) -> "bool":
    return m_pCurChild == None


#-----------------------------------------------------------------------------------
#		Purpose	: Make the given child the new parent
#		Return	:
#-----------------------------------------------------------------------------------
def EnterChild(self, index) -> None:
    m_pCurChild = m_pCurParent.GetChild()

    while (m_pCurChild != None) and (index != 0):
        index -= 1
        m_pCurChild = m_pCurChild.GetSibling()

    if m_pCurChild != None:
        m_pCurParent = m_pCurChild
        m_pCurChild = m_pCurParent.GetChild()


#-----------------------------------------------------------------------------------
#		Purpose	: Make the current parent's parent the new parent
#		Return	:
#-----------------------------------------------------------------------------------
def EnterParent(self) -> None:
    if m_pCurParent.GetParent() != None:
        m_pCurParent = m_pCurParent.GetParent()

    m_pCurChild = m_pCurParent.GetChild()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    super().__init__()  # was a C++ initializer list: 
        pass  # TODO(snake): port the rest of this
    m_root( "Root", None )
    Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    CloseProfiler()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetInstance(self) -> "CNtlProfiler":
    s_profiler: "CNtlProfiler" = None

    return &s_profiler


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    m_file = None

    m_pCurNode = m_root


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OpenProfiler(self, lpszFileName) -> "int":
    if m_file:
        return NTL_ERR_SYS_PROFILE_INITIALIZE_FAIL

    rc = fopen_s( m_file, lpszFileName, "w" )
    if NTL_SUCCESS != rc:
        return rc

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CloseProfiler(self) -> None:
    if m_file:
        fclose( m_file )

    Init()


#-----------------------------------------------------------------------------------
#		Purpose	: This resets everything except for the tree structure.  All of the timing data is reset
#		Return	:
#-----------------------------------------------------------------------------------
def Reset(self) -> None:
    m_root.Reset()

    GetProfileTickCount( m_resetTime )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetTimeSinceReset(self) -> "float":
    time: "__int64" = None

    GetProfileTickCount( time )
    time -= m_resetTime

    return time / GetProfileTickRate()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def StartProfile(self, lpszNodeName) -> None:
    if lpszNodeName != m_pCurNode.GetName():
        m_pCurNode = m_pCurNode.GetSubNode( lpszNodeName )

    m_pCurNode.Call()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def StopProfile(self) -> None:
    if m_pCurNode.Return():
        m_pCurNode = m_pCurNode.GetParent()
