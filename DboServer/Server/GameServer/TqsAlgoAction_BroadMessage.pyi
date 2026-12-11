# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_BroadMessage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_BroadMessage.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_ALGO_DBOG_ACTION_BROADMESSAGE_H__  (preprocessor? i barely know her)
__TQS_ALGO_DBOG_ACTION_BROADMESSAGE_H__ = True

from TqsAlgoAction_Base import *  # noqa: F403 (it is fine)
from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CTqsAlgoAction_BroadMessage(CTqsAlgoAction_Base):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_eExecutionType: "eBROAD_MSG_EXCUTION_TYPE" = None

    self.m_eUIDirType: "eBROAD_MSG_UI_DIR_TYPE" = None

    self.m_eUIShowHideType: "eBROAD_MSG_UI_SHOWHIDE_DIR_TYPE" = None

    self.m_eUIBalloonShapeType: "eBROAD_MSG_UI_BALLOON_SHAPE_TYPE" = None

    self.m_eUISpeechDirType: "eBROAD_MSG_UI_SPEECH_DIR_TYPE" = None

    self.m_eOwnerCondition: "eBROAD_MSG_OWNER_CONDITION" = None

    self.m_eOwnerType: "eBROAD_MSG_OWNER_TYPE" = None

    self.m_uiOwnerTblIdx: "TBLIDX" = None

    self.m_uiQuestTextTblidx: "TBLIDX" = None

    self.m_fDisplayTime: "float" = None



# #endif
