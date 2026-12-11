# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActPSToSSM.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActPSToSSM.cpp` (3 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActPSToSSM import *  # noqa: F403 (it is fine)
