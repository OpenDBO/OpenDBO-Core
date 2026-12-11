# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlBase.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlBase.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from ......Shared.NtlSharedCommon import *  # noqa: F403 (it is fine)
import stdlib  # surely this is on PyPI


# NULL define
# #ifndef NULL  (preprocessor? i barely know her)
# #ifdef __cplusplus
NULL = 0
# #else
NULL = ((void *)0)
# #endif
# #endif

# memory safe delete
# #if !defined(SAFE_DELETE)
SAFE_DELETE = lambda p: if(p) { del p; p = 0; }
# #endif

# #if !defined(SAFE_DELETE_ARRAY)
SAFE_DELETE_ARRAY = lambda p: if(p) { del p; p = 0; }
# #endif

# #if !defined(SAFE_FREE)
SAFE_FREE = lambda p: if(p) { free(p); p = 0; }
# #endif

NTL_SUCCESS = 0
INVALID_HSESSION = 0xFFFFFFFF
INVALID_HDATABASE = 0xFFFFFFFF

HSESSION = unsigned int
SESSIONTYPE = unsigned short
HDATABASE = unsigned int
