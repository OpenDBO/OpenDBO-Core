# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/NumberGui_Helper.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/NumberGui_Helper.cpp` (150 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from NumberGui_Helper import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# dbo
from NumberGui import *  # noqa: F403 (it is fine)


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_bFinish(TRUE)
    ,m_bPlay(False)
,m_pCallback(None)


def __del__(self):
    RemoveAll()

def Update(self, fElapsed) -> "VOID":
    if m_bFinish:
        return

    if not m_bPlay:
        return

    pZoomData = GetCurData()
    if not pZoomData:
        if m_pCallback:
            m_pCallback.Call()

        m_bFinish = True
        return

    pZoomData.fElapsed += fElapsed

    if pZoomData.fElapsed >= pZoomData.fRemainTime:
        pZoomData.fElapsed = pZoomData.fRemainTime
        pZoomData.bFinish = True


    fRate = pZoomData.fStartRate + (pZoomData.fEndRate - pZoomData.fStartRate) * (pZoomData.fElapsed / pZoomData.fRemainTime)
    pZoomData.pNumberGui.SetRate(fRate)

def Play(self, bPlay) -> "VOID":
    m_bPlay = bPlay

def Restart(self) -> "VOID":
    m_bFinish = False
    m_bPlay = False

    for each( sZoomData* pZoomData in m_listZoom )
        pZoomData.bFinish = False
        pZoomData.fElapsed = 0.

    m_itCur = m_listZoom.begin()

def AddNumberGui(self, pNumberGui, fStartRate, fEndRate, fRemainTime) -> "RwBool":
    if m_bPlay:
        return False

    if fStartRate == fEndRate:
        return False

    if not pNumberGui:
        return False

    if fStartRate < 0.:
        return False

    if fEndRate < 0.:
        return False


    pZoomData = NTL_NEW sZoomData

    pZoomData.bFinish = False
    pZoomData.fStartRate = fStartRate
    pZoomData.fEndRate = fEndRate
    pZoomData.fRemainTime = fRemainTime
    pZoomData.fElapsed = 0.
    pZoomData.pNumberGui = pNumberGui

    bEmpted = m_listZoom.empty()
    m_listZoom.push_back(pZoomData)

    if bEmpted:
        m_itCur = m_listZoom.begin()

    m_bFinish = False

    return True

def RemoveAll(self) -> "VOID":
    m_bPlay = False

    if m_pCallback:
        NTL_DELETE(m_pCallback)

    for each( sZoomData* pZoomData in m_listZoom )
        NTL_DELETE(pZoomData)
    m_listZoom.clear()

    m_itCur = m_listZoom.end()

def GetCurData(self) -> "CNumberGui_ZoomHelper.sZoomData":
    while m_itCur != m_listZoom.end():
        pZoomData = *m_itCur
        if not pZoomData.bFinish:
            return pZoomData

        m_itCur += 1

    return None

def IsFinish(self) -> "RwBool":
    return m_bFinish

def IsPlay(self) -> "RwBool":
    return m_bPlay
