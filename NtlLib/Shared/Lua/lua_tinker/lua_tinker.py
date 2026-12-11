# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua_tinker/lua_tinker.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua_tinker/lua_tinker.cpp` (791 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# lua_tinker.cpp
#
# LuaTinker - Simple and light C++ wrapper for Lua.
#
# Copyright (c) 2005-2007 Kwon-il Lee (zupet@hitel.net)
#
# please check Licence.txt file for licence and legal issues.
#
# Modify by Lili lilijreey@gmail.com for Lua5.2 version Thu Nov 15 17:47:06 CST 2012


I64_FMT = "I64"

from lua_tinker import *  # noqa: F403 (it is fine)


#---------------------------------------------------------------------------
#  [5/20/2008 zeroera] : added
#---------------------------------------------------------------------------
s_curStream = stderr
#---------------------------------------------------------------------------



# ---------------------------------------------------------------------------
# init
# ---------------------------------------------------------------------------
def init(self, L) -> None:
    init_s64(L)
    init_u64(L)

# ---------------------------------------------------------------------------
# __s64
# ---------------------------------------------------------------------------
def tostring_s64(L) -> "int":
    temp = [None] * 64  # was char[64]
    sprintf(temp, "%" I64_FMT "d", *(long long*)lua_topointer(L, 1))
    lua_pushstring(L, temp)
    return 1

# ---------------------------------------------------------------------------
def eq_s64(L) -> "int":
    lua_pushboolean(L, memcmp(lua_topointer(L, 1), lua_topointer(L, 2), len(long long)) == 0)
    return 1

# ---------------------------------------------------------------------------
def lt_s64(L) -> "int":
    lua_pushboolean(L, memcmp(lua_topointer(L, 1), lua_topointer(L, 2), len(long long)) < 0)
    return 1

# ---------------------------------------------------------------------------
def le_s64(L) -> "int":
    lua_pushboolean(L, memcmp(lua_topointer(L, 1), lua_topointer(L, 2), len(long long)) <= 0)
    return 1

# ---------------------------------------------------------------------------
def init_s64(self, L) -> None:
    name = "__s64"
    lua_newtable(L)

    #HACK use lua_pushliteral instead lua_pushstring
    lua_pushstring(L, "__name")  #key
    lua_pushstring(L, name)  #v
    lua_rawset(L, -3)

    lua_pushstring(L, "__tostring")  #k
    lua_pushcclosure(L, tostring_s64, 0)  #v
    lua_rawset(L, -3)

    lua_pushstring(L, "__eq")
    lua_pushcclosure(L, eq_s64, 0)
    lua_rawset(L, -3)

    lua_pushstring(L, "__lt")
    lua_pushcclosure(L, lt_s64, 0)
    lua_rawset(L, -3)

    lua_pushstring(L, "__le")
    lua_pushcclosure(L, le_s64, 0)
    lua_rawset(L, -3)

    lua_setglobal(L, name)  #pop table

# ---------------------------------------------------------------------------
# __u64
# ---------------------------------------------------------------------------
def tostring_u64(L) -> "int":
    temp = [None] * 64  # was char[64]
    sprintf(temp, "%" I64_FMT "u", *(unsigned long long*)lua_topointer(L, 1))
    lua_pushstring(L, temp)
    return 1

# ---------------------------------------------------------------------------
def eq_u64(L) -> "int":
    lua_pushboolean(L, memcmp(lua_topointer(L, 1), lua_topointer(L, 2), len(unsigned long long)) == 0)
    return 1

# ---------------------------------------------------------------------------
def lt_u64(L) -> "int":
    lua_pushboolean(L, memcmp(lua_topointer(L, 1), lua_topointer(L, 2), len(unsigned long long)) < 0)
    return 1

# ---------------------------------------------------------------------------
def le_u64(L) -> "int":
    lua_pushboolean(L, memcmp(lua_topointer(L, 1), lua_topointer(L, 2), len(unsigned long long)) <= 0)
    return 1

