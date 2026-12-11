# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/ResultCodeString.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/ResultCodeString.h` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401




# #ifndef __DBO_RESULT_CODE_STRING_H__  (preprocessor? i barely know her)
__DBO_RESULT_CODE_STRING_H__ = True


# simulation
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)


def Logic_GetResultCodeString(wResultCode, strDefaultMessage) -> "str": ...


# #endif
