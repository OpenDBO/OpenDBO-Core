# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GaugeAnimation.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/GaugeAnimation.cpp` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GaugeAnimation import *  # noqa: F403 (it is fine)

from gui_progressbar import *  # noqa: F403 (it is fine)
from GuiUtil import *  # noqa: F403 (it is fine)

GAUGE_SPEED = 30.0 // pixel per second

def __init__(self, arg1):
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Init(self, arg1) -> "VOID":
    m_fAnimationTime = 0.0
    m_fCurrentTime = 0.0
    m_fStartValue = 0.0
    m_fDestValue = 0.0
    m_fSpeed = GAUGE_SPEED

def Update(self, fElapsed, pGaugeComponent) -> "VOID":
    if m_fAnimationTime != 0.0:
        m_fCurrentTime += fElapsed

        fValue = gui.GetResultLineInterpolation( m_fCurrentTime, m_fAnimationTime, m_fStartValue, m_fDestValue )
        pGaugeComponent.SetPos( fValue )

        if m_fCurrentTime >= m_fAnimationTime:
            m_fAnimationTime = 0.0

def SetValue(self, nValue, nMaxValue, pGaugeComponent, bNoAnimation=False */) -> "VOID":
    if bNoAnimation:
        pGaugeComponent.SetPos( nValue )
        m_fAnimationTime = 0.0
        return

    nCurrentValue = pGaugeComponent.GetPos()

    if nCurrentValue == nValue:
        return

    m_fStartValue = nCurrentValue
    m_fDestValue = nValue
    m_fCurrentTime = 0.0
    fPixelPerValue = pGaugeComponent.GetWidth() / nMaxValue
    m_fAnimationTime = abs( m_fDestValue - m_fStartValue ) / m_fSpeed * fPixelPerValue
