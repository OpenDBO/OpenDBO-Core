# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFramework/NtlStage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlFramework/NtlStage.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlStage.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 7. 14
# Abstract		: Stage.
#
# Desc         :
#


# #ifndef __NTL_STAGE__  (preprocessor? i barely know her)
__NTL_STAGE__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSysEvent import *  # noqa: F403 (it is fine)

#
# \ingroup Client
# client 모든 객체를 게임 상태 단위 별로 그룹하여 정보를 가지고 있는 base class이다.
# MMORPG에서는 Login Stage, Lobby Stage, Character Create Stage, Character Select Stage, Game Stage등등 존재할 수 있다.

class CNtlStage:
    # private:  (we are all consenting adults here)

    self.m_strName: "str" = None

    # public:  (we are all consenting adults here)

    def __init__(self, pStageName): ...
    def __del__(self): ...

    # stage 객체가 생성된 다음 곧바로 호출된다. 이는 하위 객체에서 상속받아 적절한 처리를 한다.
    def Create(self) -> "bool": ...

    # stage 객체가 삭제되기 전에 호출된다. 이는 하위 객체에서 상속받아 적절한 처리를 한다.
    def Destroy(self) -> None: ...

    def PostRender(self) -> None: ...

    # stage name을 얻어온다.
    def GetName(self) -> "char": ...


def GetName(self) -> "char":
    return m_strName.c_str()

# #endif
