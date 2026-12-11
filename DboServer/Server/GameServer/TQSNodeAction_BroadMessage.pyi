# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeAction_BroadMessage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeAction_BroadMessage.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSONODE_ACTION_BROADMESSAGE__  (preprocessor? i barely know her)
__SERVER_TQSONODE_ACTION_BROADMESSAGE__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)
from DboTSCoreDefine import *  # noqa: F403 (it is fine)

class CTQSNodeAction_BroadMessage(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...

    def CheckParameter(self) -> "bool":
        return True

    # public:  (we are all consenting adults here)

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
