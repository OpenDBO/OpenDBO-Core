# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFramework/NtlRender.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlFramework/NtlRender.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlRender.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 7. 14
# Abstract		: Main Render.
#
# 설명 :
#

# #ifndef __NTL_RENDER__  (preprocessor? i barely know her)
__NTL_RENDER__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSysEvent import *  # noqa: F403 (it is fine)

#
# \ingroup Client
# client의 rendering 객체에 system event를 보내는 객체이다.
# 모든 rendering 객체를 update 한다.
#

class CNtlRender:
    # private:  (we are all consenting adults here)

    self.m_bEnabled: "bool" = None

    self.m_fFreeElapsed: "float" = None
    /**< free sync tick*/

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    # CNtlRender 객체가 생성된 다음 곧바로 호출된다.
    def Create(self) -> "bool": ...

    # CNtlRender 객체가 해제되기 전에 바로 호출된다.
    def Destroy(self) -> None: ...

    #
    # \ingroup Client
    # client의 rendering 객체에 tick event를 보낸다.
    #
    def Update(self, fElapsed) -> None: ...

    # rendering enable 및 disable
    def SetEnabled(self, bEnabled) -> None: ...


def SetEnabled(self, bEnabled) -> None:
    m_bEnabled = bEnabled


# #endif
