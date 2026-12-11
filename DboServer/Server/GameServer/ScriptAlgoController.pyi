# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoController.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_CONTROLLER_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_CONTROLLER_H__ = True


from NtlLinkList import *  # noqa: F403 (it is fine)

CObjectMsg = object  # forward declaration (python: "what is a forward declaration")
CControlStateComposite = object  # forward declaration (python: "what is a forward declaration")
CScriptAlgoObject = object  # forward declaration (python: "what is a forward declaration")
from ControlScriptGlobal.h_.._enum_eSSD_SCRIPT_TYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CScriptAlgoController:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def SetOwner(self, pOwner) -> None: ...


    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickDiff) -> "int": ...
    def OnObjectMsg(self, pObjMsg) -> "int": ...

    # public:  (we are all consenting adults here)

    def ChangeStage(self, pStage) -> "bool": ...
    def AddStage(self, pStage) -> "bool": ...

    def RemoveAllControlStage(self) -> None: ...
    def DestroyAllControlStage(self) -> None: ...

    def AllStop(self) -> None: ...

    def GetCurrentStage(self) -> "CControlStateComposite": ...
    def GetCurrentStageID(self) -> "int": ...
    def IsCurrentStageID(self, id) -> "bool": ...

    def GetContolObject(self) -> "CScriptAlgoObject":
        return m_pOwner


    def SetNextStage(self, pNextStage) -> None: ...

    def IsEmptyNextControlStage(self) -> "bool": ...

    def ChangeControlStage_Stage(self, byStage, scriptType) -> None: ...

    #TQS ONLY
    def ChangeControlStage_Begin(self) -> None: ...
    def ChangeControlStage_End(self) -> None: ...

    #WPS ONLY
    def ChangeControlStage_Prepare(self) -> None: ...
    def ChangeControlStage_Failed(self) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_pOwner: "CScriptAlgoObject" = None

    self.m_cAddStageList: "CNtlLinkList" = None
    self.m_pNextStage: "CControlStateComposite" = None
    self.m_controlStageStack: "CNtlLinkList" = None





# #endif
