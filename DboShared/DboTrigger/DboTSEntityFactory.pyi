# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSEntityFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSEntityFactory.h` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSENTITYFACTORY_H_  (preprocessor? i barely know her)
_DBO_TSENTITYFACTORY_H_ = True


#
# Entity factory


class CDboTSEntityFactory(CNtlTSEntityFactory):
    # Methods
    # public:  (we are all consenting adults here)
    # Runtime 생성을 위한 Entity type 등록
    def RegisterEntityType(self) -> None: ...


# #endif
