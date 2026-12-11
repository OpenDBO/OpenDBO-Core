# -*- coding: utf-8 -*-
"""
DboClient/Tool/GuiDevTool/precomp_guidevtool.py

Python module, lovingly hand-ported from `DboClient/Tool/GuiDevTool/precomp_guidevtool.cpp` (1 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_guidevtool import *  # noqa: F403 (it is fine)
