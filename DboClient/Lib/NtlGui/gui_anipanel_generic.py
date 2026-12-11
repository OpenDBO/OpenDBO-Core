# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_anipanel_generic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_anipanel_generic.cpp` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_anipanel_generic import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)

START_GUI

def __init__(self, pSelf):
    super().__init__()  # was a C++ initializer list: m_bFill(false),m_bAni(true), m_pPanel(pSelf),m_dwDelta(0)
    m_dwTime = timeGetTime()
    m_iterAni = m_stlSurface.begin()


END_GUI
