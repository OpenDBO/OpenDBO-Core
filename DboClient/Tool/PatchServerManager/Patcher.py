# -*- coding: utf-8 -*-
"""
DboClient/Tool/PatchServerManager/Patcher.py

Python module, lovingly hand-ported from `DboClient/Tool/PatchServerManager/Patcher.cpp` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: Patcher.cpp
# Author		:
# Copyright		: (주)NTL
# Date			:
# Abstract		:
#
# Desc         : Patch Data를 Patch를 한다. ( Download가 아님 )
#


from StdAfx import *  # noqa: F403 (it is fine)
from Patcher import *  # noqa: F403 (it is fine)
from PatchServerManager import *  # noqa: F403 (it is fine)
from Log import *  # noqa: F403 (it is fine)
from EventDef import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CPatcher
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def DoPatch(self, strFullPatchFileName, strDestPatchPath) -> "bool":
    szDestPatchPath = [None] * 4096  # was char[4096]
    if 0 == .WideCharToMultiByte( GetACP(), CP_ACP, strDestPatchPath, -1, szDestPatchPath, 4096, None, None ):
        return False

    szFullPatchFileName = [None] * 4096  # was char[4096]
    if 0 == .WideCharToMultiByte( GetACP(), CP_ACP, strFullPatchFileName, -1, szFullPatchFileName, 4096, None, None ):
        return False

    szCmdLine = [None] * 1024  # was char[1024]
    sprintf_s( szCmdLine, "\"%s\" \"%s\" -i", szFullPatchFileName, szDestPatchPath )

    uiRetVal = RTPatchApply32( szCmdLine, CPatcher.CallBack, True )

    if 0 != uiRetVal:
        return False

    return True


def CallBack(self, Id, lpParm) -> "LPVOID":
    # Patch message 처리
    lpRetVal = ""

    match Id:
        case 1:  # Warning message header
            case 2:  # Warning message text
                case 3:  # Error message header
                    case 4:  # Error message text
                        pstrMsg = lpParm
                        szMessage = [None] * 4096  # was TCHAR[4096]
                        .MultiByteToWideChar( CP_ACP, 0, pstrMsg, -1, szMessage, 4096 )

                        LOG_ERROR( _T("RT patch process is failed. ") << szMessage )
        break

        case 7:  # File Patch Start
            pstrMsg = lpParm
            szMessage = [None] * 4096  # was TCHAR[4096]
            .MultiByteToWideChar( CP_ACP, 0, pstrMsg, -1, szMessage, 4096 )

            sEvtData: "sPATCH_START_NFY" = None
            sEvtData.bBreak = False
            sEvtData.strPatchFileName = szMessage
            theApp.GetEventSys().SendEvent( eEVENT_PATCH_START_NFY, sEvtData )

            if sEvtData.bBreak:
                return None
        break

    return lpRetVal
