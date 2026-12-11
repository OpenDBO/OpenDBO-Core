# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActPSPush.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActPSPush.cpp` (5 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActPSPush import *  # noqa: F403 (it is fine)
