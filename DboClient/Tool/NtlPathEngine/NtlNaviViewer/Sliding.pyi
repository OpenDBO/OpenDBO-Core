# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/NtlNaviViewer/Sliding.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/NtlNaviViewer/Sliding.h` (10 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# Some quick and easy code to provide a sliding mechanic
# but without requiring the inclusion of any point or vector classes :)

# The movement vector <dx,dy> results in collision with 'collidingline'
# this call modifies 'dx' and 'dy' to avoid this collision
# and to result in sliding along the obstruction where appropriate
def SlideAgainst(collidingline, currentx, currenty, dx, dy) -> None: ...
def SlideAgainst(collidingline, currentx, currenty, dx, dy) -> None: ...
