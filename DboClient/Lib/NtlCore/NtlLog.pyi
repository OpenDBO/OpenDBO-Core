# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlLog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlLog.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlLog.h
#	Desc		:
#	Begin		:	2005. 8. 2
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

import string  # surely this is on PyPI
import windows  # surely this is on PyPI
import rwcore  # surely this is on PyPI
import time  # surely this is on PyPI


class CNtlLog:
    # protected:  (we are all consenting adults here)
    # private:  (we are all consenting adults here)

    self.m_strFileName: "str" = None

    self.m_pFile: "FILE" = None

    self.m_cCalendarBuffer = [None] * MAX_PATH  # was RwChar[MAX_PATH]
    self.m_cDayBuffer = [None] * MAX_PATH  # was RwChar[MAX_PATH]

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, strFileName) -> None: ...
    def Delete(self) -> None: ...

    def GetCalendar(self) -> "RwChar": ...
    def GetDay(self) -> "RwChar": ...

    def fpcalendarlog(self, fmt, *args) -> None: ...
    def fpdaylog(self, fmt, *args) -> None: ...
    def fplog(self, fmt, *args) -> None: ...
