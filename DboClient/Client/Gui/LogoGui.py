# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/LogoGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/LogoGui.cpp` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from LogoGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from LoginStageState import *  # noqa: F403 (it is fine)
from MoviePlayer import *  # noqa: F403 (it is fine)
from DboApplication import *  # noqa: F403 (it is fine)


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION( "CLogoGui::Create" )

    CRectangle rect(0, 0, 0, 0)

    m_pThis = NTL_NEW gui.CDialog( rect, CNtlPLGuiManager.GetInstance().GetGuiManager(), GetNtlGuiManager().GetSurfaceManager() )

    LinkMsg(g_EventLogInStageStateEnter)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CLogoGui::Destroy")

    UnLinkMsg(g_EventLogInStageStateEnter)

    NTL_RETURNVOID()

def CallBackMoviePlayStop(self) -> "int":
    CDboEventGenerator.LoginEvent(LOGIN_EVENT_FINISH_LOGO_PLAY)
    return True

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CLogoGui::HandleEvents")

    if msg.Id == g_EventLogInStageStateEnter:
        pEvent = SDboEventLogInStageStateEnter(msg.pData)

        if pEvent.byState == LOGIN_STATE_LOGO:
            if GetMoviePlayer().Play(dLOGO_MOVIE, MOVIE_SIZE_RATIO_FULL):
                Logic_SetOptionMoviePlay()
                GetMoviePlayer().SetCallBack(self, CLogoGui.CallBackMoviePlayStop)
            else:
                CallBackMoviePlayStop()

    NTL_RETURNVOID()
