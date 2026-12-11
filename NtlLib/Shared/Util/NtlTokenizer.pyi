# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/NtlTokenizer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/NtlTokenizer.h` (123 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlTokenizer.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 22
# Abstract		: language/help string table base tokenizer
#
# Desc         :
#

# #ifndef __NTL_TOKENIZER_H__  (preprocessor? i barely know her)
__NTL_TOKENIZER_H__ = True

import string  # surely this is on PyPI
from ...NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
import deque  # surely this is on PyPI

# typedef void (*CallTokenPack)(const char* pFileName, void **pData, int *nSize)

class CNtlTokenizer:
    # private:  (we are all consenting adults here)

    class CNtlToken:
        # public:  (we are all consenting adults here)
        def __init__(self, strToken, iOffsett, iLine):
            pass
        self.strToken: "str" = None
        self.iOffset: "int" = None
        self.iLine: "int" = None

    self.m_dqTokens: "list" = None

    self.m_bSuccess: "BOOL" = None
    self.m_iPeekPos: "int" = None
    self.m_iLastLine: "int" = None
    self.m_bInRemark: "BOOL" = None

    self.m_pData: "char" = None
    self.m_iTotalSize: "int" = None
    self.m_strFileName: "str" = None

    NTL_TOKEN_BUFF_LEN = 1024
    self.m_pTemp = [None] * NTL_TOKEN_BUFF_LEN  # was char[NTL_TOKEN_BUFF_LEN]

    def Tokenize(self) -> None: ...


    # public:  (we are all consenting adults here)

    def __init__(self, strFileName, fnCallPack=None): ...
    def __init__(self, pBuffer): ...
    def __del__(self): ...

    def Load(self, pFileName, fnCallPack) -> "BOOL": ...
    def IsSuccess(self) -> "BOOL": ...
    def GetNextToken(self, pOffset=0, pLine=0) -> "str": ...
    def PeekNextToken(self, pOffset=0, pLine=0) -> "str": ...
    def PopToPeek(self) -> None: ...

    def IsSpace(self, c) -> "BOOL": ...
    def IsOperator(self, c) -> "BOOL": ...
    def IsRemark(self, c, iPosition) -> "BOOL": ...

    def WriteError(self, strErrMsg) -> "str": ...

#
# \brief Wide Character 형(Unicode) Tokenizer
class CNtlTokenizerW:
    # private:  (we are all consenting adults here)

    class CNtlTokenW:
        # public:  (we are all consenting adults here)
        def __init__(self, wstrToken, iOffsett, iLine):
            pass
        self.wstrToken: "NtlWString" = None
        self.iOffset: "int" = None
        self.iLine: "int" = None

    self.m_dqTokens: "list" = None

    self.m_bSuccess: "BOOL" = None
    self.m_iPeekPos: "int" = None
    self.m_iLastLine: "int" = None
    self.m_bInRemark: "BOOL" = None

    self.m_pData: "WCHAR" = None
    self.m_iTotalSize: "int" = None
    self.m_strFileName: "str" = None

    NTL_TOKEN_BUFF_LEN = 1024
    self.m_pTemp = [None] * NTL_TOKEN_BUFF_LEN  # was WCHAR[NTL_TOKEN_BUFF_LEN]

    def Tokenize(self) -> None: ...


    # public:  (we are all consenting adults here)

    def __init__(self, strFileName, fnCallPack=None): ...
    def __init__(self, pBuffer): ...
    def __del__(self): ...

    def Load(self, pFileName, fnCallPack) -> "BOOL": ...
    def IsSuccess(self) -> "BOOL": ...
    def GetNextToken(self, pOffset=0, pLine=0) -> "NtlWString": ...
    def PeekNextToken(self, pOffset=0, pLine=0) -> "NtlWString": ...
    def PopToPeek(self) -> None: ...

    def IsSpace(self, c) -> "BOOL": ...
    def IsOperator(self, c) -> "BOOL": ...
    def IsRemark(self, c, iPosition) -> "BOOL": ...

    def WriteError(self, strErrMsg) -> "str": ...

# #endif
