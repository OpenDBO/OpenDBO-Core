# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/CinematicGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/CinematicGui.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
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

    # the editor has no player to skip the cinematic for
    def SkipCinematics(self, hPc) -> None:
        pass

# #endif//__QUEST_NARRATION_GUI_H__