# ---------------------------------------------------------------------------
def init_u64(self, L) -> None:
    name = "__u64"
    lua_pushstring(L, name)
    lua_newtable(L)

    lua_pushstring(L, "__name")
    lua_pushstring(L, name)
    lua_rawset(L, -3)

    lua_pushstring(L, "__tostring")
    lua_pushcclosure(L, tostring_u64, 0)
    lua_rawset(L, -3)

    lua_pushstring(L, "__eq")
    lua_pushcclosure(L, eq_u64, 0)
    lua_rawset(L, -3)

    lua_pushstring(L, "__lt")
    lua_pushcclosure(L, lt_u64, 0)
    lua_rawset(L, -3)

    lua_pushstring(L, "__le")
    lua_pushcclosure(L, le_u64, 0)
    lua_rawset(L, -3)

    lua_setglobal(L, name)

# ---------------------------------------------------------------------------
# excution
# ---------------------------------------------------------------------------
def dofile(self, L, filename) -> None:
    lua_pushcclosure(L, on_error, 0)
    errfunc = lua_gettop(L)

    if luaL_loadfile(L, filename) == 0:
        if lua_pcall(L, 0, 0, errfunc) != 0:
            lua_pop(L, 1)
    else:
        print_error(L, "%s", lua_tostring(L, -1))
        lua_pop(L, 1)

    lua_pop(L, 1)

# ---------------------------------------------------------------------------
def dostring(self, L, buff) -> None:
    lua_tinker.dobuffer(L, buff, strlen(buff))

# ---------------------------------------------------------------------------
def dobuffer(self, L, buff, len) -> None:
    lua_pushcclosure(L, on_error, 0)
    errfunc = lua_gettop(L)

    if luaL_loadbuffer(L, buff, len, "lua_tinker::dobuffer()") == 0:
        if lua_pcall(L, 0, 0, errfunc) != 0:
            lua_pop(L, 1)
    else:
        print_error(L, "%s", lua_tostring(L, -1))
        lua_pop(L, 1)

    lua_pop(L, 1)

# ---------------------------------------------------------------------------
# debug helpers
# ---------------------------------------------------------------------------
def call_stack(L, n) -> None:
    ar: "lua_Debug" = None
    if lua_getstack(L, n, ar) == 1:
        lua_getinfo(L, "nSlu", ar)

        indent: "char" = None
        if n == 0:
            indent = "->\t"
            lua_tinker.print_error(L, "\t<call stack>")
        else:
            indent = "\t"

        if ar.name:
            lua_tinker.print_error(L, "%s%s() : line %d [%s : line %d]", indent, ar.name, ar.currentline, ar.source, ar.linedefined)
        else:
            lua_tinker.print_error(L, "%sunknown : line %d [%s : line %d]", indent, ar.currentline, ar.source, ar.linedefined)

        call_stack(L, n + 1)

# ---------------------------------------------------------------------------
def on_error(self, L) -> "int":
    print_error(L, "%s", lua_tostring(L, -1))

    call_stack(L, 0)

    return 0

# ---------------------------------------------------------------------------
def print_error(self, L, fmt, *args) -> None:
    text = [None] * 4096  # was char[4096]

    args: "va_list" = None
    va_start(args, fmt)
    vsprintf(text, fmt, args)
    va_end(args)

    lua_getglobal(L, "_ALERT")
    if lua_isfunction(L, -1):
        lua_pushstring(L, text)
        lua_call(L, 1, 0)
    else:
        fprintf(s_curStream, "%s\n", text)
        lua_pop(L, 1)

# ---------------------------------------------------------------------------
def set_print_stream(self, stream) -> None:
    s_curStream = stream

