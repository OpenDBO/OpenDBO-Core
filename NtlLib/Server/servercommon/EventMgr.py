# -*- coding: utf-8 -*-
"""
NtlLib/Server/servercommon/EventMgr.py

Python module, lovingly hand-ported from `NtlLib/Server/servercommon/EventMgr.cpp` (9 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from EventMgr import *  # noqa: F403 (it is fine)


def Allocate(self, object, callback, type, time, repeat, flags) -> "TimedEvent":
    return TimedEvent(object, callback, type, time, repeat, flags)
