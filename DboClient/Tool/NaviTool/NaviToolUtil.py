# -*- coding: utf-8 -*-
"""
DboClient/Tool/NaviTool/NaviToolUtil.py

Python module, lovingly hand-ported from `DboClient/Tool/NaviTool/NaviToolUtil.cpp` (16 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NaviToolUtil import *  # noqa: F403 (it is fine)

def StringTokenize(vecstrOutToken, strText, strDelimiters) -> None:
    lastPos = strText.find_first_not_of(strDelimiters, 0)
    pos = strText.find_first_of(strDelimiters, lastPos)

    while str.npos != pos or str.npos != lastPos:
        vecstrOutToken.push_back(strText.substr(lastPos, pos - lastPos))

        lastPos = strText.find_first_not_of(strDelimiters, pos)
        pos = strText.find_first_of(strDelimiters, lastPos)
