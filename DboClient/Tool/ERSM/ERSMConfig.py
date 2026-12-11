# -*- coding: utf-8 -*-
"""
DboClient/Tool/ERSM/ERSMConfig.py

Python module, lovingly hand-ported from `DboClient/Tool/ERSM/ERSMConfig.cpp` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from ERSMConfig import *  # noqa: F403 (it is fine)
from ERSMDef import *  # noqa: F403 (it is fine)

def __init__(self):
    m_nRunTime = 30  #/< 디폴트 30분
    m_nSMTPRunTime = 3 * 60  #/< 디폴트 3시간

def __del__(self):
    pass  # TODO(snake): port the rest of this

def ReadConfig(self, strFileName) -> "bool":
    if strFileName.empty():
        return False

    Create()

    if not Load(CCAST<char*>(strFileName.c_str())):
        return False

    strRoot = "ERSM_CONFIG/"
    strElemERSFolder = strRoot + "ERS_FOLDER"
    strElemERSMRuntime = strRoot + "ERSM_RUNTIME"
    steElemSMTPServer = strRoot + "SMTP_SERVER"
    strElemSMTPID = strRoot + "SMTP_ID"
    strElemSMTPPASS = strRoot + "SMTP_PASSWORD"
    strElemSMTPRunTime = strRoot + "SMTP_RUNTIME"
    strElemSender = strRoot + "SMTP_SENDER"

    szFolder = [0,]
    szRunTime = [0,]
    szSMTPServer = [0,]
    szSMTPID = [0,]
    szSMTPPASS = [0,]
    szSMTPRuntime = [0,]
    szSMTPSender = [0,]

    GetDataWithXPath(CCAST<char*>(strElemERSFolder.c_str()), szFolder, len(szFolder))
    GetDataWithXPath(CCAST<char*>(strElemERSMRuntime.c_str()), szRunTime, len(szRunTime))
    GetDataWithXPath(CCAST<char*>(strElemSMTPID.c_str()), szSMTPID, len(szSMTPID))
    GetDataWithXPath(CCAST<char*>(strElemSMTPPASS.c_str()), szSMTPPASS, len(szSMTPPASS))
    GetDataWithXPath(CCAST<char*>(strElemSMTPRunTime.c_str()), szSMTPRuntime, len(szSMTPRuntime))
    GetDataWithXPath(CCAST<char*>(strElemSender.c_str()), szSMTPSender, len(szSMTPSender))

    m_strERSFolder = szFolder
    m_nRunTime = atoi(szRunTime)
    m_strSMTPServerIP = szSMTPServer
    m_strSMTPID = szSMTPID
    m_strSMTPPass = szSMTPPASS
    m_nSMTPRunTime = atoi(szSMTPRuntime)
    m_strSMTPSender = szSMTPSender

    return True
