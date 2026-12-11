# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSScrTokenizer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSScrTokenizer.h` (76 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSSCRTOKENIZER_H_  (preprocessor? i barely know her)
_NTL_TSSCRTOKENIZER_H_ = True


#
# Script tokenizer


class CNtlTSScrTokenizer:
    # Declaration
    # protected:  (we are all consenting adults here)
    class AnonymousEnum8928(IntEnum):
        eTOKENIZER_MODE_INVALID = auto()
        eTOKENIZER_MODE_OUT_BUFFER = auto()
        eTOKENIZER_MODE_INNER_BUFFER = auto()

    class CToken:
        # public:  (we are all consenting adults here)
        def __init__(self, strToken, nOffset, nLine):
            super().__init__()  # was a C++ initializer list: m_strToken( strToken ), m_nOffset ( nOffset ), m_nLine( nLine )
            # public:  (we are all consenting adults here)
        self.m_strToken: "str" = None
        self.m_nOffset: "int" = None
        self.m_nLine: "int" = None

    deqdef_TokenList = list

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_nMode: "int" = None

    self.m_defTokens: "deqdef_TokenList" = None

    self.m_strFileName: "str" = None

    self.m_pFileBuffer: "char" = None
    self.m_nFileSize: "int" = None

    self.m_nPeekPos: "int" = None
    self.m_nLastLine: "int" = None

    self.m_bComment: "bool" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self, strFileName, pBuff, nSize): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    # ' ' '\t' '\r' '\n' 를 공백으로 간주한다
    def IsSpace(self, c) -> "bool": ...

    # ',' '=' '(' ')' ';' '{' '}' '<' '+' '-' '*' '/' '>' 를 연산자로 간주한다
    def IsOperator(self, c) -> "bool": ...

    # '//' 를 주석으로 간주한다
    def IsComment(self, c, pos) -> "bool": ...

    # Token 을 제거하면서 가져온다
    def GetNextToken(self, pnOffSet=0) -> "str": ...

    # Token 을 제거하지 않고 가져온다
    # 추후 PopToPeek 함수가 호출되었을 때 PeekNextToken 을 사용해서 가져온 토큰들이 일괄적으로 제거 된다
    def PeekNextToken(self, pnOffSet=0) -> "str": ...
    def PopToPeek(self) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def Load(self, strFileName, pBuff, nSize) -> "bool": ...
    def Unload(self) -> None: ...
    def Tokenize(self) -> "bool": ...

# #endif
