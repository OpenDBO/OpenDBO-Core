# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSCoreStatic.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSCoreStatic.cpp` (6 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSCoreStatic import *  # noqa: F403 (it is fine)


g_NtlTSString = [ 0, ]
