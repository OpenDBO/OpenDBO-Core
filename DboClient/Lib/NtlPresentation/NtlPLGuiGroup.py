# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLGuiGroup.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLGuiGroup.cpp` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLGuiGroup import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLSceneChangerGui import *  # noqa: F403 (it is fine)
from NtlPLCinematicObject import *  # noqa: F403 (it is fine)
from NtlPLProfilerGui import *  # noqa: F403 (it is fine)
from NtlPLChatBalloonManager import *  # noqa: F403 (it is fine)


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pSceneChanger(NULL)
    ,m_pProfilerGui(None)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlPLGuiGroup::Create")

    CNtlPLBalloonManager.CreateInstance()

    # SceneChanger
    m_pSceneChanger = NTL_NEW CNtlPLSceneChangerGui("SceneChange")
    if not m_pSceneChanger.Create():
        m_pSceneChanger.Destroy()
        NTL_DELETE(m_pSceneChanger)
        NTL_RETURN(False)
    CNtlPLGuiManager.GetInstance().AddGui(m_pSceneChanger)

    m_pProfilerGui = NTL_NEW CNtlPLProfilerGui("ProfilerGui")
    if not m_pProfilerGui.Create():
        m_pProfilerGui.Destroy()
        NTL_DELETE(m_pProfilerGui)
        NTL_RETURN(False)
    CNtlPLGuiManager.GetInstance().AddGui(m_pProfilerGui)

    # Cinematic Object
    CNtlPLCinematicObject.CreateInstance()

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLGuiGroup::Destroy")

    if m_pSceneChanger:
        CNtlPLGuiManager.GetInstance().RemoveGui(m_pSceneChanger)
        m_pSceneChanger.Destroy()
        NTL_DELETE(m_pSceneChanger)

    if m_pProfilerGui:
        CNtlPLGuiManager.GetInstance().RemoveGui(m_pProfilerGui)
        m_pProfilerGui.Destroy()
        NTL_DELETE(m_pProfilerGui)

    CNtlPLCinematicObject.DeleteInstance()

    CNtlPLBalloonManager.DeleteInstance()

    NTL_RETURNVOID()
