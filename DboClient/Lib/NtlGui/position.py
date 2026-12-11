# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/position.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/position.cpp` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from position import *  # noqa: F403 (it is fine)

def Offset(self, nX, nY) -> "VOID":
    x += nX
    y += nY

BOOL CPos.operator == (const POINT& point) const
    if x == point.x and y == point.y:
        return True
    return False

BOOL CPos.operator == (const CPos& point) const
    if x == point.x and y == point.y:
        return True
    return False

BOOL CPos.operator != (const POINT& point)const
    if x == point.x and y == point.y:
        return False
    return True

BOOL CPos.operator != (const CPos& point)const
    if x == point.x and y == point.y:
        return False
    return True

VOID CPos.operator += (const POINT& point)
    x+=point.x
    y+=point.y

VOID CPos.operator += (const CPos& point)
    x+=point.x
    y+=point.y


VOID CPos.operator -= (const POINT& point)
    x-=point.x
    y-=point.y


VOID CPos.operator -= (const CPos& point)
    x-=point.x
    y-=point.y



const CPos CPos.operator + (const POINT& point)
    ptTemp: "CPos" = None
    ptTemp.SetPos(x+point.x,y+point.y)
    return ptTemp


const CPos CPos.operator + (const CPos& point)
    ptTemp: "CPos" = None
    ptTemp.SetPos(x+point.x,y+point.y)
    return ptTemp

const CPos CPos.operator - (const POINT& point)
    ptTemp: "CPos" = None
    ptTemp.SetPos(x-point.x,y-point.y)
    return ptTemp


const CPos CPos.operator - (const CPos& point)
    ptTemp: "CPos" = None
    ptTemp.SetPos(x-point.x,y-point.y)
    return ptTemp
