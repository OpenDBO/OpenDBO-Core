# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLStateSys.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLStateSys.cpp` (136 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLStateSys.cpp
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
from DLStateSys import *  # noqa: F403 (it is fine)
from DLState import *  # noqa: F403 (it is fine)
from DLUtility import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CDLStateSys
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_pCurState = None

def __del__(self):
    Delete()

def Create(self) -> "bool":
    m_pCurState = CDLStateFactory.CreateState( eDL_STATE_START )

    if None == m_pCurState:
        return False

    m_pCurState.Enter()

    return True

def Delete(self) -> None:
    if m_pCurState:
        m_pCurState.Exit()

        del m_pCurState
        m_pCurState = None

def Update(self) -> None:
    bFinish = False

    if m_pCurState:
        eResult = m_pCurState.GetStateResult()

        match eResult:
            case eDL_CMD_RESULT_CONTINUE:
                m_pCurState.Update()
            break

            case eDL_CMD_RESULT_FINISH:
                pStateTransData = m_pCurState.GetStateTransData()

                m_pCurState.Exit()

                pNextState = CDLStateFactory.CreateState( m_pCurState.GetNextState() )

                del m_pCurState

                m_pCurState = pNextState

                if m_pCurState:
                    m_pCurState.SetStateTransData( pStateTransData )

                    m_pCurState.Enter()
                else:
                    bFinish = True
            break

            case _:
                if m_pCurState:
                    m_pCurState.Exit()

                    del m_pCurState

                    m_pCurState = None

                bFinish = True
            break
    else:
        bFinish = True

    if bFinish:
        .PostMessage( None, WM_QUIT, None, None )

def DLMessageProc(self, eMsg, pData) -> None:
    if m_pCurState:
        m_pCurState.DLMessageProc( eMsg, pData )
