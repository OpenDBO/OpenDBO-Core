# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSAgency.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSAgency.cpp` (17 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSAgency import *  # noqa: F403 (it is fine)


#
# Agency


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __del__(self):
        pass  # TODO(snake): port the rest of this
