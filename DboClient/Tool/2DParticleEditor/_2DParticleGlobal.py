# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/_2DParticleGlobal.py

Python module, lovingly hand-ported from `DboClient/Tool/2DParticleEditor/2DParticleGlobal.cpp` (5 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Precompile
from StdAfx import *  # noqa: F403 (it is fine)
from 2DParticleGlobal import *  # noqa: F403 (it is fine)

g_tcharWorkPath = [None] * 256  # was TCHAR[256]
