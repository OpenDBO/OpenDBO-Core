# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboUnifiedQuestNarration.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboUnifiedQuestNarration.h` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_UNIFIED_QUEST_NARRATION_H_  (preprocessor? i barely know her)
_DBO_UNIFIED_QUEST_NARRATION_H_ = True


from ceventhandler import *  # noqa: F403 (it is fine)
from QuestNarrationTable import *  # noqa: F403 (it is fine)
from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboUnifiedQuestNarration:
    # Declarations
    # public:  (we are all consenting adults here)
    class eUQN_STATE(IntEnum):
        eUQN_STATE_IDLE = auto()

        eUQN_STATE_BEGIN = auto()
        eUQN_STATE_PROGRESS = auto()
        eUQN_STATE_END = auto()

        eUQN_STATE_SINGLE = auto()

        eUQN_STATE_MAX = auto()

    @dataclass  # was a struct
    class sNARRATION_ENTITY:
        self.eNarrationProgType: "eNARRATION_PROGRESS_STATE" = None
        self.sData: "sQUEST_NARRATION_DATASET" = None

    vecdef_QuestNarrationList = list

    vecdef_NarrationEntityList = list

    # typedef void (CDboUnifiedQuestNarration::* CALL_BACK_FUNC)( void )


    # Member variables
    # protected:  (we are all consenting adults here)
    CALL_BACK_FUNC m_arStateFunc[eUQN_STATE_MAX][eUQN_STATE_MAX]

    eUQN_STATE m_eOldState, m_eCurState

    self.m_sTSKey: "sTS_KEY" = None
    self.m_uiTableIdx: "int" = None
    self.m_uiRemainTime: "int" = None
    self.m_defQuestNarrationList: "vecdef_QuestNarrationList" = None

    self.m_defNarrationEntityQueue: "vecdef_NarrationEntityList" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def IsUsing(self) -> "bool": ...

    def GetTSKey(self) -> "sTS_KEY": ...

    def Build(self, sKey, pData) -> "bool": ...

    def NextState(self, sKey) -> "eUQN_STATE": ...

    def Update(self) -> None: ...


    # Implementations
    # protected:  (we are all consenting adults here)
    def ChangeState(self, eState) -> None: ...

    def OnIdle2Single(self) -> None: ...
    def OnIdle2Begin(self) -> None: ...

    def OnBegin2Progress(self) -> None: ...
    def OnBegin2End(self) -> None: ...

    def OnProgress2Process(self) -> None: ...
    def OnProgress2End(self) -> None: ...

    def OnEnd2Idle(self) -> None: ...

    def OnSingle2Idle(self) -> None: ...


def GetTSKey(self) -> "sTS_KEY":
    return m_sTSKey


# #endif
