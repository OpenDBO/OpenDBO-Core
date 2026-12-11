# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/Exception.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/Exception.h` (10 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTL_EXCEPTION_H__  (preprocessor? i barely know her)
__NTL_EXCEPTION_H__ = True

from fmodsound import *  # noqa: F403 (it is fine)

def ErrorCheck(ret) -> "BOOL": ...



# #endif	//__EXCEPTION_H__
