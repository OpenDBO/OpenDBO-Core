# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSScript.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSScript.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _TQSSCRIPT_LUA_H__  (preprocessor? i barely know her)
_TQSSCRIPT_LUA_H__ = True

lua_State = object  # forward declaration (python: "what is a forward declaration")
CNtlLuaState = object  # forward declaration (python: "what is a forward declaration")
CServerTimeQuestScript = object  # forward declaration (python: "what is a forward declaration")
CControlScriptNode = object  # forward declaration (python: "what is a forward declaration")

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def GetTQSLuaState() -> "CNtlLuaState": ...

def TQSLua_CreateState() -> None: ...

def TQSLua_Setup() -> None: ...
def TQSLua_Release() -> None: ...


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
s_pCurScriptTQS: "CServerTimeQuestScript" = None
s_pCurNodeTQS: "CControlScriptNode" = None
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


if True:  # extern "C" (python is written in C, so this is basically a no-op)


    int luabind_TimeQuestScript_GameBegin(lua_State *L)
    int luabind_TimeQuestScript_GameEnd(lua_State *L)
    int luabind_TimeQuestScript_GameStage(lua_State *L)
    int luabind_TimeQuestScript_Action(lua_State *L)
    int luabind_TimeQuestScript_Condition(lua_State *L)
    int luabind_TimeQuestScript_Param(lua_State *L)
    int luabind_TimeQuestScript_End(lua_State *L)






# #endif
