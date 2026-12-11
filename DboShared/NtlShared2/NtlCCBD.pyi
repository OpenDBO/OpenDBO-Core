# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlCCBD.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlCCBD.h` (8 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

CCBD_MAX_STAGE = 100
CCBD_FAIL_TIMER_IN_MS = 10000
CCBD_TIME_LIMIT_IN_MS = 240000 // 4 minutes
CCBD_REWARD_COUNTDOWN = 30 // 30 seconds

def IsCCBDBossStage(byStage) -> "bool": ...
