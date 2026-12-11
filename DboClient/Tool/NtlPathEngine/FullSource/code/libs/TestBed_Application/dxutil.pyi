# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Application/dxutil.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Application/dxutil.h` (180 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-----------------------------------------------------------------------------
# File: DXUtil.h
#
# Desc: Helper functions and typing shortcuts for DirectX programming.
#
# Copyright (c) Microsoft Corporation. All rights reserved
#-----------------------------------------------------------------------------
# #ifndef DXUTIL_H  (preprocessor? i barely know her)
DXUTIL_H = True


#-----------------------------------------------------------------------------
# Miscellaneous helper functions
#-----------------------------------------------------------------------------
SAFE_DELETE = lambda p: { if(p) { del (p); (p)=None; } }
SAFE_DELETE_ARRAY = lambda p: { if(p) { del (p); (p)=None; } }
SAFE_RELEASE = lambda p: { if(p) { (p).Release(); (p)=None; } }


# #ifndef UNDER_CE
#-----------------------------------------------------------------------------
# Name: DXUtil_GetDXSDKMediaPath() and DXUtil_FindMediaFile()
# Desc: Returns the DirectX SDK path, as stored in the system registry
#       during the SDK install.
#-----------------------------------------------------------------------------
def DXUtil_GetDXSDKMediaPathCch(strDest, cchDest) -> "HRESULT": ...
def DXUtil_GetDXSDKMediaPathCb(szDest, cbDest) -> "HRESULT": ...
def DXUtil_FindMediaFileCch(strDestPath, cchDest, strFilename) -> "HRESULT": ...
def DXUtil_FindMediaFileCb(szDestPath, cbDest, strFilename) -> "HRESULT": ...
# #endif // !UNDER_CE


#-----------------------------------------------------------------------------
# Name: DXUtil_Read*RegKey() and DXUtil_Write*RegKey()
# Desc: Helper functions to read/write a string registry key
#-----------------------------------------------------------------------------
def DXUtil_WriteStringRegKey(hKey, strRegName, strValue) -> "HRESULT": ...
def DXUtil_WriteIntRegKey(hKey, strRegName, dwValue) -> "HRESULT": ...
def DXUtil_WriteGuidRegKey(hKey, strRegName, guidValue) -> "HRESULT": ...
def DXUtil_WriteBoolRegKey(hKey, strRegName, bValue) -> "HRESULT": ...

def DXUtil_ReadStringRegKeyCch(hKey, strRegName, strDest, cchDest, strDefault) -> "HRESULT": ...
def DXUtil_ReadStringRegKeyCb(hKey, strRegName, strDest, cbDest, strDefault) -> "HRESULT": ...
def DXUtil_ReadIntRegKey(hKey, strRegName, pdwValue, dwDefault) -> "HRESULT": ...
def DXUtil_ReadGuidRegKey(hKey, strRegName, pGuidValue, guidDefault) -> "HRESULT": ...
def DXUtil_ReadBoolRegKey(hKey, strRegName, pbValue, bDefault) -> "HRESULT": ...


#-----------------------------------------------------------------------------
# Name: DXUtil_Timer()
# Desc: Performs timer opertations. Use the following commands:
#          TIMER_RESET           - to reset the timer
#          TIMER_START           - to start the timer
#          TIMER_STOP            - to stop (or pause) the timer
#          TIMER_ADVANCE         - to advance the timer by 0.1 seconds
#          TIMER_GETABSOLUTETIME - to get the absolute system time
#          TIMER_GETAPPTIME      - to get the current time
#          TIMER_GETELAPSEDTIME  - to get the time that elapsed between
#                                  TIMER_GETELAPSEDTIME calls
#-----------------------------------------------------------------------------
enum TIMER_COMMAND { TIMER_RESET, TIMER_START, TIMER_STOP, TIMER_ADVANCE,
TIMER_GETABSOLUTETIME, TIMER_GETAPPTIME, TIMER_GETELAPSEDTIME }
def DXUtil_Timer(command) -> "FLOAT __stdcall": ...


