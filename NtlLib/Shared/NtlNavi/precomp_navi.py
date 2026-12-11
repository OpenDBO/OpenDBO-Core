# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/precomp_navi.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/precomp_navi.cpp` (2 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
