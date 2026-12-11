# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/eventtimer.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/eventtimer.cpp` (5 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from eventtimer import *  # noqa: F403 (it is fine)

list CEventTimer.m_CallbackTimer
list CEventTimer.m_RemoveTimer
