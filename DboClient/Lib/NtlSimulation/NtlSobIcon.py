# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobIcon.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobIcon.cpp` (116 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobIcon import *  # noqa: F403 (it is fine)

# presentation
from gui_texturemanager import *  # noqa: F403 (it is fine)

# simulation
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)

RwReal CNtlSobIcon.m_fCollingUpdateFactor = 1.0

def __init__(self):
    m_pSobObj = None
    m_pImage = None

    m_byIconState = ICON_STATE_NOTUSEABLE
    m_fCoolTime = 0.0
    m_fMaxCoolTime = 0.0
    m_wErrorMsg = 0

def __del__(self):
    if m_pImage:
        g_TextureMgr.DeleteTexture(gui.CTexture(m_pImage))
        m_pImage = None

def SetSobObj(self, pSobObj) -> None:
    m_pSobObj = pSobObj

def CreateImage(self, pFileName) -> None:
    if m_pImage:
        g_TextureMgr.DeleteTexture(gui.CTexture(m_pImage))
        m_pImage = None

    buf = "icon\\"
    buf += pFileName

    m_pImage = void(g_TextureMgr.CreateTexture(buf.c_str()))

    if not m_pImage:
        m_pImage = void(g_TextureMgr.CreateTexture("icon\\DEF_NTL_ICO.png"))

def Update(self, fElapsed) -> None:
    if Logic_IsCoolTimeUpdate( CNtlSobActor( GetNtlSLGlobal().GetSobAvatar() ) ):
        if m_byIconState == ICON_STATE_COOLING:
            m_fCoolTime += fElapsed*m_fCollingUpdateFactor

            if m_fCoolTime >= m_fMaxCoolTime:
                m_fCoolTime = 0

                GetNtlSobManager().RemoveUpdateQueue( m_pSobObj )

                SetIconState(ICON_STATE_USEABLE)

def SetIconState(self, byIconState, fCoolTIme=0.0 */) -> None:
    if byIconState == ICON_STATE_USEABLE:
        if m_byIconState == ICON_STATE_COOLING:
            CNtlSLEventGenerator.SobCooling( GetSobObj().GetSerialID(), False )
    elif byIconState == ICON_STATE_COOLING:
        m_fCoolTime = fCoolTIme

        GetNtlSobManager().AddUpdate( m_pSobObj )
        CNtlSLEventGenerator.SobCooling( GetSobObj().GetSerialID(), True )
    elif byIconState == ICON_STATE_DISABLED:
        GetNtlSobManager().RemoveUpdateQueue(m_pSobObj)
        CNtlSLEventGenerator.SobCooling(GetSobObj().GetSerialID(), False)

    m_byIconState = byIconState

def SetIconState(self, byIconState, fMaxCoolTime, fCoolTime) -> None:
    m_fMaxCoolTime = fMaxCoolTime

    SetIconState( byIconState, fCoolTime )


def SetCoolingUpdateFactor(self, fFactor) -> None:
    m_fCollingUpdateFactor = fFactor
