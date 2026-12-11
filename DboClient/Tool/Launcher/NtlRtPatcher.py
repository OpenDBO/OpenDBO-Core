# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/NtlRtPatcher.py

Python module, lovingly hand-ported from `DboClient/Tool/Launcher/NtlRtPatcher.cpp` (144 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NtlRtPatcher import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def CallBack(Id, Parm) -> "LPVOID CALLBACK": ...

def DoAction(self, pszDestPatchPath, pszCurFullPathFileName) -> "BOOL":
    pszDestPatchFullPath = [None] * 1024  # was char[1024]

    GetCurrentDirectory(len(pszDestPatchFullPath), pszDestPatchFullPath)
    strcat_s(pszDestPatchFullPath, pszDestPatchPath)

    pszCmdLine = [None] * 1024  # was char[1024]
    sprintf_s(pszCmdLine, "\"%s\" \"%s\" -i", pszCurFullPathFileName, pszDestPatchFullPath)

    SetActive(True)
    nRetVal = RTPatchApply32( pszCmdLine, CallBack, True )
    SetActive(False)

    #Success
    if nRetVal == 0:
        return True
    #User Abort
    elif nRetVal == 0x8001:
        SetPendingDestroy(True)
        #CNtlRtPatcher::GetInstance()->SendEvent(EVENT_PH_PENDING_DESTROY, NULL);
        return True
    #Error
    else:
        #ASSERT(0);
        OutputDebugString("RtPatch File Patch중 Rrror")
        return False

    return True

def CallBack(Id, Parm) -> "LPVOID CALLBACK":
    RetVal: "LPVOID" = None
    RetVal = ""

    match Id:
        case 1:  #Warning message header
            sTextMsg: "EventPHTextMsg" = None
            sTextMsg.pszMessage = Parm
            CNtlRtPatcher.GetInstance().SendEvent(EVENT_PH_RT_WARNING_MESSAGE_HEADER, sTextMsg)
            break

        case 2:  #Warning message text
            sTextMsg: "EventPHTextMsg" = None
            sTextMsg.pszMessage = Parm
            CNtlRtPatcher.GetInstance().SendEvent(EVENT_PH_RT_WARNING_MESSAGE_TEXT, sTextMsg)
            break

        case 3:  #Error message header
            sTextMsg: "EventPHTextMsg" = None
            sTextMsg.pszMessage = Parm
            CNtlRtPatcher.GetInstance().SendEvent(EVENT_PH_RT_ERROR_MESSAGE_HEADER, sTextMsg)
            break

        case 4:  #Error message text
            sTextMsg: "EventPHTextMsg" = None
            sTextMsg.pszMessage = Parm
            CNtlRtPatcher.GetInstance().SendEvent(EVENT_PH_RT_ERROR_MESSAGE_TEXT, sTextMsg)
            break

        case 5:  #% complete this file
            sCompleteThisFileMsg: "EventPHCompleteThisFileMsg" = None
            sCompleteThisFileMsg.uiComplete = (((0xffff & *(Parm))*100)/0x8000)
            CNtlRtPatcher.GetInstance().SendEvent(EVENT_PH_RT_COMPLETE_THIS_FILE, sCompleteThisFileMsg)
            break

        case 6:  #Number of files to patch
            sNumberOfFilesMsg: "EventPHNumberOfFilesMsg" = None
            sNumberOfFilesMsg.nNumberOfFiles = *Parm
            CNtlRtPatcher.GetInstance().SendEvent(EVENT_PH_RT_NUMBER_OF_FILES, sNumberOfFilesMsg)
            break

        case 7:  #File Patch Start
            sTextMsg: "EventPHTextMsg" = None
            sTextMsg.pszMessage = Parm
            CNtlRtPatcher.GetInstance().SendEvent(EVENT_PH_RT_FILE_PATCH_START, sTextMsg)
            break

        case 8:  #Current file patch complete
            CNtlRtPatcher.GetInstance().SendEvent(EVENT_PH_RT_CURRENT_FILE_PATCH_COMPLETE, None)
            break


        case 9:  #Progress message
            #CNtlRtPatcher::GetInstance()->SendEvent(EVENT_PH_RT_CURRENT_FILE_PATCH_COMPLETE, NULL);
            i = 0
            break


        case _:
            break

    CNtlRtPatcher.GetInstance().SendEvent(EVENT_PH_DEFAULT_MSG_PUMP, None)

    #Abort일 경우 종료를 한다.
    if CNtlRtPatcher.GetInstance().GetAbort():
        return None

    return (RetVal)