#-----------------------------------------------------------------------------
# UNICODE support for converting between CHAR, TCHAR, and WCHAR strings
#-----------------------------------------------------------------------------
def DXUtil_ConvertAnsiStringToWideCch(wstrDestination, strSource, cchDestChar) -> "HRESULT": ...
def DXUtil_ConvertWideStringToAnsiCch(strDestination, wstrSource, cchDestChar) -> "HRESULT": ...
def DXUtil_ConvertGenericStringToAnsiCch(strDestination, tstrSource, cchDestChar) -> "HRESULT": ...
def DXUtil_ConvertGenericStringToWideCch(wstrDestination, tstrSource, cchDestChar) -> "HRESULT": ...
def DXUtil_ConvertAnsiStringToGenericCch(tstrDestination, strSource, cchDestChar) -> "HRESULT": ...
def DXUtil_ConvertWideStringToGenericCch(tstrDestination, wstrSource, cchDestChar) -> "HRESULT": ...
def DXUtil_ConvertAnsiStringToWideCb(wstrDestination, strSource, cbDestChar) -> "HRESULT": ...
def DXUtil_ConvertWideStringToAnsiCb(strDestination, wstrSource, cbDestChar) -> "HRESULT": ...
def DXUtil_ConvertGenericStringToAnsiCb(strDestination, tstrSource, cbDestChar) -> "HRESULT": ...
def DXUtil_ConvertGenericStringToWideCb(wstrDestination, tstrSource, cbDestChar) -> "HRESULT": ...
def DXUtil_ConvertAnsiStringToGenericCb(tstrDestination, strSource, cbDestChar) -> "HRESULT": ...
def DXUtil_ConvertWideStringToGenericCb(tstrDestination, wstrSource, cbDestChar) -> "HRESULT": ...


#-----------------------------------------------------------------------------
# Readme functions
#-----------------------------------------------------------------------------
def DXUtil_LaunchReadme(hWnd, strLoc=None) -> "VOID": ...

#-----------------------------------------------------------------------------
# GUID to String converting
#-----------------------------------------------------------------------------
def DXUtil_ConvertGUIDToStringCch(pGuidSrc, strDest, cchDestChar) -> "HRESULT": ...
def DXUtil_ConvertGUIDToStringCb(pGuidSrc, strDest, cbDestChar) -> "HRESULT": ...
def DXUtil_ConvertStringToGUID(strIn, pGuidOut) -> "HRESULT": ...


#-----------------------------------------------------------------------------
# Debug printing support
# See dxerr9.h for more debug printing support
#-----------------------------------------------------------------------------
#VOID    DXUtil_Trace( TCHAR* strMsg, ... );
#
##if defined(DEBUG) | defined(_DEBUG)
#    #define DXTRACE           DXUtil_Trace
##else
#    #define DXTRACE           sizeof
##endif


#-----------------------------------------------------------------------------
# Name: ArrayListType
# Desc: Indicates how data should be stored in a CArrayList
#-----------------------------------------------------------------------------
class ArrayListType(IntEnum):
    AL_VALUE = auto()  # entry data is copied into the list
    AL_REFERENCE = auto()  # entry pointers are copied into the list


#-----------------------------------------------------------------------------
# Name: CArrayList
# Desc: A growable array
#-----------------------------------------------------------------------------
class CArrayList:
    # protected:  (we are all consenting adults here)
    self.m_ArrayListType: "ArrayListType" = None
    self.m_pData: "void" = None
    self.m_BytesPerEntry: "UINT" = None
    self.m_NumEntries: "UINT" = None
    self.m_NumEntriesAllocated: "UINT" = None

    # public:  (we are all consenting adults here)
    def __init__(self, Type, BytesPerEntry=0): ...
    def __del__(self): ...
    def Add(self, pEntry) -> "HRESULT": ...
    def Remove(self, Entry) -> None: ...
    def GetPtr(self, Entry) -> None: ...
    def Count(self) -> "UINT":
        return m_NumEntries
    def Contains(self, pEntryData) -> "bool": ...
    def Clear(self) -> None:
        m_NumEntries = 0

#-----------------------------------------------------------------------------
# WinCE build support
#-----------------------------------------------------------------------------

# #ifdef UNDER_CE

CheckDlgButton = lambda hdialog, id, state: .SendMessage(.GetDlgItem(hdialog, id), BM_SETCHECK, state, 0)
IsDlgButtonChecked = lambda hdialog, id: .SendMessage(.GetDlgItem(hdialog, id), BM_GETCHECK, 0, 0)
GETTIMESTAMP = GetTickCount
_TWINCE = lambda x: _T(x)

def GetScrollPos(hWnd, nBar) -> "__ int":
    si: "SCROLLINFO" = None
    memset(si, 0, len(si))
    si.cbSize = len(si)
    si.fMask = SIF_POS
    if not GetScrollInfo(hWnd, nBar, si):
        return 0
    else:
        return si.nPos

# #else // !UNDER_CE

GETTIMESTAMP = timeGetTime
_TWINCE = lambda x: x

# #endif // UNDER_CE


# #endif // DXUTIL_H
