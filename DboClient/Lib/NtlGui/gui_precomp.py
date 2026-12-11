# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_precomp.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_precomp.cpp` (1 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
