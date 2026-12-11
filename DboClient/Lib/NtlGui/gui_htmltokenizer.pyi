# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_htmltokenizer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_htmltokenizer.h` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_HTMLTOCKENIZER_H__  (preprocessor? i barely know her)
__GUI_HTMLTOCKENIZER_H__ = True

from gui_define import *  # noqa: F403 (it is fine)

# Pack 버전용 함수
# typedef void (*CallHtmlTokenPack)(const RwChar* pFileName, void **pData, int *iSize )
g_fnHtmlCallPack: "CallHtmlTokenPack" = None

def LinkHtmlScriptLoad(fn) -> None: ...
def UnLinkHtmlScriptLoad() -> None: ...

START_GUI

#////////////////////////////////////////////////////////////////////////////////////////
# Unicode

class CHtmlTokenizer:
    # public:  (we are all consenting adults here)

    class CToken:
        # public:  (we are all consenting adults here)

        class TOKEN_TYPE(IntEnum):
            TOKEN_TEXT = auto()
            TOKEN_TAG = auto()

        # public:  (we are all consenting adults here)

        def __init__(self, tokentype, t, o, l):
            pass  # TODO(snake): port the rest of this

        self.token: "str" = None
        self.tokentype: "int" = None
        self.offset: "int" = None
        self.line: "int" = None


    def __init__(self, filename, bUsePack=True): ...
    def __init__(self, pMemory, nSize): ...
    def __del__(self): ...

    def IsSuccess(self) -> "bool": ...
    def IsEmpty(self) -> "bool": ...
    def GetNextToken(self) -> "str": ...
    def GetTokenType(self) -> "int": ...
    def GetOffset(self) -> "int": ...
    def GetLine(self) -> "int": ...

    # private:  (we are all consenting adults here)

    def Load(self, pFileName, bUsePack) -> "bool": ...
    def ToLower(self) -> None: ...
    def Tokenize(self) -> None: ...
    def IsEnd(self, cur_pos) -> "bool": ...
    def IsSpace(self, c) -> "bool": ...
    def IsTagStart(self, c) -> "bool": ...
    def IsTagEnd(self, c) -> "bool": ...

    # private:  (we are all consenting adults here)

    self.m_Tokens: "list" = None

    self.m_nTokenType: "int" = None
    self.m_nOffset: "int" = None
    self.m_nLine: "int" = None

    self.m_bSuccess: "bool" = None
    self.m_pData: "wchar_t" = None
    self.m_nTotalSize: "int" = None
    self.m_strFileName: "str" = None


END_GUI

# #endif
