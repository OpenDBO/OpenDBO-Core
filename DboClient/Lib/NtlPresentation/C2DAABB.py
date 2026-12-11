# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/C2DAABB.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/C2DAABB.cpp` (93 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from C2DAABB import *  # noqa: F403 (it is fine)


def __init__(self):
    m_Min.x = RwRealMAXVAL
    m_Min.y = RwRealMAXVAL
    m_Max.x = -RwRealMAXVAL
    m_Max.y = -RwRealMAXVAL

def __del__(self):
    pass  # TODO(snake): port the rest of this

def CollisionTest(self, _Pos) -> "RwBool":
    if (_Pos.x < m_Max.x and _Pos.y < m_Max.y) and (_Pos.x > m_Min.x and _Pos.y > m_Min.y):
        return True

    return False

def CollisionTest(self, _CompareAABB) -> "RwBool":
    BBSizeConvex: "RwV2d" = None
    BBSizeAdding: "RwV2d" = None

    BBSizeConvex.x = (_CompareAABB.m_Max.x > m_Max.x ? _CompareAABB.m_Max.x : m_Max.x) - (_CompareAABB.m_Min.x < m_Min.x ? _CompareAABB.m_Min.x : m_Min.x)
    BBSizeConvex.y = (_CompareAABB.m_Max.y > m_Max.y ? _CompareAABB.m_Max.y : m_Max.y) - (_CompareAABB.m_Min.y < m_Min.y ? _CompareAABB.m_Min.y : m_Min.y)
    BBSizeAdding.x = (_CompareAABB.m_Max.x - _CompareAABB.m_Min.x) + (m_Max.x - m_Min.x)
    BBSizeAdding.y = (_CompareAABB.m_Max.y - _CompareAABB.m_Min.y) + (m_Max.y - m_Min.y)

    if BBSizeConvex.x > BBSizeAdding.x:
        return False
    if BBSizeConvex.y > BBSizeAdding.y:
        return False

    return True

def SetNewMinMax(self, _Pos) -> "VOID":
    if m_Min.x > _Pos.x:
        m_Min.x = _Pos.x

    if m_Min.y > _Pos.y:
        m_Min.y = _Pos.y

    if m_Max.x < _Pos.x:
        m_Max.x = _Pos.x

    if m_Max.y < _Pos.y:
        m_Max.y = _Pos.y

    # make a rough convex
    m_Min.x += -0.1
    m_Min.y += -0.1
    m_Max.x += 0.1
    m_Max.y += 0.1

def SetNewMinMax(self, _Min, _Max) -> "VOID":
    if _Min.x < m_Min.x:
        m_Min.x = _Min.x

    if _Min.y < m_Min.y:
        m_Min.y = _Min.y

    if m_Max.x < _Max.x:
        m_Max.x = _Max.x

    if m_Max.y < _Max.y:
        m_Max.y = _Max.y
