# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/NtlNaviViewer/WaitForFrame.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/NtlNaviViewer/WaitForFrame.cpp` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)

from WaitForFrame import *  # noqa: F403 (it is fine)
import windows  # surely this is on PyPI
import time  # surely this is on PyPI

gTimeLastFrame: "clock_t" = None
gFirstFrame = True

def sleep(wait) -> None:
    goal: "clock_t" = None
    goal = wait + clock()
    while goal > clock():
        sleep(0)



bool
def WaitForFrame():
    timeNow = clock()
    if gFirstFrame:
        gFirstFrame = False
        gTimeLastFrame = timeNow
        return False

    target = gTimeLastFrame + clock_t(1 / 25.0 * CLOCKS_PER_SEC)
    if timeNow >= target:
        gTimeLastFrame = timeNow
        return True

    while clock() < target:
        pass  # TODO(snake): port the rest of this
    gTimeLastFrame = target
    return False
