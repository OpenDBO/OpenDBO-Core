# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSClickObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSClickObject.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCLICKOBJCT_H_  (preprocessor? i barely know her)
_DBO_TSCLICKOBJCT_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Click object event
# Purpose: Client quest, client trigger, server quest, server trigger pc
# Description: The client, used as a foundation event that occurs when the Object is selected
# The server used for the purpose of checking that the appropriate Object is selected


class CDboTSClickObject(CNtlTSEvent):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    mapdef_OBJECT_LIST = dict

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiWorldIdx: "int" = None
    self.m_defObjIdxList: "mapdef_OBJECT_LIST" = None
    self.m_defObjIdxListIT: "mapdef_OBJECT_LIST.iterator" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_EVENT_TYPE_ID_CLICK_OBJECT

    def GetWorldIdx(self) -> "int": ...
    def SetWorldIdx(self, uiWorldIdx) -> None: ...

    def HasObjectIdx(self, uiObjIdx) -> "bool": ...

    def GetNumOfObjectIdx(self) -> "int": ...
    def BeginObjectIdx(self) -> "int": ...
    def NextObjectIdx(self) -> "int": ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...

    def PackingObjectIdxList(self, strObjList, defObjList) -> None: ...
    def UnPackingObjectIdxList(self, strObjList, defObjList) -> None: ...


def GetWorldIdx(self) -> "int":
    return m_uiWorldIdx

def GetNumOfObjectIdx(self) -> "int":
    return m_defObjIdxList.size()


# #endif
