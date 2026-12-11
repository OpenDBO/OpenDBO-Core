# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSClickNPC.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSClickNPC.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCLICKNPC_H_  (preprocessor? i barely know her)
_DBO_TSCLICKNPC_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Click NPC event
# 용도 : Client quest, client trigger, server quest, server trigger pc
# 설명 : 클라이언트에서는 NPC가 선택되었을 때 발생하는 이벤터로써 사용됨
# 서버에서는 해당 NPC가 선택되었는지 검사하는 용도로 사용됨


class CDboTSClickNPC(CNtlTSEvent):
    NTL_TS_DECLARE_RTTI

    # public:  (we are all consenting adults here)

    listdef_NPCIdx = list



    # Member variables
    # protected:  (we are all consenting adults here)

    self.m_defNPCIdx: "listdef_NPCIdx" = None
    self.m_itNPCIdx: "listdef_NPCIdx.iterator" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_EVENT_TYPE_ID_CLICK_NPC


    def GetNumOfNPCIdx(self) -> "int": ...
    def GetNPCIdx(self) -> "int": ...  #BeginNextNPCIdx( void );
    def NextNPCIdx(self) -> "int": ...
    def AttachNPCIdx(self, NPCId) -> "bool": ...
    def DetachNPCIdx(self, NPCId) -> None: ...
    def ParsingNPCIdx(self, strContents) -> "bool": ...


    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...

def GetNumOfNPCIdx(self) -> "int":
    return m_defNPCIdx.size()




# #endif
