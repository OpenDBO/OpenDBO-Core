# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCtrlFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSCtrlFactory.h` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCTRLFACTORY_H_  (preprocessor? i barely know her)
_DBO_TSCTRLFACTORY_H_ = True


#
# Controller factory


class CDboTSCtrlFactory(CNtlTSControlFactory):
    # Methods
    # public:  (we are all consenting adults here)
    def RegisterCtrlType(self) -> None: ...


# #endif
