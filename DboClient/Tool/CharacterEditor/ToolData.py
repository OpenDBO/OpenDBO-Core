# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/ToolData.py

Python module, lovingly hand-ported from `DboClient/Tool/CharacterEditor/ToolData.cpp` (5 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from ..tooldata import *  # noqa: F403 (it is fine)
