# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CinematicGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/CinematicGui.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: CinematicGui.h
# Desc: CinematicGui
#
# 2007.8.3 Peessi@hitel.net
#
# To Be Desired:
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __CINEMATIC_GUI_H__  (preprocessor? i barely know her)
__CINEMATIC_GUI_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from gui_precomp import *  # noqa: F403 (it is fine)
from NtlPLCinematicGui import *  # noqa: F403 (it is fine)

class CCinematicGui(CNtlPLCinematicGui):

    # protected:  (we are all consenting adults here)
    #! Implement
    def SetCinematicBalloon(self, pData) -> "VOID": ...
    #VOID	SetCinematicFlash( void* pData );

    def SetCinematicState(self, eState) -> "VOID": ...
    def SetBalloonState(self, eState) -> "VOID": ...

    def SkipCinematics(self, hPc) -> None: ...

    # private:  (we are all consenting adults here)

    def SetSkipAble(self, bFlag) -> None: ...



# #endif//__QUEST_NARRATION_GUI_H__
