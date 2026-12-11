# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLEventSys.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLEventSys.cpp` (128 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLEventSys.cpp
* Author :
    pass  # TODO(snake): port the rest of this
* Copyright : (주) NTL
* Date :
    pass  # TODO(snake): port the rest of this
* Abstract :
    pass  # TODO(snake): port the rest of this
*****************************************************************************
* Desc :
    pass  # TODO(snake): port the rest of this
*
*****************************************************************************/

from stdafx import *  # noqa: F403 (it is fine)
from DLEventSys import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CDLEventSys
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    Delete()

def Create(self) -> "bool":
    Delete()

    return True

def Delete(self) -> None:
    m_defCalleeList.clear()

    if not m_defPostMsgDataList.empty():
        itPostMsgData = m_defPostMsgDataList.begin()

        while True:  # was: for(; itPostMsgData != m_defPostMsgDataList.end();)  TODO(snake): figure out what this loop does
            sMsgData = *itPostMsgData

            if sMsgData.pData:
                del sMsgData.pData

        m_defPostMsgDataList.clear()

def Update(self) -> None:
    if not m_defPostMsgDataList.empty():
        itPostMsgData = m_defPostMsgDataList.begin()

        while True:  # was: for(; itPostMsgData != m_defPostMsgDataList.end();)  TODO(snake): figure out what this loop does
            sMsgData = *itPostMsgData

            itCallee = m_defCalleeList.begin()

            while True:  # was: for(; itCallee != m_defCalleeList.end(); ++itCallee)  TODO(snake): figure out what this loop does
                pCallee = *itCallee

                pCallee.DLMessageProc( sMsgData.eMsg, sMsgData.pData )

            if sMsgData.pData:
                del sMsgData.pData

            itPostMsgData = m_defPostMsgDataList.erase( itPostMsgData )

def Attach(self, pCallee) -> None:
    m_defCalleeList.push_back( pCallee )

def Detach(self, pCallee) -> None:
    it = m_defCalleeList.begin()

    while True:  # was: for(; it != m_defCalleeList.end();)  TODO(snake): figure out what this loop does
        if (void*)*it == pCallee:
            it = m_defCalleeList.erase( it )
        else:
            it += 1

def SendEvent(self, eMsg, pData) -> None:
    it = m_defCalleeList.begin()

    while True:  # was: for(; it != m_defCalleeList.end(); ++it)  TODO(snake): figure out what this loop does
        pCallee = *it

        pCallee.DLMessageProc( eMsg, pData )

def PostEvent(self, eMsg, pData) -> None:
    sPostMsgData: "sPOST_MSG_DATA" = None

    sPostMsgData.eMsg = eMsg
    sPostMsgData.pData = pData.Clone()

    m_defPostMsgDataList.push_back( sPostMsgData )
