# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCinematicGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCinematicGui.h` (110 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: NtlPLCinematicGui.h
# Desc: NtlPLCinematicGui. DTEditor에서의 사용을 위해 Client에서 이주해 옴.
#
# 2007.12.21 Peessi@hitel.net
#
# To Be Desired:
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __NTL_PL_CINEMATIC_GUI_H__  (preprocessor? i barely know her)
__NTL_PL_CINEMATIC_GUI_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from gui_precomp import *  # noqa: F403 (it is fine)
from NtlPLCinematicObject import *  # noqa: F403 (it is fine)

class CNtlPLLuaLinkedFlash(CNtlPLCinematicFlash):
    # public:  (we are all consenting adults here)
    class STATE(IntEnum):
        BEGIN = auto()
        PLAY = auto()
        END = auto()
        NONE = auto()

    def __init__(self, rtRect, pFilename, pParent, pEchoData, bUseTime, fLifeTime, fBeginAlphaTime=0.0, fEndAlphaTime=0.0, flagPlayTimeType=0): ...
    def __del__(self, arg1): ...

    def Update(self, fElapsedTime) -> "RwBool": ...

    # private:  (we are all consenting adults here)
    def BeginStateUpdate(self, fElapsedTime) -> "VOID": ...
    def PlayStateUpdate(self, fElapsedTime) -> "VOID": ...
    def EndStateUpdate(self, fElapsedTime) -> "VOID": ...

    def OnEndMovie(self, pComponent) -> "VOID": ...

    #gui::CSlot	m_slotMovieEnd;

    self.m_bUseTime: "RwBool" = None
    self.m_fLifeTime: "RwReal" = None  # m_bUseTime : True占싹띰옙 占쏙옙효
    self.m_fFlashMovieTime: "RwReal" = None  # m_bUseTime : False占싹띰옙 占쏙옙효

    self.m_fBeginAlphaTime: "RwReal" = None
    self.m_fPlayTime: "RwReal" = None
    self.m_fEndAlphaTime: "RwReal" = None

    self.m_fCurrentTime: "RwReal" = None

    self.m_flagPlayTimeType: "RwUInt32" = None
    self.m_pEchoData: "VOID" = None

    self.m_eState: "STATE" = None

class CNtlPLCinematicGui(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class CINEMATICSTATE(IntEnum):
        CINEMATIC_STATE_NONE = auto()
        CINEMATIC_STATE_BEGIN = auto()
        CINEMATIC_STATE_END = auto()
        CINEMATIC_STATE_IDLE = auto()
    class BALLOONSTATE(IntEnum):
        BALLOON_STATE_NONE = auto()
        BALLOON_STATE_BEGIN = auto()
        BALLOON_STATE_END = auto()
        BALLOON_STATE_TEXTAPPEAR = auto()
        BALLOON_STATE_IDLE = auto()
    class OBJECT(IntEnum):
        CINEMATIC = 0x01
        BALLOON = 0x02
        FLASH = 0x04
        ALL = CINEMATIC | BALLOON | FLASH

    #! Constructor & Destructor
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def StateUpdate(self, uiElapsedTime) -> "INT": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    #! Implement
    def SetCinematicViewShow(self, bShow) -> "VOID": ...
    def SetCinematicBalloon(self, pData) -> "VOID": ...
    def SetCinematicFlash(self, pData) -> "VOID": ...

    def SetCinematicState(self, eState) -> "VOID": ...
    def SetBalloonState(self, eState) -> "VOID": ...


    def CinematicDirection(self, arg1) -> "VOID": ...
    def BalloonDirection(self, fElapsedTime) -> "VOID": ...

    def IsStateNone(self, flagObject) -> "RwBool": ...
    def CloseCinematic(self, arg1) -> "VOID": ...

    #! CallBack
    def OnMouseDown(self, key) -> "VOID": ...

    # protected:  (we are all consenting adults here)

    @abstractmethod
    def SkipCinematics(self, hPc) -> None: ...

    # protected:  (we are all consenting adults here)

    self.m_slotOnMouseDown: "gui.CSlot" = None

    #! Variable
    self.m_eCinematicState: "CINEMATICSTATE" = None
    self.m_eBalloonState: "BALLOONSTATE" = None

    self.m_fBalloonTime: "RwReal" = None

    self.m_pCinematicObject: "CNtlPLCinematicObject" = None

# #endif
