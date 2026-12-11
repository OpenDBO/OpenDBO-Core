# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/mouse.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/mouse.cpp` (6 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from mouse import *  # noqa: F403 (it is fine)


int CMouse.m_nX = 0
int CMouse.m_nY = 0
