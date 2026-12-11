# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActOPCam.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActOPCam.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTOPCAM_H_  (preprocessor? i barely know her)
_DBO_TSACTOPCAM_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Operation camera action
# 용도 : Client quest, client trigger
# 설명 : 클라이언트 전용으로 사용되는 카메라 조작 액션


class CDboTSActOPCam(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_strFuncName: "str" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_OPCAM

    def GetFuncName(self) -> "str": ...
    def SetFuncName(self, strFName) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetFuncName(self) -> "str":
    return m_strFuncName


# #endif
