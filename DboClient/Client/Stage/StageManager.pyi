# -*- coding: utf-8 -*-
"""
DboClient/Client/Stage/StageManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Stage/StageManager.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlStageManager.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 7. 15
# Abstract		: DBO Stage Manager.
#
# Desc         :
#

# #ifndef __STAGE_MANAGER__  (preprocessor? i barely know her)
__STAGE_MANAGER__ = True

from NtlStageManager import *  # noqa: F403 (it is fine)


#
# \ingroup Client
# DBO에서 사용되는 Stage Manager 객체이며, CNtlStageManager class를 상속받는다.
# 여기에는 실제 사용된 stage를 생성하는 부분이 존재한다.
#
class CStageManager(CNtlStageManager):
    # private:  (we are all consenting adults here)

    self.m_pInstance: "CStageManager" = None

    # protected:  (we are all consenting adults here)

    #
    #
    # \return stage name에 해당하는 stage를 생성하여 리턴한다.
    def CreateStage(self, pStageName) -> "CNtlStage": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CStageManager": ...

    def Create(self) -> "bool": ...
    def Destroy(self) -> None: ...

# #endif
