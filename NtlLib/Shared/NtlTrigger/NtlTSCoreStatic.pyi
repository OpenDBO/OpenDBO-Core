# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSCoreStatic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSCoreStatic.h` (9 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSCORESTATIC_H_  (preprocessor? i barely know her)
_NTL_TSCORESTATIC_H_ = True


# 퀘스트에서 사용되는 임시 데이터 처리 버퍼
g_NtlTSString = [None] * 1024  # was char[1024]


# #endif
