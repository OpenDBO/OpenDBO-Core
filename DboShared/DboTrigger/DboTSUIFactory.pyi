# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSUIFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSUIFactory.h` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSUIFACTORY_H_  (preprocessor? i barely know her)
_DBO_TSUIFACTORY_H_ = True


#
# Controller factory


class CDboTSUIFactory(CNtlTSUIFactory):
    # Methods
    # public:  (we are all consenting adults here)
    def RegisterUIType(self) -> None: ...


# #endif
