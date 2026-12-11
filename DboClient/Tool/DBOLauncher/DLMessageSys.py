# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/DLMessageSys.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncher/DLMessageSys.cpp` (124 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DLMessageSys.cpp
# Author		:
# Copyright		: (주) NTL
# Date			:
# Abstract		:
#
# Desc          :
#

from stdafx import *  # noqa: F403 (it is fine)
from DLMessageSys import *  # noqa: F403 (it is fine)
from DLMessageImp import *  # noqa: F403 (it is fine)
from DLUtility import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CDLMessageSys
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_pMsgFinder = None

def __del__(self):
    Delete()

def Create(self) -> "bool":
    Delete()

    match GetLanguageType():
        case eDL_LANGUAGE_TYPE_KOR:
            m_pMsgFinder = CDLMsgFinder_KOR

            if None == m_pMsgFinder:
                return False
        break

        case eDL_LANGUAGE_TYPE_JPN:
            m_pMsgFinder = CDLMsgFinder_JPN

            if None == m_pMsgFinder:
                return False
        break

        case _:
            m_pMsgFinder = CDLMsgFinder_ENG

            if None == m_pMsgFinder:
                return False
        break

    return m_pMsgFinder.Create()

def Delete(self) -> None:
    if m_pMsgFinder:
        del m_pMsgFinder
        m_pMsgFinder = None

def DLMessageProc(self, eMsg, pData) -> None:
    if eDL_EVENT_OUTPUT_MESSAGE_TO_USER == eMsg:
        pEvtData = pData

        if m_pMsgFinder:
            strMsg = m_pMsgFinder.FindString( pEvtData.uiMsgID )

            AfxMessageBox( strMsg )
    elif eDL_EVENT_OUTPUT_MESSAGE_FOR_DEBUG == eMsg:
        pEvtData = pData

        sTime: "SYSTEMTIME" = None
        GetLocalTime( sTime )

        strTime: "CString" = None
        strTime.Format( _T( "[Year:%d, Month:%d, Day:%d, Hour:%d, Minute:%d, Second:%d]\t" ), sTime.wYear, sTime.wMonth, sTime.wDay, sTime.wHour, sTime.wMinute, sTime.wSecond )

        strMsg = strTime
        strMsg += pEvtData.strMsg
        strMsg += _T( "\n\n" )

        cLogFile: "CStdioFile" = None

        if cLogFile.Open( DL_LOG_FILE_NAME, CFile.modeCreate|CFile.modeNoTruncate|CFile.modeWrite ):
            cLogFile.SeekToEnd()
            cLogFile.WriteString( strMsg )
