# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSScript.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSScript.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _WPSSCRIPT_LUA_H__  (preprocessor? i barely know her)
_WPSSCRIPT_LUA_H__ = True

lua_State = object  # forward declaration (python: "what is a forward declaration")
CNtlLuaState = object  # forward declaration (python: "what is a forward declaration")
CServerWorldPlayScript = object  # forward declaration (python: "what is a forward declaration")
CControlScriptNode = object  # forward declaration (python: "what is a forward declaration")

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def GetWPSLuaState() -> "CNtlLuaState": ...

def WPSLua_CreateState() -> None: ...

def WPSLua_Setup() -> None: ...
def WPSLua_Release() -> None: ...


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
s_pCurScriptWPS: "CServerWorldPlayScript" = None
s_pCurNodeWPS: "CControlScriptNode" = None
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


if True:  # extern "C" (python is written in C, so this is basically a no-op)


    int luabind_WorldPlayScript_GameStage(lua_State *L)
    int luabind_WorldPlayScript_GameFailed(lua_State *L)
    int luabind_WorldPlayScript_Action(lua_State *L)
    int luabind_WorldPlayScript_Condition(lua_State *L)
    int luabind_WorldPlayScript_Param(lua_State *L)
    int luabind_WorldPlayScript_End(lua_State *L)






# #endif
