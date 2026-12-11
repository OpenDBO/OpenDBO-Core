# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSContSyncAct.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSContSyncAct.cpp` (10 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSContSyncAct import *  # noqa: F403 (it is fine)


#
# Sync action container
