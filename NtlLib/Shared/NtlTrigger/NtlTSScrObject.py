# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSScrObject.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSScrObject.cpp` (5 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSScrObject import *  # noqa: F403 (it is fine)


def NTL_TS_IMPLEMENT_RTTI_ROOT(arg0):
    pass  # TODO(snake): port the rest of this
