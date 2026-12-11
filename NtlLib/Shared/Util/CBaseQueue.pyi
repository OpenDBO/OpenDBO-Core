# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CBaseQueue.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/CBaseQueue.h` (139 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#////////////////////////////////////////////////////////////////////////////
#
# BaseQueue.h : Base Queue Class Header
#
#        Programmed by June C. Kim (cynis@hotmail.com)
#
#        Last Update 2003.6.20
#
#/////////////////////////////////////////////////////////////////////////////

# #ifndef _INCLUDED_BASE_QUEUE_H_  (preprocessor? i barely know her)
_INCLUDED_BASE_QUEUE_H_ = True

#////////////////
# Header Table //
#////////////////


#/////////////////////////////
# Type Pre-Definition Table //
#/////////////////////////////

CBaseQueue = object  # forward declaration (python: "what is a forward declaration")
LPBASEQUEUE = CBaseQueue
LPCBASEQUEUE = CBaseQueue


#/////////////////////////////
# Constant Definition Table //
#/////////////////////////////

BQ_SIZE_MIN = ( 4 )
BQ_RESIZING_FACTOR = ( 1 )

BQ_MODE_NOPUSH = ( 0x0000 )
BQ_MODE_POP_BEFORE_PUSH = ( 0x0001 )
BQ_MODE_RESIZE = ( 0x0002 )

BQ_STATE_READY = ( 0x0000 )
BQ_STATE_PUSH = ( 0x0001 )
BQ_STATE_POP = ( 0x0002 )
BQ_STATE_RESIZE = ( 0x0010 )
BQ_STATE_DISABLED = ( 0x8000 )


#/////////////////////////
# Type Definition Table //
#/////////////////////////

@dataclass  # was a struct
class QUEUEINFO:
    self.wType: "WORD" = None
    self.wSize: "WORD" = None
LPQUEUEINFO: "QUEUEINFO," = None


#////////////////////
# class CBaseQueue //
#////////////////////

class CBaseQueue:
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, dwMaxSize, wMode=BQ_MODE_RESIZE):
        Initialize()
        Create( dwMaxSize, wMode )

    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, dwMaxSize, wMode=BQ_MODE_RESIZE) -> "bool": ...
    def Destroy(self) -> None: ...

    def Push(self, lpQueueInfo, lpvData) -> "bool": ...
    def Pop(self, lpQueueInfo, lpvData) -> "bool": ...

    def PushFast(self, lpQueueInfo, lpvData) -> "bool": ...
    def PopFast(self, lpQueueInfo, lpvData) -> "bool": ...

    def Refresh(self) -> "bool": ...

    def GetSize(self) -> "DWORD":
        return m_dwSize

    def SetMaxSize(self, dwNewMaxSize) -> "bool": ...
    def GetMaxSize(self) -> "DWORD":
        return m_dwMaxSize

    def SetMode(self, wNewMode) -> "bool": ...
    def GetMode(self) -> "WORD":
        return m_wMode

    def SetLastError(self, dwErrorCode) -> None:
        m_dwErrorCode = dwErrorCode
    def GetLastError(self) -> "DWORD":
        return m_dwErrorCode

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...
    def DestroyBuffer(self) -> None: ...

    def AutoResize(self) -> "bool": ...

    # protected:  (we are all consenting adults here)

    self.m_wState: "WORD" = None  # Queue State
    self.m_wMode: "WORD" = None  # Queue Mode

    self.m_dwMaxSize: "DWORD" = None  # Maximum Queue Buffer Size
    self.m_dwSize: "DWORD" = None  # Valid Queue Size

    self.m_dwHead: "DWORD" = None  # Push Position
    self.m_dwTail: "DWORD" = None  # Pop Position

    self.m_lpInfoQueueBuffer: "LPQUEUEINFO" = None  # Information Queue Buffer
    self.m_lpDataQueueBuffer: "LPBYTE" = None  # Data Queue Buffer

    self.m_dwErrorCode: "DWORD" = None

    # public:  (we are all consenting adults here)

    self.SIZE_MIN: "DWORD" = None  # Minimum Queue Buffer Size for Downsizing Buffer
    self.RESIZING_FACTOR: "DWORD" = None  # Resizing Queue Buffer Factor

    self.MODE_RESIZE: "WORD" = None  # Auto Resize Mode
    self.MODE_POP_BEFORE_PUSH: "WORD" = None  # Pop Head And Push Tail Mode
    self.MODE_NOP: "WORD" = None  # No Operation Mode

    self.STATE_READY: "WORD" = None  # Ready for Operation State
    self.STATE_PUSH: "WORD" = None  # Push Operation State
    self.STATE_POP: "WORD" = None  # Pop Operation State
    self.STATE_RESIZE: "WORD" = None  # Resize Operation State
    self.STATE_DISABLED: "WORD" = None  # Disabled State

# #endif _INCLUDED_BASE_QUEUE_H_

#////////////////////////////////////////////////////////////////////////////
#
# End of File : BaseQueue.h
#
#////////////////////////////////////////////////////////////////////////////