# ---------------------------------------------------------------------------
def enum_stack(self, L) -> None:
    top = lua_gettop(L)
    print_error(L, "Type:%d", top)
    for i in range(1, lua_gettop(L) + 1):
        match lua_type(L, i):
            case LUA_TNIL:
                print_error(L, "\t%s", lua_typename(L, lua_type(L, i)))
            break
            case LUA_TBOOLEAN:
                print_error(L, "\t%s	%s", lua_typename(L, lua_type(L, i)), lua_toboolean(L, i) ? "true" : "false")
            break
            case LUA_TLIGHTUSERDATA:
                print_error(L, "\t%s	0x%08p", lua_typename(L, lua_type(L, i)), lua_topointer(L, i))
            break
            case LUA_TNUMBER:
                print_error(L, "\t%s	%f", lua_typename(L, lua_type(L, i)), lua_tonumber(L, i))
            break
            case LUA_TSTRING:
                print_error(L, "\t%s	%s", lua_typename(L, lua_type(L, i)), lua_tostring(L, i))
            break
            case LUA_TTABLE:
                print_error(L, "\t%s	0x%08p", lua_typename(L, lua_type(L, i)), lua_topointer(L, i))
            break
            case LUA_TFUNCTION:
                print_error(L, "\t%s()	0x%08p", lua_typename(L, lua_type(L, i)), lua_topointer(L, i))
            break
            case LUA_TUSERDATA:
                print_error(L, "\t%s	0x%08p", lua_typename(L, lua_type(L, i)), lua_topointer(L, i))
            break
            case LUA_TTHREAD:
                print_error(L, "\t%s", lua_typename(L, lua_type(L, i)))
            break

# ---------------------------------------------------------------------------
# read
# ---------------------------------------------------------------------------
# template<>  (duck typing has entered the chat)
def read(self, L, index) -> "char":
    return lua_tostring(L, index)

# template<>  (duck typing has entered the chat)
def read(self, L, index) -> "char":
    return lua_tostring(L, index)

# template<>  (duck typing has entered the chat)
def read(self, L, index) -> "char":
    return lua_tonumber(L, index)

# template<>  (duck typing has entered the chat)
def read(self, L, index) -> "char":
    return lua_tonumber(L, index)

# template<>  (duck typing has entered the chat)
def read(self, L, index) -> "short":
    return lua_tonumber(L, index)

# template<>  (duck typing has entered the chat)
def read(self, L, index) -> "short":
    return lua_tonumber(L, index)

# long is different between i386 and X86_64 architecture
# #if defined(__X86_64__) || defined(__X86_64) || defined(__amd_64) || defined(__amd_64__)  (preprocessor? i barely know her)
# template<>  (duck typing has entered the chat)  #64bit
def read(self, L, index) -> "long":
    if lua_isnumber(L, index):
        return lua_tonumber(L, index)
    else:
        return *lua_touserdata(L, index)

# template<>  (duck typing has entered the chat)
def read(self, L, index) -> "long":
    if lua_isnumber(L, index):
        return lua_tonumber(L, index)
    else:
        return *lua_touserdata(L, index)
# #else //__i386__ //32bit
# template<>  (duck typing has entered the chat)
def read(self, L, index) -> "long":
    return lua_tonumber(L, index)

# template<>  (duck typing has entered the chat)
def read(self, L, index) -> "long":
    return lua_tonumber(L, index)
# #endif

# template<>  (duck typing has entered the chat)  #64bit
def read(self, L, index) -> "long long":
    if lua_isnumber(L, index):
        return (long long)lua_tonumber(L, index)
    else:
        return *(long long*)lua_touserdata(L, index)
# template<>  (duck typing has entered the chat)
def read(self, L, index) -> "long long":
    if lua_isnumber(L, index):
        return (unsigned long long)lua_tonumber(L, index)
    else:
        return *(unsigned long long*)lua_touserdata(L, index)
# #

# template<>  (duck typing has entered the chat)
def read(self, L, index) -> "int":
    return lua_tonumber(L, index)

