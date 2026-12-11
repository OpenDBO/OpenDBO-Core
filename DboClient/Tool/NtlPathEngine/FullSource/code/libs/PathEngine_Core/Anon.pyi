# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/Anon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/Anon.h` (5 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


ANON_CONCATENATE_DIRECT = lambda s1, s2: s1##s2
ANON_CONCATENATE = lambda s1, s2: ANON_CONCATENATE_DIRECT(s1, s2)
ANON = ANON_CONCATENATE(anon, __LINE__)
