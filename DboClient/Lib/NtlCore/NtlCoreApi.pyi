# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlCoreApi.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlCoreApi.h` (11 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTL_CORE_API__  (preprocessor? i barely know her)
__NTL_CORE_API__ = True

def API_CoreInit() -> "RwBool": ...
def API_CoreTerminate() -> None: ...

def API_CoreUpdate(fElapsed) -> None: ...
def API_CoreToggleFullScreenNotify(bFullScreen) -> None: ...

# #endif
