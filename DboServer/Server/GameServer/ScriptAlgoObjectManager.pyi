# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoObjectManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoObjectManager.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_OBJECT_MANAGER_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_OBJECT_MANAGER_H__ = True

from NtlSingleton import *  # noqa: F403 (it is fine)
from ScriptAlgoObject import *  # noqa: F403 (it is fine)
from WorldPlayTable import *  # noqa: F403 (it is fine)

CWpsAlgoObject = object  # forward declaration (python: "what is a forward declaration")
CTqsAlgoObject = object  # forward declaration (python: "what is a forward declaration")
sTIMEQUEST_TBLDAT = object  # forward declaration (python: "what is a forward declaration")

class CScriptAlgoObjectManager(CNtlSingleton<CScriptAlgoObjectManager>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTickDiff) -> None: ...

    def GenerateHandle(self) -> "DWORD": ...

    def CreateWpsObject(self, scriptTblidx, rbStart, pPlayer=None) -> "CWpsAlgoObject": ...

    def CreateTqsObject(self, scriptTblidx, pTimeQuestTbldat) -> "CTqsAlgoObject": ...

    def DestroyScript(self, pScript) -> None: ...

    def GetWpsObject(self, scriptTblidx) -> "CWpsAlgoObject": ...

    def Find(self, dwHandle) -> "CScriptAlgoObject": ...

    def LogAllActiveScripts(self) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_dwHandle: "DWORD" = None

    self.m_vecHandle: "list" = None

    dict m_setScriptObjects

    list m_setRemoveScriptObjects


GetScriptAlgoManager = lambda : CScriptAlgoObjectManager.GetInstance()
g_pScriptAlgoManager = GetScriptAlgoManager()

# #endif
