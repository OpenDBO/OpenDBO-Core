# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSRTTI_inl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSRTTI.inl` (12 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401




#
# Runtime type infomation


def GetClassName(self) -> "char":
    return m_pClassName
