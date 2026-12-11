# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActPSEmpty.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActPSEmpty.cpp` (3 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActPSEmpty import *  # noqa: F403 (it is fine)
