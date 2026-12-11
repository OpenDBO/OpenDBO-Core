# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AIScript.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AIScript.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _AISCRIPT_LUA_H__  (preprocessor? i barely know her)
_AISCRIPT_LUA_H__ = True

lua_State = object  # forward declaration (python: "what is a forward declaration")
CNtlLuaState = object  # forward declaration (python: "what is a forward declaration")
CServerAIScript = object  # forward declaration (python: "what is a forward declaration")
CControlScriptNode = object  # forward declaration (python: "what is a forward declaration")

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def GetAISLuaState() -> "CNtlLuaState": ...

def AISLua_CreateState() -> None: ...

def AISLua_Setup() -> None: ...
def AISLua_Release() -> None: ...

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
s_pCurScript: "CServerAIScript" = None
s_pCurNode: "CControlScriptNode" = None
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


if True:  # extern "C" (python is written in C, so this is basically a no-op)


    int luabind_AIScript_Scene(lua_State *L)
    int luabind_AIScript_State(lua_State *L)
    int luabind_AIScript_Action(lua_State *L)
    int luabind_AIScript_Condition(lua_State *L)
    int luabind_AIScript_Param(lua_State *L)
    int luabind_AIScript_End(lua_State *L)






# #endif
