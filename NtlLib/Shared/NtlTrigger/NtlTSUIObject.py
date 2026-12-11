# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSUIObject.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSUIObject.cpp` (11 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSUIObject import *  # noqa: F403 (it is fine)


#
# UI object


def NTL_TS_IMPLEMENT_RTTI_ROOT(arg0):
    pass  # TODO(snake): port the rest of this
