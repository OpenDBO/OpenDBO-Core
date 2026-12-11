# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/Version.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/Version.cpp` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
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
