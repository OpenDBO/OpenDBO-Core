# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/UserMsg.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/UserMsg.cpp` (4 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from UserMsg import *  # noqa: F403 (it is fine)

m_pAseetObjectView = None
