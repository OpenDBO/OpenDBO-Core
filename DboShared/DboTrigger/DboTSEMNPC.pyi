# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSEMNPC.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSEMNPC.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSEMNPC_H_  (preprocessor? i barely know her)
_DBO_TSEMNPC_H_ = True


#
# Event mapper npc
# 특정 NPC가 제공할 수 있는 Trigger id를 외부에 제공할 책임을 가진다


class CDboTSEMNPC(CNtlTSEvtMapper):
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
