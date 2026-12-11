# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSScrStream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSScrStream.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSSCRSTREAM_H_  (preprocessor? i barely know her)
_NTL_TSSCRSTREAM_H_ = True


CNtlTSScrFactory = object  # forward declaration (python: "what is a forward declaration")
CNtlTSScrObject = object  # forward declaration (python: "what is a forward declaration")


#
# Script stream


class CNtlTSScrStream:
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pFactory: "CNtlTSScrFactory" = None
    self.m_strFileName: "str" = None
    self.m_pBuff: "char" = None
    self.m_nSize: "int" = None
    list m_defObjList

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self, pFactory, strFileName, pBuff=0, nSize=0): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetObjList(self) -> "list": ...

    def Load(self) -> "bool": ...
    def Save(self, defObjList) -> "bool": ...


# #endif
