# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSScript.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSScript.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _SPSSCRIPT_LUA_H__  (preprocessor? i barely know her)
_SPSSCRIPT_LUA_H__ = True

lua_State = object  # forward declaration (python: "what is a forward declaration")
CNtlLuaState = object  # forward declaration (python: "what is a forward declaration")
CServerPlayScript = object  # forward declaration (python: "what is a forward declaration")
CControlScriptNode = object  # forward declaration (python: "what is a forward declaration")

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def GetSPSLuaState() -> "CNtlLuaState": ...

def SPSLua_CreateState() -> None: ...

def SPSLua_Setup() -> None: ...
def SPSLua_Release() -> None: ...


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
s_pCurScriptSPS: "CServerPlayScript" = None
s_pCurNodeSPS: "CControlScriptNode" = None
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


if True:  # extern "C" (python is written in C, so this is basically a no-op)


    int luabind_PlayScript_Scene(lua_State *L)
    int luabind_PlayScript_Action(lua_State *L)
    int luabind_PlayScript_Condition(lua_State *L)
    int luabind_PlayScript_Param(lua_State *L)
    int luabind_PlayScript_End(lua_State *L)






# #endif
