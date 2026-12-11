# -*- coding: utf-8 -*-
"""
DboClient/Tool/SimplePatcher/Patcher.py

Python module, lovingly hand-ported from `DboClient/Tool/SimplePatcher/Patcher.cpp` (158 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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
from SimplePatcherDlg import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CPatcher
#
#////////////////////////////////////////////////////////////////////////


bool CPatcher.s_bCancelPatch = False


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoPatch(self, strDestPatchPath, strCurFullPatchFileName) -> "bool":
    szDestPatchPath = [None] * 4096  # was char[4096]
    if 0 == .WideCharToMultiByte( GetACP(), CP_ACP, strDestPatchPath, -1, szDestPatchPath, 4096, None, None ):
        return False

    szCurFullPatchFileName = [None] * 4096  # was char[4096]
    if 0 == .WideCharToMultiByte( GetACP(), CP_ACP, strCurFullPatchFileName, -1, szCurFullPatchFileName, 4096, None, None ):
        return False

    szCmdLine = [None] * 1024  # was char[1024]
    sprintf_s( szCmdLine, "\"%s\" \"%s\" -i", szCurFullPatchFileName, szDestPatchPath )

    uiRetVal = RTPatchApply32( szCmdLine, CPatcher.CallBack, True )

    # Success
    if 0 == uiRetVal:
        return True
    # User Abort
    elif 0x8001 == uiRetVal:
        return False
    # Error
    else:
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
                        .MessageBoxA( None, pstrMsg, "Error", MB_OK )
        break

        case 5:  # Percent complete this file
        break

        case 6:  # Number of files to patch
            pDlg = AfxGetMainWnd()
            pDlg.PatchBegin( *lpParm )
        break

        case 7:  # File Patch Start
            pDlg = AfxGetMainWnd()
            pDlg.PatchUpdate()
        break

        case 8:  # Current file patch complete
            pDlg = AfxGetMainWnd()
            pDlg.PatchEnd()
        break

        case 9:  # Progress message
        break

        case _:
            pass  # TODO(snake): port the rest of this
        break

    # 취소 처리
    if CPatcher.s_bCancelPatch:
        return None

    # Window message 처리

    bContinue = True
    msg: "MSG" = None

    while bContinue:
        if PeekMessage( msg, None, 0, 0, PM_REMOVE ) != 0:
            TranslateMessage( msg )
            DispatchMessage( msg )
        else:
            bContinue = False

    return lpRetVal
