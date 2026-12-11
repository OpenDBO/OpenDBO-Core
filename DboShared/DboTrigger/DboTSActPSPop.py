# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActPSPop.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActPSPop.cpp` (5 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActPSPop import *  # noqa: F403 (it is fine)
