# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSEMObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSEMObject.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSEMOBJECT_H_  (preprocessor? i barely know her)
_DBO_TSEMOBJECT_H_ = True


#
# Event mapper object
# 특정 Object가 제공할 수 있는 Trigger id를 외부에 제공할 책임을 가진다


class CDboTSEMObject(CNtlTSEvtMapper):
    NTL_TS_DECLARE_RTTI

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def AddBuildData(self, strKey, TList, pTblList, pParameter) -> "bool": ...
    def DelBuildData(self, strKey) -> "bool": ...

# #endif
