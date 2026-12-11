# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLItemParser.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLItemParser.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLItemFileData.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 11. 2.
# Abstract		: NTL CNtlPLItemFileData
#
# Desc         :
#
# #ifndef _CNTL_PL_ITEM_FILE_PARSER_  (preprocessor? i barely know her)
_CNTL_PL_ITEM_FILE_PARSER_ = True

from NtlPLItemProperty import *  # noqa: F403 (it is fine)
from NtlPLCharacterParser import *  # noqa: F403 (it is fine)

class CNtlPLItemParser:
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    def GetInstance(self) -> "CNtlPLItemParser": ...

    def GetLastError(self) -> "str":
        return m_strError

    def GetItemMatchTable(self) -> "CNtlMatchingTable":  #/< Item Animation Table을 반환한다
        return &m_ItemMatchTable

    # protected:  (we are all consenting adults here)
    def CreateKeyword(self) -> None: ...  #/< Animation Table 정보를 만든다.

    # protected:  (we are all consenting adults here)
    self.m_strError: "str" = None

    self.m_ItemMatchTable: "CNtlMatchingTable" = None  #/< Item Animation Table


# #endif
