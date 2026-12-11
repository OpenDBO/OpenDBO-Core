# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/Version.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/Version.cpp` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.Version import *  # noqa: F403 (it is fine)

const
def VersionTimeString() -> "char":
    return "2007-05-09 16:32"
tSigned32
def MajorRelease():
    return 5
tSigned32
def MinorRelease():
    return 10
tSigned32
def InternalRelease():
    return 0
