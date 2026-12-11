# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_componenttokenizer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_componenttokenizer.h` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_COMPONENTTOCKENIZER_H__  (preprocessor? i barely know her)
__GUI_COMPONENTTOCKENIZER_H__ = True

from gui_define import *  # noqa: F403 (it is fine)


# typedef void (*CallComponentTokenPack)(const RwChar *pFileName, void **pData, unsigned int *uiSize)
g_fnCallPack: "CallComponentTokenPack" = None

def LinkGuiScriptLoad(fn) -> None: ...
def UnLinkGuiScriptLoad() -> None: ...

START_GUI

# Kell Comment : CComponentTokenizer는 리소스 스크립트도 파싱하기 때문에 HtmlMetaTag에서 사용하기 위하여
# Unicode용 클래스를 추가로 만듬

# MultiByte
class CComponentTokenizer:
    # public:  (we are all consenting adults here)

    def __init__(self, filename, bUsePack=True): ...
    def __init__(self, pMemory, nSize): ...
    def __del__(self): ...

    def Load(self, pFileName, bUsePack) -> "bool": ...
    def IsSuccess(self, arg1) -> "bool": ...
    def IsSpace(self, c) -> "bool": ...
    def IsOperator(self, c) -> "bool": ...
    def IsRemark(self, c, position) -> "bool": ...
    def GetNextToken(self, offset=None) -> "str": ...
    def PeekNextToken(self, offset=None) -> "str": ...
    def PopToPeek(self, arg1) -> "VOID": ...
    def WriteError(self, err_msg) -> "str": ...

    # private:  (we are all consenting adults here)

    class CToken:
        # public:  (we are all consenting adults here)
        def __init__(self, t, o, l):
            pass
        self.token: "str" = None
        self.offset: "int" = None
        self.line: "int" = None

    self.m_Tokens: "list" = None

    self.m_bSuccess: "bool" = None
    self.m_nPeekPos: "int" = None
    self.m_nLastLine: "int" = None
    self.m_bInRemark: "bool" = None

    self.m_pData: "char" = None
    self.m_nTotalSize: "int" = None
    self.m_strFileName: "str" = None

    TOKEN_BUFF_LEN = 1024
    self.m_pTemp = [None] * TOKEN_BUFF_LEN  # was char[TOKEN_BUFF_LEN]

    def Tokenize(self, arg1) -> "VOID": ...


# Unicode
class CComponentTokenizerW:
    # public:  (we are all consenting adults here)
    def __init__(self, filename, bUsePack=True): ...
    def __init__(self, pMemory, nSize): ...
    def __del__(self): ...

    def Load(self, pFileName, bUsePack) -> "bool": ...
    def IsSuccess(self, arg1) -> "bool": ...
    def IsSpace(self, c) -> "bool": ...
    def IsOperator(self, c) -> "bool": ...
    def IsRemark(self, c, position) -> "bool": ...
    def GetNextToken(self, offset=None) -> "str": ...
    def PeekNextToken(self, offset=None) -> "str": ...
    def PopToPeek(self, arg1) -> "VOID": ...
    def WriteError(self, err_msg) -> "str": ...

    # private:  (we are all consenting adults here)
    class CToken:
        # public:  (we are all consenting adults here)
        def __init__(self, t, o, l):
            pass
        self.token: "str" = None
        self.offset: "int" = None
        self.line: "int" = None

    self.m_Tokens: "list" = None

    self.m_bSuccess: "bool" = None
    self.m_nPeekPos: "int" = None
    self.m_nLastLine: "int" = None
    self.m_bInRemark: "bool" = None

    self.m_pData: "wchar_t" = None
    self.m_nTotalSize: "int" = None
    self.m_strFileName: "str" = None

    self.m_pTemp = [None] * TOKEN_BUFF_LEN  # was wchar_t[TOKEN_BUFF_LEN]

    def Tokenize(self, arg1) -> "VOID": ...


END_GUI

# #endif
