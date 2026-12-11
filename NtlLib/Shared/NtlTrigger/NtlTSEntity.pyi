# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSEntity.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSEntity.h` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSENTITY_H_  (preprocessor? i barely know her)
_NTL_TSENTITY_H_ = True


from NtlTSLog import *  # noqa: F403 (it is fine)
from NtlTSRTTI import *  # noqa: F403 (it is fine)
from NtlTSCoreDefine import *  # noqa: F403 (it is fine)
from NtlTSScrObject import *  # noqa: F403 (it is fine)


CNtlTSRecv = object  # forward declaration (python: "what is a forward declaration")


#
# Entity


class CNtlTSEntity(CNtlTSScrObject):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pParent: "CNtlTSEntity" = None  # 부모 Entity

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self):
        return

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return NTL_TSENTITY_TYPE_INVALID

    def GetParent(self) -> "CNtlTSEntity": ...
    def SetParent(self, pParent) -> "CNtlTSEntity": ...

    def GetRoot(self) -> "CNtlTSEntity": ...

    # 자신 및 자식 entity들에 대한 탐색 및 실행
    def SearchSelf(self, pTSRecv, pParam) -> "NTL_TSRESULT": ...
    def RunSelf(self, pTSRecv, pParam) -> "NTL_TSRESULT": ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트에서 사용되는 부모 관련 함수들
    def GetParentForScript(self) -> "CNtlTSScrObject": ...
    def SetParentForScript(self, pParent) -> None: ...

    # 스크립트에서 사용되는 자식 관련 함수들
    def BeginChildForScript(self) -> "CNtlTSScrObject":
        return 0
    def NextChildForScript(self) -> "CNtlTSScrObject":
        return 0
    def AttachChildForScript(self, arg1) -> None:
        return

    # public:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, CNtlTSScrProperty) -> None:
        return
    def TakeScriptDataForScript(self, arg1) -> None:
        return

    # public:  (we are all consenting adults here)
    def MakeAllObjectList(self, defObjList) -> None: ...


def GetParentForScript(self) -> "CNtlTSScrObject":
    return m_pParent

def SetParentForScript(self, pParent) -> None:
    if pParent.IsDerivedClass( "CNtlTSEntity" ):
        m_pParent = pParent
    else:
        print( "Can not do type cast from CNtlTSScrObject to CNtlTSEntity. ParamInfo [%s]. [%s]", pParent ? pParent.GetClassName() : "NULL", TS_CODE_TRACE() )


# #endif
