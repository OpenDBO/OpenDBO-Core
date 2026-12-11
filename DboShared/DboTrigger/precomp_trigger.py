# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/precomp_trigger.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/precomp_trigger.cpp` (1 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
