# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/RankBoardCommon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/RankBoardCommon.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: RankBoardCommon.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2007. 12. 14
# Abstract		: DBO Rank Board GUI 공통
#
# Desc         :
#

# #ifndef __RANKBOARDCOMMON_H__  (preprocessor? i barely know her)
__RANKBOARDCOMMON_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlRankBattle import *  # noqa: F403 (it is fine)

# 보드의 타입들
class eBoardType(IntEnum):
    eBOARD_RANKBATTLE = 0  # RankBattle Board
    #eBOARD_TMQ,									// TMQ Board
    eBOARD_NUMS = auto()
    eBOARD_INVALID = eBOARD_NUMS

# RankBoard Common Define
dRANKBOARD_COMMON_ENABLE_IDLE = (DBO_RANKBATTLE_RANK_REQUEST_TERM*0.001)// 한번의 패킷 전송 후에 입력이 될 수 있는 시간

# RankBoard Size
dRANKBOARD_DIALOG_WIDTH = 631 // Dialog Width
dRANKBOARD_DIALOG_HEIGHT = 358 // Dialog Height


CRankBoardGui = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup client
# \brief Base class (Board)
class CBoard:
    # public:  (we are all consenting adults here)
    def __init__(self, eBOARD_INVALID):
        pass
    def __del__(self):
        pass

    def GetType(self) -> "eBoardType":
        return m_eBoardType

    # abstract
    @abstractmethod
    def Create(self, eType, pParent) -> None: ...
    @abstractmethod
    def Destroy(self) -> None: ...

    @abstractmethod
    def Show(self, bShow=True) -> None: ...
    @abstractmethod
    def Enable(self, bEnable=True) -> None: ...

    # Remove
    @abstractmethod
    def CurrentPage(self) -> None: ...
    @abstractmethod
    def MessageProc(self, msg) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_eBoardType: "eBoardType" = None

# #endif//__RANKBOARDCOMMON_H_
