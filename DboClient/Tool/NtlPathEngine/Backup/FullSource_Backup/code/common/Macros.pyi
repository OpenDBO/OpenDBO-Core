# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/Macros.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/Macros.h` (10 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #ifndef MACROS_INCLUDED  (preprocessor? i barely know her)
MACROS_INCLUDED = True

CONCATENATE_DIRECT = lambda s1, s2: s1##s2
CONCATENATE = lambda s1, s2: CONCATENATE_DIRECT(s1, s2)
ANON = lambda str: CONCATENATE(str, __LINE__)

# #endif
