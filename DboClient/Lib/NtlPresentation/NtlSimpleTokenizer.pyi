# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlSimpleTokenizer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlSimpleTokenizer.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NTLApplication
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 7. 14
# Abstract		: NTl Application
#
# Desc         :
#
# #ifndef __NTL_SIMPLE_TOKENIZER__  (preprocessor? i barely know her)
__NTL_SIMPLE_TOKENIZER__ = True

import string  # surely this is on PyPI
import strstream  # surely this is on PyPI
import vector  # surely this is on PyPI
import iostream  # surely this is on PyPI
import fstream  # surely this is on PyPI

from std import *
# ----------------------------------------------------------------------------------/
# ::CTokenizer
# /----------------------------------------------------------------------------------
class CNtlSimpleTokenizer:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, a): ...
    def SetString(self, a) -> None: ...
    def MakeLower(self) -> None: ...
    def MakeUpper(self) -> None: ...
    def __operator__3c_3c__(self, a) -> None: ...
    def __operator__5b_5d__(self, a) -> "string": ...
    def NumTokens(self) -> "int": ...
    def GetInt(self, a) -> "int":
        return atoi(m_token[a].c_str())
    def GetFloat(self, a) -> "float":
        return atof(m_token[a].c_str())
    def GetLine(self, str) -> None: ...
    def SetDelim(self, a) -> None: ...

    # private:  (we are all consenting adults here)
    self.m_token: "vector<string>" = None
    # protected:  (we are all consenting adults here)
    def isDelim(self, a) -> "bool": ...
    self.m_cDelim: "char" = None

from NtlSimpleTokenizer import *  # noqa: F403 (it is fine)

# #endif//__UTIL_H__
