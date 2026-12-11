# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobEventObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobEventObject.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobEventObject.h
# Author		: agebreak
# Copyright	: (주)NTL
# Date			: 2007. 9. 4
# Abstract		: Simulation Event object
#
# Desc         : Trigger Object 외의 특별한 Event를 가지는 오브젝트를 생성한다.
# (예. 이정표 - 포커싱될때 UI를 표시)
# 서버와 동기화 되지 않고 클라이언트 표시에만 사용한다.

# pragma once: Python only imports a module once, so this is now a feature

from NtlSobActor import *  # noqa: F403 (it is fine)


class CNtlSobEventObject(CNtlSobActor):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...

    # protected:  (we are all consenting adults here)
