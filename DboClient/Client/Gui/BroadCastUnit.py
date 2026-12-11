# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/BroadCastUnit.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/BroadCastUnit.cpp` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from BroadCastUnit import *  # noqa: F403 (it is fine)

def __init__(self):
    m_byMsgType = INVALID_BYTE

def __init__(self, byMsgType, vecMsgData):
    m_byMsgType = byMsgType
    m_vecMsgDataList = vecMsgData

def __init__(self, unit):
    m_byMsgType = unit.m_byMsgType

    it = unit.m_vecMsgDataList.begin()
    while it != unit.m_vecMsgDataList.end():
        data: "sBROAD_MSG_DATA" = None
        data.eUIDirType = (*it).eUIDirType
        data.eUIShowHideType = (*it).eUIShowHideType
        data.eUIBalloonShapeType = (*it).eUIBalloonShapeType
        data.eUISpeechDirType = (*it).eUISpeechDirType
        data.eOwnerCondition = (*it).eOwnerCondition
        data.eOwnerType = (*it).eOwnerType
        data.uiOwnerTblIdx = (*it).uiOwnerTblIdx
        data.wstrSpeech = (*it).wstrSpeech
        data.fDisplayTime = (*it).fDisplayTime

        m_vecMsgDataList.push_back( data )

        it += 1

def __del__(self):
    pass  # TODO(snake): port the rest of this


def SetData(self, byMsgType, vecMsgData) -> "VOID":
    m_byMsgType = byMsgType

    m_vecMsgDataList.clear()
    it = vecMsgData.begin()
    while it != vecMsgData.end():
        data: "sBROAD_MSG_DATA" = None
        data.eUIDirType = (*it).eUIDirType
        data.eUIShowHideType = (*it).eUIShowHideType
        data.eUIBalloonShapeType = (*it).eUIBalloonShapeType
        data.eUISpeechDirType = (*it).eUISpeechDirType
        data.eOwnerCondition = (*it).eOwnerCondition
        data.eOwnerType = (*it).eOwnerType
        data.uiOwnerTblIdx = (*it).uiOwnerTblIdx
        data.wstrSpeech = (*it).wstrSpeech
        data.fDisplayTime = (*it).fDisplayTime

        m_vecMsgDataList.push_back( data )

        it += 1