# template<>  (duck typing has entered the chat)
def read(self, L, index) -> "int":
    return lua_tonumber(L, index)

# template<>  (duck typing has entered the chat)
def read(self, L, index) -> "float":
    return lua_tonumber(L, index)

# template<>  (duck typing has entered the chat)
def read(self, L, index) -> "double":
    return lua_tonumber(L, index)

# template<>  (duck typing has entered the chat)
def read(self, L, index) -> "bool":
    if lua_isboolean(L, index):
        return lua_toboolean(L, index) != 0
    else:
        return lua_tonumber(L, index) != 0

# template<>  (duck typing has entered the chat)
def read(self, L, index) -> None:
    return


# template<>  (duck typing has entered the chat)
def read(self, L, index) -> "lua_tinker.table":
    return table(L, index)

# ---------------------------------------------------------------------------
# push
# ---------------------------------------------------------------------------
# template<>  (duck typing has entered the chat)
def push(self, L, ret) -> None:
    lua_pushnumber(L, ret)

# template<>  (duck typing has entered the chat)
def push(self, L, ret) -> None:
    lua_pushnumber(L, ret)

# template<>  (duck typing has entered the chat)
def push(self, L, ret) -> None:
    lua_pushnumber(L, ret)

# template<>  (duck typing has entered the chat)
def push(self, L, ret) -> None:
    lua_pushnumber(L, ret)


# template<>  (duck typing has entered the chat)
def push(self, L, ret) -> None:
    lua_pushnumber(L, ret)

# template<>  (duck typing has entered the chat)
def push(self, L, ret) -> None:
    lua_pushnumber(L, ret)

# template<>  (duck typing has entered the chat)
def push(self, L, ret) -> None:
    lua_pushnumber(L, ret)

# template<>  (duck typing has entered the chat)
def push(self, L, ret) -> None:
    lua_pushnumber(L, ret)

# template<>  (duck typing has entered the chat)
def push(self, L, ret) -> None:
    lua_pushstring(L, ret)

# template<>  (duck typing has entered the chat)
def push(self, L, ret) -> None:
    lua_pushstring(L, ret)

# template<>  (duck typing has entered the chat)
def push(self, L, ret) -> None:
    lua_pushboolean(L, ret)

# template<>  (duck typing has entered the chat)
def push(self, L, ret) -> None:
    if ret:
        ret.to_lua(L)
        else lua_pushnil(L)

# #if defined(__X86_64__) || defined(__X86_64) || defined(__amd_64) || defined(__amd_64__)
# template<>  (duck typing has entered the chat)
def push(self, L, ret) -> None:
    *lua_newuserdata(L, len(long)) = ret
    lua_gettable(L, "__s64")
    lua_setmetatable(L, -2)

# template<>  (duck typing has entered the chat)
def push(self, L, ret) -> None:
    *lua_newuserdata(L, len(unsigned long)) = ret
    lua_gettable(L, "__u64")
    lua_setmetatable(L, -2)
# #else //__i386__

# template<>  (duck typing has entered the chat)
def push(self, L, ret) -> None:
    lua_pushnumber(L, ret)

# template<>  (duck typing has entered the chat)
def push(self, L, ret) -> None:
    lua_pushnumber(L, ret)
# #endif

# template<>  (duck typing has entered the chat)
def push(self, L, ret) -> None:
    *(long long*)lua_newuserdata(L, len(long long)) = ret
    lua_getglobal(L, "__s64")
    lua_setmetatable(L, -2)
# template<>  (duck typing has entered the chat)
def push(self, L, ret) -> None:
    *(unsigned long long*)lua_newuserdata(L, len(unsigned long long)) = ret
    lua_getglobal(L, "__u64")
    lua_setmetatable(L, -2)

# template<>  (duck typing has entered the chat)
def push(self, L, ret) -> None:
    lua_pushvalue(L, ret.getIndex())

