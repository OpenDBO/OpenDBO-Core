# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSControlObject.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSControlObject.cpp` (11 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSControlObject import *  # noqa: F403 (it is fine)


#
# Control object


def NTL_TS_IMPLEMENT_RTTI_ROOT(arg0):
    pass  # TODO(snake): port the rest of this
