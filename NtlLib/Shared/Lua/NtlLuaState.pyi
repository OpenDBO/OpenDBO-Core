# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/NtlLuaState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/NtlLuaState.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlLuaState.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 2. 20
# Abstract		: lua state class
#
# Desc         :
#

# #ifndef __NTL_LUA_STATE_H__  (preprocessor? i barely know her)
__NTL_LUA_STATE_H__ = True

import list  # surely this is on PyPI

lua_State = object  # forward declaration (python: "what is a forward declaration")

LuaGlue = extern "C" int
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # typedef int (*LuaFunctionType)(struct lua_State *pLuaState)

# typedef void(*fpFuncErrorHandler)(const char *pError)
# typedef void(*fpFuncSuccessHandler)(const char *pError)

class CNtlLuaState:
    # private:  (we are all consenting adults here)

    ListErrorHandler = list
    ListSuccessHandler = list

    self.m_pScriptContext: "lua_State" = None
    self.m_listErrorHandler: "ListErrorHandler" = None
    self.m_listSuccessHandler: "ListSuccessHandler" = None

    # private:  (we are all consenting adults here)

    def CallErrorHandler(self, pError) -> None: ...
    def CallSuccessHandler(self, pSuccess) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def RunScript(self, pFileName) -> "bool": ...
    def RunString(self, pCmd) -> "bool": ...

    def AddFunction(self, pFuncName, pFunc) -> "bool": ...
    def GetStringArgument(self, num, pDefault=None) -> "char": ...
    def GetNumberArgument(self, num, dDefault=0.0) -> "double": ...
    def IsStringArgument(self, num) -> "bool": ...
    def IsNumberArgument(self, num) -> "bool": ...

    def PushNumber(self, iValue) -> None: ...
    def PushNumber(self, uiValue) -> None: ...
    def PushNumber(self, fValue) -> None: ...

    def SetNumberVariable(self, pVariable, iValue) -> None: ...
    def SetNumberVariable(self, pVariable, uiValue) -> None: ...
    def SetNumberVariable(self, pVariable, fValue) -> None: ...

    def LinkErrorHandler(self, fpFunc) -> None: ...
    def LinkSuccessHandler(self, fpFunc) -> None: ...

    def CompileLua(self, szFilePath, szOutputPath=None) -> "int": ...

# #endif
