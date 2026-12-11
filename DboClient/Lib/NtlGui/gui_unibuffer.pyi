# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_unibuffer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_unibuffer.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_UNIBUFFER_H__  (preprocessor? i barely know her)
__GUI_UNIBUFFER_H__ = True

from gui_define import *  # noqa: F403 (it is fine)

START_GUI

CGuiFont = object  # forward declaration (python: "what is a forward declaration")

class CUniBuffer:
    # public:  (we are all consenting adults here)

    def __init__(self, nInitialSize=1): ...
    def __init__(self, buffer): ...
    def __del__(self): ...

    def Initialize(self) -> "VOID": ...
    def Uninitialize(self) -> "VOID": ...

    def Clear(self) -> "VOID": ...

    def SetFont(self, pFont) -> "VOID": ...
    def GetFont(self, arg1) -> "CGuiFont":
        return m_pFont

    def SetSizeCalcEnable(self, arg1) -> "VOID": ...

    def SetBufferSize(self, nSize) -> "bool": ...
    def GetBufferSize(self) -> "int":
        return m_nBufferSize

    def GetTextSize(self) -> "int":
        return lstrlenW( m_pwszBuffer )
    def GetBuffer(self) -> "WCHAR":
        return m_pwszBuffer
    def __operator__5b_5d__(self, n) -> "WCHAR":
        return m_pwszBuffer[n]
    def __operator__5b_5d__(self, n) -> "WCHAR": ...

    def InsertChar(self, nIndex, wChar) -> "bool": ...  # Inserts the char at specified index. If nIndex == -1, insert to the end.
    def RemoveChar(self, nIndex) -> "bool": ...  # Removes the char at specified index. If nIndex == -1, remove the last char.
    def InsertString(self, nIndex, pStr, nCount=-1) -> "bool": ...  # Inserts the first nCount characters of the string pStr at specified index.  If nCount == -1, the entire string is inserted. If nIndex == -1, insert to the end.
    def SetText(self, wszText) -> "bool": ...

    # Uniscribe
    def CPtoX(self, nCP, bTrail, pX) -> "HRESULT": ...
    def XtoCP(self, nX, pCP, pnTrail) -> "HRESULT": ...

    def GetPriorItemPos(self, nCP, pPrior) -> "VOID": ...
    def GetNextItemPos(self, nCP, pPrior) -> "VOID": ...

    def GetItemSize(self, nCP) -> "INT": ...
    def GetItemSizeByFirst(self, nCP) -> "INT": ...

    def GetSizeBuffer(self) -> "WORD": ...
    def GetCPtoXSizeBuffer(self) -> "INT": ...

    def SetSizeCopy(self, pSize, pCPtoXSize, nBufferSize) -> "VOID": ...

    # private:  (we are all consenting adults here)

    def Analyse(self) -> "HRESULT": ...  # Uniscribe -- Analyse() analyses the string in the buffer

    self.m_pwszBuffer: "WCHAR" = None  # Buffer to hold text
    self.m_bSizeCalc: "bool" = None

    self.m_nBufferSize: "int" = None  # Size of the buffer allocated, in characters

    self.m_pSize: "WORD" = None  # UniBuffer Size( SetSizeCalcEnable() )
    self.m_pCPtoXSize: "INT" = None  # CP to left,   ( SetSizeCalcEnable() )

    # Uniscribe-specific
    self.m_pFont: "CGuiFont" = None  # Font node for the font that this buffer uses
    self.m_bAnalyseRequired: "bool" = None  # True if the string has changed since last analysis.
    self.m_Analysis: "SCRIPT_STRING_ANALYSIS" = None  # Analysis for the current string

    # private:  (we are all consenting adults here)

    # Empty implementation of the Uniscribe API
    def Dummy_ScriptApplyDigitSubstitution(self, SCRIPT_DIGITSUBSTITUTE, arg2, arg3) -> "HRESULT WINAPI":
        return E_NOTIMPL
    def Dummy_ScriptStringAnalyse(self, arg1, VOID, int, int, int, arg6, int, arg8, arg9, int, arg11, BYTE, arg13) -> "HRESULT WINAPI":
        return E_NOTIMPL
    def Dummy_ScriptStringCPtoX(self, arg1, int, arg3, int) -> "HRESULT WINAPI":
        return E_NOTIMPL
    def Dummy_ScriptStringXtoCP(self, arg1, int, int, int) -> "HRESULT WINAPI":
        return E_NOTIMPL
    def Dummy_ScriptStringFree(self, arg1) -> "HRESULT WINAPI":
        return E_NOTIMPL
    def Dummy_ScriptString_pLogAttr(self, arg1) -> "SCRIPT_LOGATTR* WINAPI":
        return None
    def Dummy_ScriptString_pcOutChars(self, arg1) -> "int* WINAPI":
        return None

    # Function pointers
    def HRESULT(self, SCRIPT_DIGITSUBSTITUTE, arg2, arg3): ...
    def HRESULT(self, HDC, VOID, int, int, int, arg6, int, arg8, arg9, int, arg11, BYTE, arg13): ...
    def HRESULT(self, SCRIPT_STRING_ANALYSIS, int, arg3, int): ...
    def HRESULT(self, SCRIPT_STRING_ANALYSIS, int, int, int): ...
    def HRESULT(self, SCRIPT_STRING_ANALYSIS): ...
    static const SCRIPT_LOGATTR* (WINAPI *_ScriptString_pLogAttr)( SCRIPT_STRING_ANALYSIS )
    static const int* (WINAPI *_ScriptString_pcOutChars)( SCRIPT_STRING_ANALYSIS )

    self.m_hDll: "HINSTANCE" = None  # Uniscribe DLL handle


END_GUI

# #endif
