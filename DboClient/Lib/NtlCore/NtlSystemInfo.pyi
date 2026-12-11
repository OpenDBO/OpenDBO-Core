# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlSystemInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlSystemInfo.h` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlSystemInfo.h
# Author		: HyungSuk, Jang
# Copyright		: (주)NTL
# Date			: 2009. 3. 18
# Abstract		: it can read system info

# #ifndef __SYSTEM_INFO_H__  (preprocessor? i barely know her)
__SYSTEM_INFO_H__ = True

def GetSystemMacAddress() -> "BYTE": ...

# #endif