# ---------------------------------------------------------------------------
# pop
# ---------------------------------------------------------------------------
# template<>  (duck typing has entered the chat)
def pop(self, L) -> None:
    lua_pop(L, 1)

# template<>  (duck typing has entered the chat)
def pop(self, L) -> "lua_tinker.table":
    return table(L, lua_gettop(L))

# ---------------------------------------------------------------------------
# Tinker Class Helper
# ---------------------------------------------------------------------------
def invoke_parent(L) -> None:
    lua_pushstring(L, "__parent")
    lua_rawget(L, -2)
    if lua_istable(L, -1):
        lua_pushvalue(L, 2)
        lua_rawget(L, -2)
        if not lua_isnil(L, -1):
            lua_remove(L, -2)
        else:
            lua_remove(L, -1)
            invoke_parent(L)
            lua_remove(L, -2)

# ---------------------------------------------------------------------------
def meta_get(self, L) -> "int":
    lua_getmetatable(L, 1)
    lua_pushvalue(L, 2)
    lua_rawget(L, -2)

    if lua_isuserdata(L, -1):
        user2type<var_base*>.invoke(L, -1).get(L)
        lua_remove(L, -2)
    elif lua_isnil(L, -1):
        lua_remove(L, -1)
        invoke_parent(L)
        if lua_isnil(L, -1):
            lua_pushfstring(L, "can't find '%s' class variable. (forgot registering class variable ?)", lua_tostring(L, 2))
            lua_error(L)

    lua_remove(L, -2)

    return 1

# ---------------------------------------------------------------------------
def meta_set(self, L) -> "int":
    lua_getmetatable(L, 1)
    lua_pushvalue(L, 2)
    lua_rawget(L, -2)

    if lua_isuserdata(L, -1):
        user2type<var_base*>.invoke(L, -1).set(L)
    elif lua_isnil(L, -1):
        lua_pushvalue(L, 2)
        lua_pushvalue(L, 3)
        lua_rawset(L, -4)
    lua_settop(L, 3)
    return 0

# ---------------------------------------------------------------------------
def push_meta(self, L, name) -> None:
    lua_getglobal(L, name)

# ---------------------------------------------------------------------------
# table object on stack
# ---------------------------------------------------------------------------
def __init__(self, L, index):
    super().__init__()  # was a C++ initializer list: m_L(L)
    def m_index(index) -> ",":
        def m_ref() -> ",":
            m_pointer = lua_topointer(m_L, m_index)

def __del__(self):
    if validate():
        lua_remove(m_L, m_index)

#TODO atomci
def inc_ref(self) -> None:
    m_ref += 1

def dec_ref(self) -> None:
    if m_ref -= 1 == 0:
        del self

def validate(self) -> "bool":
    if m_pointer != None:
        if m_pointer == lua_topointer(m_L, m_index):
            return True
        else:
            top = lua_gettop(m_L)

            for i in range(1, top + 1):
                if m_pointer == lua_topointer(m_L, i):
                    m_index = i
                    return True

            m_pointer = None
            return False
    else:
        return False

# ---------------------------------------------------------------------------
# Table Object Holder
# ---{-----------------------------------------------------------------------

def __init__(self, L, name):
    lua_getglobal(L, name)

    if lua_istable(L, -1) == 0:  #not a table
        lua_pop(L, 1)

        lua_newtable(L)
        lua_setglobal(L, name)
        lua_getglobal(L, name)

    m_obj = table_obj(L, lua_gettop(L))

def __init__(self, L, index):
    if index < 0:
        index = lua_gettop(L) + index + 1

    m_obj = table_obj(L, index)

    m_obj.inc_ref()

def __del__(self):
    m_obj.dec_ref()

# #if 0
def __init__(self, L):
    lua_newtable(L)
    m_obj = table_obj(L, lua_gettop(L))
    m_obj.inc_ref()
def __init__(self, input):
    m_obj = input.m_obj
    m_obj.inc_ref()
# #endif


# ---}------------------------------------------------------------------------
