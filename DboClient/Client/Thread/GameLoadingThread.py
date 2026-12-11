# -*- coding: utf-8 -*-
"""
DboClient/Client/Thread/GameLoadingThread.py

Python module, lovingly hand-ported from `DboClient/Client/Thread/GameLoadingThread.cpp` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GameLoadingThread import *  # noqa: F403 (it is fine)

# core
from NtlLoadingController import *  # noqa: F403 (it is fine)

# simulation
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)

# client
from GameStage import *  # noqa: F403 (it is fine)


def __init__(self, pGameStage):
    m_pGameStage = pGameStage

    m_eGameLoadState = eGAME_LOAD_STATE_WAIT

    m_pDevice = 0

    CNtlLoadingController.GetInstance().Create()



    bThreadLoad = True

    if Logic_IsDevUser():
        pDevMasterInfo = API_GetSLDevMasterInformation()
        bThreadLoad = pDevMasterInfo.bThreadLoading

    if bThreadLoad:
        # Thread 시작
        Create()
        ResumeThread()
    else:
        ThreadCallBackFunc(None)

    # Give Thread a minimum amount of time to run
    Sleep( 10 )

def __del__(self):
    # Thread 종료
    Delete()

    CNtlLoadingController.GetInstance().Delete()

    m_pDevice = 0

def ThreadCallBackFunc(self, pParam) -> "int":
    SetLoadState( eGAME_LOAD_STATE_LOADING )

    if m_pGameStage:
        m_pGameStage.MutiThreadLoading()

    SetLoadState( eGAME_LOAD_STATE_LOADED )

    return RESULT_THREAD_SUCCESS


def GetLoadState(self) -> "CGameLoadingThread.eGAME_LOAD_STATE":
    eState: "eGAME_LOAD_STATE" = None

    m_clCSLoaded.Lock()
    eState = m_eGameLoadState
    m_clCSLoaded.Unlock()

    return eState

def SetLoadState(self, eState) -> None:
    m_clCSLoaded.Lock()
    m_eGameLoadState = eState
    m_clCSLoaded.Unlock()
