# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckPS.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckPS.cpp` (3 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSCheckPS import *  # noqa: F403 (it is fine)
