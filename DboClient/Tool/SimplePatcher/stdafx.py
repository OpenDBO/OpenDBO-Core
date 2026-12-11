# -*- coding: utf-8 -*-
"""
DboClient/Tool/SimplePatcher/stdafx.py

Python module, lovingly hand-ported from `DboClient/Tool/SimplePatcher/stdafx.cpp` (8 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.cpp : source file that includes just the standard includes
# SimplePatcher.pch will be the pre-compiled header
# stdafx.obj will contain the pre-compiled type information

from stdafx import *  # noqa: F403 (it is fine)
