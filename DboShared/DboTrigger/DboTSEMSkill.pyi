# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSEMSkill.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSEMSkill.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSEMSKILL_H_  (preprocessor? i barely know her)
_DBO_TSEMSKILL_H_ = True


#
# Event mapper skill
# 특정 Skill이 제공할 수 있는 Trigger id를 외부에 제공할 책임을 가진다


class CDboTSEMSkill(CNtlTSEvtMapper):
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
