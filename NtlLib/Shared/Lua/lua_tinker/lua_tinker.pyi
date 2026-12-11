# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua_tinker/lua_tinker.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua_tinker/lua_tinker.h` (1383 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿  # lua_tinker.h
#
# LuaTinker - Simple and light C++ wrapper for Lua.
#
# Copyright (c) 2005-2007 Kwon-il Lee (zupet@hitel.net)
#
# please check Licence.txt file for licence and legal issues.
# modify by Lili for Lua5.2 version Thu Nov 15 17:47:06 CST 2012

# #if !defined(_LUA_TINKER_H_)  (preprocessor? i barely know her)
_LUA_TINKER_H_ = True

if True:  # extern "C" (python is written in C, so this is basically a no-op)
    from ...lua.src.lua import *  # noqa: F403 (it is fine)
    from ...lua.src.luac import *  # noqa: F403 (it is fine)
    from ...lua.src.lualib import *  # noqa: F403 (it is fine)
    from ...lua.src.lauxlib import *  # noqa: F403 (it is fine)

import new  # surely this is on PyPI
import cassert  # surely this is on PyPI
import string  # surely this is on PyPI

##pragma warning(disable:4100)

class lua_tinker:  # namespace (namespaces are just classes if you squint)
    # init LuaTinker
    def init(L) -> None: ...

    def init_s64(L) -> None: ...
    def init_u64(L) -> None: ...

    # excution
    def dofile(L, filename) -> None: ...
    def dostring(L, buff) -> None: ...
    def dobuffer(L, buff, sz) -> None: ...

    # debug helpers
    def enum_stack(L) -> None: ...
    def on_error(L) -> "int": ...
    def print_error(L, fmt, *args) -> None: ...
    def set_print_stream(stream) -> None: ...  #  [5/20/2008 zeroera] : added

    # dynamic type extention
    @dataclass  # was a struct
    class lua_value:
        @abstractmethod
        def to_lua(self, L) -> None: ...

    # type trait
    # template<typename T> struct class_name  (duck typing has entered the chat)
    table = object  # forward declaration (python: "what is a forward declaration")

    # template<bool C, typename A, typename B> struct if_  (duck typing has entered the chat)
    # template<typename A, typename B>		struct if_<true, A, B>  (duck typing has entered the chat)
    # template<typename A, typename B>		struct if_<false, A, B>  (duck typing has entered the chat)

    # template<typename A>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class is_ptr:
        self.value = False
    # template<typename A>  (duck typing has entered the chat)
    struct is_ptr<A*>

    # template<typename A>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class is_ref:
        self.value = False
    # template<typename A>  (duck typing has entered the chat)
    struct is_ref<A&>

    # template<typename A>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class remove_const:
        type = A
    # template<typename A>  (duck typing has entered the chat)
    struct remove_const<const A>

    # template<typename A>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class base_type:
        type = A
    # template<typename A>  (duck typing has entered the chat)
    struct base_type<A*>
    # template<typename A>  (duck typing has entered the chat)
    struct base_type<A&>

    # template<typename A>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class class_type:
        type = typename remove_const<typename base_type<A>.type>.type

    #///////////////////////////////
    class AnonymousEnum702(IntEnum):
        no = 1
        yes = 2
    # typedef char(&no_type)[no]
    # typedef char(&yes_type)[yes]

    @dataclass  # was a struct
    class int_conv_type:
        def __init__(self, int): ...

    def int_conv_tester(*args) -> "no_type": ...
    def int_conv_tester(int_conv_type) -> "yes_type": ...

    def vfnd_ptr_tester(char) -> "no_type": ...
    def vfnd_ptr_tester(short) -> "no_type": ...
    def vfnd_ptr_tester(int) -> "no_type": ...
    def vfnd_ptr_tester(long) -> "no_type": ...
    def vfnd_ptr_tester(double) -> "no_type": ...
    def vfnd_ptr_tester(float) -> "no_type": ...
    def vfnd_ptr_tester(bool) -> "no_type": ...
    def vfnd_ptr_tester(void) -> "yes_type": ...

    # template <typename T> T* add_ptr(T&)  (duck typing has entered the chat)

    # template <bool C> struct bool_to_yesno  (duck typing has entered the chat)
    # template <> struct bool_to_yesno<true>  (duck typing has entered the chat)

    # template <typename T>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class is_enum:
        self.arg: "T" = None
        self.value = ((len(int_conv_tester(arg)) == len(yes_type)) and (len(vfnd_ptr_tester(add_ptr(arg))) == len(yes_type)))
    #///////////////////////////////

    # from lua
    # template<typename T>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class void2val:
        static T invoke(void* input){ return *input
        }
    # template<typename T>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class void2ptr:
        static T* invoke(void* input) { if (input == 0) return 0
        else return input
        }
    # template<typename T>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class void2ref:
        static T& invoke(void* input){ return *input
        }

    # template<typename T>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class void2type:
        def invoke(self, ptr) -> "T":
            return if_<is_ptr<T>.value
            , void2ptr<typename base_type<T>.type>
            , typename if_<is_ref<T>.value
            , void2ref<typename base_type<T>.type>
            , void2val<typename base_type<T>.type>
            >.type
            >.type.invoke(ptr)

    @dataclass  # was a struct
    class user:
        def __init__(self, p):
            pass
        def __del__(self):
            pass
        self.m_p: "void" = None

    # template<typename T>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class user2type:
        def invoke(self, L, index) -> "T": ...
        }

    # template<typename T>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class lua2enum:
        def invoke(self, L, L, index) -> "T": ...
        }

    # template<typename T>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class lua2object:
        def invoke(self, L, index) -> "T":
            if lua_isnil(L, index):
                return void2type<T>.invoke(0)
            elif not lua_isuserdata(L, index):
                lua_pushstring(L, "no class at first argument. (forgot ':' expression ?)")
                lua_error(L)
            return void2type<T>.invoke(user2type<user*>.invoke(L, index).m_p)

    # template<typename T>  (duck typing has entered the chat)
    def lua2type(L, index) -> "T":
        return if_<is_enum<T>.value
        , lua2enum<T>
        , lua2object<T>
        >.type.invoke(L, index)

    # template<typename T>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class val2user(user):
        def __init__(self, T):
            pass

        # template<typename T1>  (duck typing has entered the chat)
        def __init__(self, t1):
            pass

        # template<typename T1, typename T2>  (duck typing has entered the chat)
        def __init__(self, t1, t2):
            pass

        # template<typename T1, typename T2, typename T3>  (duck typing has entered the chat)
        def __init__(self, t1, t2, t3):
            pass

        # template<typename T1, typename T2, typename T3, typename T4>  (duck typing has entered the chat)
        def __init__(self, t1, t2, t3, t4):
            pass

        # template<typename T1, typename T2, typename T3, typename T4, typename T5>  (duck typing has entered the chat)
        def __init__(self, t1, t2, t3, t4, t5):
            pass

        # template<typename T1, typename T2, typename T3, typename T4, typename T5, typename T6>  (duck typing has entered the chat)
        def __init__(self, t1, t2, t3, t4, t5, t6):
            pass

        # template<typename T1, typename T2, typename T3, typename T4, typename T5, typename T6, typename T7>  (duck typing has entered the chat)
        def __init__(self, t1, t2, t3, t4, t5, t6, t7):
            pass

        # template<typename T1, typename T2, typename T3, typename T4, typename T5, typename T6, typename T7, typename T8>  (duck typing has entered the chat)
        def __init__(self, t1, t2, t3, t4, t5, t6, t7, t8):
            pass

        def __del__(self):
            del (m_p)

    # template<typename T>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class ptr2user(user):
        def __init__(self, t):
            pass

    # template<typename T>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class ref2user(user):
        def __init__(self, t):
            pass

    # to lua
    # template<typename T>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class val2lua:
        def invoke(self, L, input) -> None: ...
        }
    # template<typename T>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class ptr2lua:
        def invoke(self, L, input) -> None: ...
        else lua_pushnil(L)
        }
    # template<typename T>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class ref2lua:
        def invoke(self, L, input) -> None: ...
        }

    # template<typename T>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class enum2lua:
        def invoke(self, L, L, val) -> None: ...
        }

    # template<typename T>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class object2lua:
        def invoke(self, L, val) -> None:
            if_<is_ptr<T>.value
            , ptr2lua<typename base_type<T>.type>
            , typename if_<is_ref<T>.value
            , ref2lua<typename base_type<T>.type>
            , val2lua<typename base_type<T>.type>
            >.type
            >.type.invoke(L, val)

            push_meta(L, class_name<typename class_type<T>.type>.name())
            lua_setmetatable(L, -2)

    # template<typename T>  (duck typing has entered the chat)
    def type2lua(L, val) -> None:
        if_<is_enum<T>.value
        , enum2lua<T>
        , object2lua<T>
        >.type.invoke(L, val)

    # get value from cclosure
    # template<typename T>  (duck typing has entered the chat)
    def upvalue_(L) -> "T":
        return user2type<T>.invoke(L, lua_upvalueindex(1))

    # read a value from lua stack
    # template<typename T>  (duck typing has entered the chat)
    def read(L, index) -> "T":
        return lua2type<T>(L, index)

    # template<>	void               read(lua_State *L, int index)  (duck typing has entered the chat)
    # template<>	bool               read(lua_State *L, int index)  (duck typing has entered the chat)
    # template<>	char*              read(lua_State *L, int index)  (duck typing has entered the chat)
    # template<>	char               read(lua_State *L, int index)  (duck typing has entered the chat)
    # template<>	const char*        read(lua_State *L, int index)  (duck typing has entered the chat)
    # template<>	unsigned char      read(lua_State *L, int index)  (duck typing has entered the chat)
    # template<>	short              read(lua_State *L, int index)  (duck typing has entered the chat)
    # template<>	unsigned short     read(lua_State *L, int index)  (duck typing has entered the chat)
    # template<>	int                read(lua_State *L, int index)  (duck typing has entered the chat)
    # template<>	unsigned int       read(lua_State *L, int index)  (duck typing has entered the chat)
    # template<>	long               read(lua_State *L, int index)  (duck typing has entered the chat)
    # template<>	unsigned long      read(lua_State *L, int index)  (duck typing has entered the chat)
    # template<>	long long          read(lua_State *L, int index)  (duck typing has entered the chat)
    # template<>	unsigned long long read(lua_State *L, int index)  (duck typing has entered the chat)
    # template<>	float              read(lua_State *L, int index)  (duck typing has entered the chat)
    # template<>	double             read(lua_State *L, int index)  (duck typing has entered the chat)
    # template<>	table              read(lua_State *L, int index)  (duck typing has entered the chat)


    # push a value to lua stack
    # template<typename T>  (duck typing has entered the chat)
    def push(L, ret) -> None:
        type2lua<T>(L, ret)

    # template<>	void push(lua_State *L, char ret)  (duck typing has entered the chat)
    # template<>	void push(lua_State *L, unsigned char ret)  (duck typing has entered the chat)
    # template<>	void push(lua_State *L, short ret)  (duck typing has entered the chat)
    # template<>	void push(lua_State *L, unsigned short ret)  (duck typing has entered the chat)
    # template<>	void push(lua_State *L, long ret)  (duck typing has entered the chat)
    # template<>	void push(lua_State *L, unsigned long ret)  (duck typing has entered the chat)
    # template<>	void push(lua_State *L, int ret)  (duck typing has entered the chat)
    # template<>	void push(lua_State *L, unsigned int ret)  (duck typing has entered the chat)
    # template<>	void push(lua_State *L, float ret)  (duck typing has entered the chat)
    # template<>	void push(lua_State *L, double ret)  (duck typing has entered the chat)
    # template<>	void push(lua_State *L, char* ret)  (duck typing has entered the chat)
    # template<>	void push(lua_State *L, const char* ret)  (duck typing has entered the chat)
    # template<>	void push(lua_State *L, bool ret)  (duck typing has entered the chat)
    # template<>	void push(lua_State *L, long long ret)  (duck typing has entered the chat)
    # template<>	void push(lua_State *L, unsigned long long ret)  (duck typing has entered the chat)
    # template<>	void push(lua_State *L, lua_value* ret)  (duck typing has entered the chat)
    # template<>	void push(lua_State *L, const table &ret)  (duck typing has entered the chat)

    # pop a value from lua stack
    # template<typename T>  (duck typing has entered the chat)
    def pop(L) -> "T":
        t = read<T>(L, -1)
        lua_pop(L, 1)
        return t

    # template<>	void	pop(lua_State *L)  (duck typing has entered the chat)
    # template<>	table	pop(lua_State *L)  (duck typing has entered the chat)

    # functor {
    # template<typename RVal, typename T1 = void, typename T2 = void, typename T3 = void, typename T4 = void, typename T5 = void, typename T6 = void, typename T7 = void, typename T8 = void>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class functor:
        def invoke(self, L) -> "int":
            push(L, upvalue_<RVal(*)(T1, T2, T3, T4, T5, T6, T7)>(read<T1>(L, 1), read<T2>(L, 2), read<T3>(L, 3), read<T4>(L, 4), read<T5>(L, 5), read<T6>(L, 6), read<T7>(L, 7), read<T8>(L, 8)))
            return 1

    # template<typename RVal, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6, typename T7>  (duck typing has entered the chat)
    struct functor<RVal, T1, T2, T3, T4, T5, T6, T7>
        def invoke(L) -> "int":
            push(L, upvalue_<RVal(*)(T1, T2, T3, T4, T5, T6, T7)>(read<T1>(L, 1), read<T2>(L, 2), read<T3>(L, 3), read<T4>(L, 4), read<T5>(L, 5), read<T6>(L, 6), read<T7>(L, 7)))
            return 1

    # template<typename RVal, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6>  (duck typing has entered the chat)
    struct functor<RVal, T1, T2, T3, T4, T5, T6>
        def invoke(L) -> "int":
            push(L, upvalue_<RVal(*)(T1, T2, T3, T4, T5, T6)>(read<T1>(L, 1), read<T2>(L, 2), read<T3>(L, 3), read<T4>(L, 4), read<T5>(L, 5), read<T6>(L, 6)))
            return 1

    # template<typename RVal, typename T1, typename T2, typename T3, typename T4, typename T5>  (duck typing has entered the chat)
    struct functor<RVal, T1, T2, T3, T4, T5>
        def invoke(L) -> "int":
            push(L, upvalue_<RVal(*)(T1, T2, T3, T4, T5)>(read<T1>(L, 1), read<T2>(L, 2), read<T3>(L, 3), read<T4>(L, 4), read<T5>(L, 5)))
            return 1

    # template<typename RVal, typename T1, typename T2, typename T3, typename T4>  (duck typing has entered the chat)
    struct functor<RVal, T1, T2, T3, T4>
        def invoke(L) -> "int":
            push(L, upvalue_<RVal(*)(T1, T2, T3, T4)>(read<T1>(L, 1), read<T2>(L, 2), read<T3>(L, 3), read<T4>(L, 4)))
            return 1

    # template<typename RVal, typename T1, typename T2, typename T3>  (duck typing has entered the chat)
    struct functor<RVal, T1, T2, T3>
        def invoke(L) -> "int":
            push(L, upvalue_<RVal(*)(T1, T2, T3)>(read<T1>(L, 1), read<T2>(L, 2), read<T3>(L, 3)))
            return 1

    # template<typename RVal, typename T1, typename T2>  (duck typing has entered the chat)
    struct functor<RVal, T1, T2>
        def invoke(L) -> "int":
            push(L, upvalue_<RVal(*)(T1, T2)>(read<T1>(L, 1), read<T2>(L, 2)))
            return 1

    # template<typename RVal, typename T1>  (duck typing has entered the chat)
    struct functor<RVal, T1>
        def invoke(L) -> "int":
            push(L, upvalue_<RVal(*)(T1)>(read<T1>(L, 1)))
            return 1

    # template<typename RVal>  (duck typing has entered the chat)
    struct functor<RVal>
        def invoke(L) -> "int":
            push(L, upvalue_<RVal(*)()>())
            return 1
    # }

    # functor return void 偏特化 {
    # template<typename T1, typename T2, typename T3, typename T4, typename T5, typename T6, typename T7>  (duck typing has entered the chat)
    struct functor<void, T1, T2, T3, T4, T5, T6, T7>
        def invoke(L) -> "int":
            upvalue_<void(*)(T1, T2, T3, T4, T5)>(read<T1>(L, 1), read<T2>(L, 2), read<T3>(L, 3), read<T4>(L, 4), read<T5>(L, 5), read<T6>(L, 6), read<T7>(L, 7))
            return 0


    # template<typename T1, typename T2, typename T3, typename T4, typename T5, typename T6>  (duck typing has entered the chat)
    struct functor<void, T1, T2, T3, T4, T5, T6>
        def invoke(L) -> "int":
            upvalue_<void(*)(T1, T2, T3, T4, T5)>(read<T1>(L, 1), read<T2>(L, 2), read<T3>(L, 3), read<T4>(L, 4), read<T5>(L, 5), read<T6>(L, 6))
            return 0

    # template<typename T1, typename T2, typename T3, typename T4, typename T5>  (duck typing has entered the chat)
    struct functor<void, T1, T2, T3, T4, T5>
        def invoke(L) -> "int":
            upvalue_<void(*)(T1, T2, T3, T4, T5)>(read<T1>(L, 1), read<T2>(L, 2), read<T3>(L, 3), read<T4>(L, 4), read<T5>(L, 5))
            return 0

    # template<typename T1, typename T2, typename T3, typename T4>  (duck typing has entered the chat)
    struct functor<void, T1, T2, T3, T4>
        def invoke(L) -> "int":
            upvalue_<void(*)(T1, T2, T3, T4)>(read<T1>(L, 1), read<T2>(L, 2), read<T3>(L, 3), read<T4>(L, 4))
            return 0

    # template<typename T1, typename T2, typename T3>  (duck typing has entered the chat)
    struct functor<void, T1, T2, T3>
        def invoke(L) -> "int":
            upvalue_<void(*)(T1, T2, T3)>(read<T1>(L, 1), read<T2>(L, 2), read<T3>(L, 3))
            return 0

    # template<typename T1, typename T2>  (duck typing has entered the chat)
    struct functor<void, T1, T2>
        def invoke(L) -> "int":
            upvalue_<void(*)(T1, T2)>(read<T1>(L, 1), read<T2>(L, 2))
            return 0

    # template<typename T1>  (duck typing has entered the chat)
    struct functor<void, T1>
        def invoke(L) -> "int":
            upvalue_<void(*)(T1)>(read<T1>(L, 1))
            return 0

    # template<>  (duck typing has entered the chat)
    struct functor<void>
        def invoke(L) -> "int":
            upvalue_<void(*)()>()
            return 0
    # }


    # member variable
    @dataclass  # was a struct
    class var_base:
        @abstractmethod
        def get(self, L) -> None: ...
        @abstractmethod
        def set(self, L) -> None: ...

    #T class V
    # template<typename Class, typename V>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class mem_var(var_base):
        V Class.*_var
        def __init__(self, val):
            pass
        def get(self, L) -> None:
            push(L, read<Class*>(L, 1).*(_var))
        def set(self, L) -> None:
            read<Class*>(L, 1).*(_var) = read<V>(L, 3)

    # member function {
    # template<typename RVal, typename T, typename T1 = void, typename T2 = void, typename T3 = void, typename T4 = void, typename T5 = void, typename T6 = void, typename T7 = void, typename T8 = void>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class mem_functor:
        def invoke(self, L) -> "int":
            push(L, (read<T*>(L, 1).*upvalue_<RVal(T.*)(T1, T2, T3, T4, T5, T6, T7, T8)>(L))(read<T1>(L, 2), read<T2>(L, 3), read<T3>(L, 4), read<T4>(L, 5), read<T5>(L, 6), read<T6>(L, 7), read<T7>(L, 8), read<T8>(L, 9)))
            return 1

    # template<typename RVal, typename T, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6, typename T7>  (duck typing has entered the chat)
    struct mem_functor<RVal, T, T1, T2, T3, T4, T5, T6, T7>
        def invoke(L) -> "int":
            push(L, (read<T*>(L, 1).*upvalue_<RVal(T.*)(T1, T2, T3, T4, T5, T6, T7)>(L))(read<T1>(L, 2), read<T2>(L, 3), read<T3>(L, 4), read<T4>(L, 5), read<T5>(L, 6), read<T6>(L, 7), read<T7>(L, 8)))
            return 1

    # template<typename RVal, typename T, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6>  (duck typing has entered the chat)
    struct mem_functor<RVal, T, T1, T2, T3, T4, T5, T6>
        def invoke(L) -> "int":
            push(L, (read<T*>(L, 1).*upvalue_<RVal(T.*)(T1, T2, T3, T4, T5, T6)>(L))(read<T1>(L, 2), read<T2>(L, 3), read<T3>(L, 4), read<T4>(L, 5), read<T5>(L, 6), read<T6>(L, 7)))
            return 1


    # template<typename RVal, typename T, typename T1, typename T2, typename T3, typename T4, typename T5>  (duck typing has entered the chat)
    struct mem_functor<RVal, T, T1, T2, T3, T4, T5>
        def invoke(L) -> "int":
            push(L, (read<T*>(L, 1).*upvalue_<RVal(T.*)(T1, T2, T3, T4, T5)>(L))(read<T1>(L, 2), read<T2>(L, 3), read<T3>(L, 4), read<T4>(L, 5), read<T5>(L, 6)))
            return 1

    # template<typename RVal, typename T, typename T1, typename T2, typename T3, typename T4>  (duck typing has entered the chat)
    struct mem_functor<RVal, T, T1, T2, T3, T4>
        def invoke(L) -> "int":
            push(L, (read<T*>(L, 1).*upvalue_<RVal(T.*)(T1, T2, T3, T4)>(L))(read<T1>(L, 2), read<T2>(L, 3), read<T3>(L, 4), read<T4>(L, 5)))
            return 1

    # template<typename RVal, typename T, typename T1, typename T2, typename T3>  (duck typing has entered the chat)
    struct mem_functor<RVal, T, T1, T2, T3>
        def invoke(L) -> "int":
            push(L, (read<T*>(L, 1).*upvalue_<RVal(T.*)(T1, T2, T3)>(L))(read<T1>(L, 2), read<T2>(L, 3), read<T3>(L, 4)))
            return 1

    # template<typename RVal, typename T, typename T1, typename T2>  (duck typing has entered the chat)
    struct mem_functor<RVal, T, T1, T2>
        def invoke(L) -> "int":
            push(L, (read<T*>(L, 1).*upvalue_<RVal(T.*)(T1, T2)>(L))(read<T1>(L, 2), read<T2>(L, 3)))
            return 1

    # template<typename RVal, typename T, typename T1>  (duck typing has entered the chat)
    struct mem_functor<RVal, T, T1>
        def invoke(L) -> "int":
            push(L, (read<T*>(L, 1).*upvalue_<RVal(T.*)(T1)>(L))(read<T1>(L, 2)))
            return 1

    # template<typename RVal, typename T>  (duck typing has entered the chat)
    struct mem_functor<RVal, T>
        def invoke(L) -> "int":
            push(L, (read<T*>(L, 1).*upvalue_<RVal(T.*)()>(L))())
            return 1
    #}

    # member function return void 特化 {
    # template<typename T, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6, typename T7, typename T8>  (duck typing has entered the chat)
    struct mem_functor<void, T, T1, T2, T3, T4, T5, T6, T7, T8>
        def invoke(L) -> "int":
            (read<T*>(L, 1).*upvalue_<void(T.*)(T1, T2, T3, T4, T5, T6, T7, T8)>(L))(read<T1>(L, 2), read<T2>(L, 3), read<T3>(L, 4), read<T4>(L, 5), read<T5>(L, 6), read<T6>(L, 7), read<T7>(L, 8), read<T8>(L, 9))
            return 0

    # template<typename T, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6, typename T7>  (duck typing has entered the chat)
    struct mem_functor<void, T, T1, T2, T3, T4, T5, T6, T7>
        def invoke(L) -> "int":
            (read<T*>(L, 1).*upvalue_<void(T.*)(T1, T2, T3, T4, T5, T6, T7)>(L))(read<T1>(L, 2), read<T2>(L, 3), read<T3>(L, 4), read<T4>(L, 5), read<T5>(L, 6), read<T6>(L, 7), read<T7>(L, 8))
            return 0

    # template<typename T, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6>  (duck typing has entered the chat)
    struct mem_functor<void, T, T1, T2, T3, T4, T5, T6>
        def invoke(L) -> "int":
            (read<T*>(L, 1).*upvalue_<void(T.*)(T1, T2, T3, T4, T5, T6)>(L))(read<T1>(L, 2), read<T2>(L, 3), read<T3>(L, 4), read<T4>(L, 5), read<T5>(L, 6), read<T6>(L, 7))
            return 0

    # template<typename T, typename T1, typename T2, typename T3, typename T4, typename T5>  (duck typing has entered the chat)
    struct mem_functor<void, T, T1, T2, T3, T4, T5>
        def invoke(L) -> "int":
            (read<T*>(L, 1).*upvalue_<void(T.*)(T1, T2, T3, T4, T5)>(L))(read<T1>(L, 2), read<T2>(L, 3), read<T3>(L, 4), read<T4>(L, 5), read<T5>(L, 6))
            return 0

    # template<typename T, typename T1, typename T2, typename T3, typename T4>  (duck typing has entered the chat)
    struct mem_functor<void, T, T1, T2, T3, T4>
        def invoke(L) -> "int":
            (read<T*>(L, 1).*upvalue_<void(T.*)(T1, T2, T3, T4)>(L))(read<T1>(L, 2), read<T2>(L, 3), read<T3>(L, 4), read<T4>(L, 5))
            return 0

    # template<typename T, typename T1, typename T2, typename T3>  (duck typing has entered the chat)
    struct mem_functor<void, T, T1, T2, T3>
        def invoke(L) -> "int":
            (read<T*>(L, 1).*upvalue_<void(T.*)(T1, T2, T3)>(L))(read<T1>(L, 2), read<T2>(L, 3), read<T3>(L, 4))
            return 0

    # template<typename T, typename T1, typename T2>  (duck typing has entered the chat)
    struct mem_functor<void, T, T1, T2>
        def invoke(L) -> "int":
            (read<T*>(L, 1).*upvalue_<void(T.*)(T1, T2)>(L))(read<T1>(L, 2), read<T2>(L, 3))
            return 0

    # template<typename T, typename T1>  (duck typing has entered the chat)
    struct mem_functor<void, T, T1>
        def invoke(L) -> "int":
            (read<T*>(L, 1).*upvalue_<void(T.*)(T1)>(L))(read<T1>(L, 2))
            return 0

    # template<typename T>  (duck typing has entered the chat)
    struct mem_functor<void, T>
        def invoke(L) -> "int":
            (read<T*>(L, 1).*upvalue_<void(T.*)()>(L))()
            return 0
    #}


    # push_functor  非成员函数 {
    # template<typename RVal>  (duck typing has entered the chat)
    def push_functor(L, func) -> None:
        lua_pushcclosure(L, functor<RVal>.invoke, 1)

    # template<typename RVal, typename T1>  (duck typing has entered the chat)
    def push_functor(L, T1) -> None:
        lua_pushcclosure(L, functor<RVal, T1>.invoke, 1)

    # template<typename RVal, typename T1, typename T2>  (duck typing has entered the chat)
    def push_functor(L, T2) -> None:
        lua_pushcclosure(L, functor<RVal, T1, T2>.invoke, 1)

    # template<typename RVal, typename T1, typename T2, typename T3>  (duck typing has entered the chat)
    def push_functor(L, T3) -> None:
        lua_pushcclosure(L, functor<RVal, T1, T2, T3>.invoke, 1)

    # template<typename RVal, typename T1, typename T2, typename T3, typename T4>  (duck typing has entered the chat)
    def push_functor(L, T4) -> None:
        lua_pushcclosure(L, functor<RVal, T1, T2, T3, T4>.invoke, 1)

    # template<typename RVal, typename T1, typename T2, typename T3, typename T4, typename T5>  (duck typing has entered the chat)
    def push_functor(L, T5) -> None:
        lua_pushcclosure(L, functor<RVal, T1, T2, T3, T4, T5>.invoke, 1)

    # template<typename RVal, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6>  (duck typing has entered the chat)
    def push_functor(L, T6) -> None:
        lua_pushcclosure(L, functor<RVal, T1, T2, T3, T4, T5, T6>.invoke, 1)

    # template<typename RVal, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6, typename T7>  (duck typing has entered the chat)
    def push_functor(L, T7) -> None:
        lua_pushcclosure(L, functor<RVal, T1, T2, T3, T4, T5, T6, T7>.invoke, 1)
    # }

    # 成员函数 {
    # template<typename RVal, typename T>  (duck typing has entered the chat)
    def push_functor(L, func) -> None:
        lua_pushcclosure(L, mem_functor<RVal, T>.invoke, 1)

    # template<typename RVal, typename T>  (duck typing has entered the chat)
    def push_functor(L, const) -> None:
        lua_pushcclosure(L, mem_functor<RVal, T>.invoke, 1)

    # template<typename RVal, typename T, typename T1>  (duck typing has entered the chat)
    def push_functor(L, T1) -> None:
        lua_pushcclosure(L, mem_functor<RVal, T, T1>.invoke, 1)

    # template<typename RVal, typename T, typename T1>  (duck typing has entered the chat)
    def push_functor(L, const) -> None:
        lua_pushcclosure(L, mem_functor<RVal, T, T1>.invoke, 1)

    # template<typename RVal, typename T, typename T1, typename T2>  (duck typing has entered the chat)
    def push_functor(L, T2) -> None:
        lua_pushcclosure(L, mem_functor<RVal, T, T1, T2>.invoke, 1)

    # template<typename RVal, typename T, typename T1, typename T2>  (duck typing has entered the chat)
    def push_functor(L, const) -> None:
        lua_pushcclosure(L, mem_functor<RVal, T, T1, T2>.invoke, 1)

    # template<typename RVal, typename T, typename T1, typename T2, typename T3>  (duck typing has entered the chat)
    def push_functor(L, T3) -> None:
        lua_pushcclosure(L, mem_functor<RVal, T, T1, T2, T3>.invoke, 1)

    # template<typename RVal, typename T, typename T1, typename T2, typename T3>  (duck typing has entered the chat)
    def push_functor(L, const) -> None:
        lua_pushcclosure(L, mem_functor<RVal, T, T1, T2, T3>.invoke, 1)

    # template<typename RVal, typename T, typename T1, typename T2, typename T3, typename T4>  (duck typing has entered the chat)
    def push_functor(L, T4) -> None:
        lua_pushcclosure(L, mem_functor<RVal, T, T1, T2, T3, T4>.invoke, 1)

    # template<typename RVal, typename T, typename T1, typename T2, typename T3, typename T4>  (duck typing has entered the chat)
    def push_functor(L, const) -> None:
        lua_pushcclosure(L, mem_functor<RVal, T, T1, T2, T3, T4>.invoke, 1)

    # template<typename RVal, typename T, typename T1, typename T2, typename T3, typename T4, typename T5>  (duck typing has entered the chat)
    def push_functor(L, T5) -> None:
        lua_pushcclosure(L, mem_functor<RVal, T, T1, T2, T3, T4, T5>.invoke, 1)

    # template<typename RVal, typename T, typename T1, typename T2, typename T3, typename T4, typename T5>  (duck typing has entered the chat)
    def push_functor(L, const) -> None:
        lua_pushcclosure(L, mem_functor<RVal, T, T1, T2, T3, T4, T5>.invoke, 1)

    # template<typename RVal, typename T, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6>  (duck typing has entered the chat)
    def push_functor(L, T6) -> None:
        lua_pushcclosure(L, mem_functor<RVal, T, T1, T2, T3, T4, T5, T6>.invoke, 1)

    # template<typename RVal, typename T, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6>  (duck typing has entered the chat)
    def push_functor(L, const) -> None:
        lua_pushcclosure(L, mem_functor<RVal, T, T1, T2, T3, T4, T5, T6>.invoke, 1)

    # template<typename RVal, typename T, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6, typename T7>  (duck typing has entered the chat)
    def push_functor(L, T7) -> None:
        lua_pushcclosure(L, mem_functor<RVal, T, T1, T2, T3, T4, T5, T6, T7>.invoke, 1)


    # template<typename RVal, typename T, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6, typename T7>  (duck typing has entered the chat)
    def push_functor(L, const) -> None:
        lua_pushcclosure(L, mem_functor<RVal, T, T1, T2, T3, T4, T5, T6, T7>.invoke, 1)

    # template<typename RVal, typename T, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6, typename T7, typename T8>  (duck typing has entered the chat)
    def push_functor(L, const) -> None:
        lua_pushcclosure(L, mem_functor<RVal, T, T1, T2, T3, T4, T5, T6, T7, T8>.invoke, 1)
    #}


    # constructor
    # template<typename T, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6, typename T7>  (duck typing has entered the chat)
    def constructor(L) -> "int":
        new(lua_newuserdata(L, len(val2user<T>))) val2user<T>(read<T1>(L, 2), read<T2>(L, 3), read<T3>(L, 4), read<T4>(L, 5), read<T5>(L, 6), read<T6>(L, 7), read<T7>(L, 8))
        push_meta(L, class_name<typename class_type<T>.type>.name())
        lua_setmetatable(L, -2)

        return 1

    # template<typename T, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6>  (duck typing has entered the chat)
    def constructor(L) -> "int":
        new(lua_newuserdata(L, len(val2user<T>))) val2user<T>(read<T1>(L, 2), read<T2>(L, 3), read<T3>(L, 4), read<T4>(L, 5), read<T5>(L, 6), read<T6>(L, 7))
        push_meta(L, class_name<typename class_type<T>.type>.name())
        lua_setmetatable(L, -2)

        return 1

    # template<typename T, typename T1, typename T2, typename T3, typename T4, typename T5>  (duck typing has entered the chat)
    def constructor(L) -> "int":
        new(lua_newuserdata(L, len(val2user<T>))) val2user<T>(read<T1>(L, 2), read<T2>(L, 3), read<T3>(L, 4), read<T4>(L, 5), read<T5>(L, 6))
        push_meta(L, class_name<typename class_type<T>.type>.name())
        lua_setmetatable(L, -2)

        return 1

    # template<typename T, typename T1, typename T2, typename T3, typename T4>  (duck typing has entered the chat)
    def constructor(L) -> "int":
        new(lua_newuserdata(L, len(val2user<T>))) val2user<T>(read<T1>(L, 2), read<T2>(L, 3), read<T3>(L, 4), read<T4>(L, 5))
        push_meta(L, class_name<typename class_type<T>.type>.name())
        lua_setmetatable(L, -2)

        return 1

    # template<typename T, typename T1, typename T2, typename T3>  (duck typing has entered the chat)
    def constructor(L) -> "int":
        new(lua_newuserdata(L, len(val2user<T>))) val2user<T>(read<T1>(L, 2), read<T2>(L, 3), read<T3>(L, 4))
        push_meta(L, class_name<typename class_type<T>.type>.name())
        lua_setmetatable(L, -2)

        return 1

    # template<typename T, typename T1, typename T2>  (duck typing has entered the chat)
    def constructor(L) -> "int":
        new(lua_newuserdata(L, len(val2user<T>))) val2user<T>(read<T1>(L, 2), read<T2>(L, 3))
        push_meta(L, class_name<typename class_type<T>.type>.name())
        lua_setmetatable(L, -2)

        return 1

    # template<typename T, typename T1>  (duck typing has entered the chat)
    def constructor(L) -> "int":
        new(lua_newuserdata(L, len(val2user<T>))) val2user<T>(read<T1>(L, 2))
        push_meta(L, class_name<typename class_type<T>.type>.name())
        lua_setmetatable(L, -2)

        return 1

    # template<typename T>  (duck typing has entered the chat)
    def constructor(L) -> "int":
        new(lua_newuserdata(L, len(val2user<T>))) val2user<T>()
        push_meta(L, class_name<typename class_type<T>.type>.name())
        lua_setmetatable(L, -2)

        return 1

    # destroyer
    # template<typename T>  (duck typing has entered the chat)
    def destroyer(L) -> "int":
        (lua_touserdata(L, 1)).~user()
        return 0


    #API warp for lua_getglobal
    # template <typename T>  (duck typing has entered the chat)
    def getglobal(L, name) -> "T":
        lua_getglobal(L, name)
        return pop<T>(L)

    #API warp for lua_setglobal
    # template <typename T>  (duck typing has entered the chat)
    def setglobal(L, name, object) -> None:
        push(L, object)
        lua_setglobal(L, name)

    # API register C functiong
    # template<typename F>  (duck typing has entered the chat)
    def def(L, name, func) -> None:
        lua_pushstring(L, name)
        lua_pushlightuserdata(L, func)
        push_functor(L, func)
        lua_setglobal(L, name)


    # API call lua func  {
    # template<typename RVal>  (duck typing has entered the chat)
    def call(L, name) -> "RVal":
        lua_pushcclosure(L, on_error, 0)
        errfunc = lua_gettop(L)

        lua_getglobal(L, name)
        if lua_isfunction(L, -1):
            if lua_pcall(L, 0, 1, errfunc) != 0:
                lua_pop(L, 1)
        else:
            print_error(L, "lua_tinker::call() attempt to call global `%s' (not a function)", name)

        lua_remove(L, -2)
        return pop<RVal>(L)

    # template<typename RVal, typename T1>  (duck typing has entered the chat)
    def call(L, name, arg) -> "RVal":
        lua_pushcclosure(L, on_error, 0)
        errfunc = lua_gettop(L)

        lua_getglobal(L, name)
        if lua_isfunction(L, -1):
            push(L, arg)
            if lua_pcall(L, 1, 1, errfunc) != 0:
                lua_pop(L, 1)
        else:
            print_error(L, "lua_tinker::call() attempt to call global `%s' (not a function)", name)

        lua_remove(L, -2)
        return pop<RVal>(L)

    # template<typename RVal, typename T1, typename T2>  (duck typing has entered the chat)
    def call(L, name, arg1, arg2) -> "RVal":
        lua_pushcclosure(L, on_error, 0)
        errfunc = lua_gettop(L)

        lua_getglobal(L, name)
        if lua_isfunction(L, -1):
            push(L, arg1)
            push(L, arg2)
            if lua_pcall(L, 2, 1, errfunc) != 0:
                lua_pop(L, 1)
        else:
            print_error(L, "lua_tinker::call() attempt to call global `%s' (not a function)", name)

        lua_remove(L, -2)
        return pop<RVal>(L)

    # template<typename RVal, typename T1, typename T2, typename T3>  (duck typing has entered the chat)
    def call(L, name, arg1, arg2, arg3) -> "RVal":
        lua_pushcclosure(L, on_error, 0)
        errfunc = lua_gettop(L)

        lua_getglobal(L, name)
        if lua_isfunction(L, -1):
            push(L, arg1)
            push(L, arg2)
            push(L, arg3)
            if lua_pcall(L, 3, 1, errfunc) != 0:
                lua_pop(L, 1)
        else:
            print_error(L, "lua_tinker::call() attempt to call global `%s' (not a function)", name)

        lua_remove(L, -2)
        return pop<RVal>(L)

    # template<typename RVal, typename T1, typename T2, typename T3, typename T4>  (duck typing has entered the chat)
    def call(L, name, arg1, arg2, arg3, arg4) -> "RVal":
        lua_pushcclosure(L, on_error, 0)
        errfunc = lua_gettop(L)

        lua_getglobal(L, name)
        if lua_isfunction(L, -1):
            push(L, arg1)
            push(L, arg2)
            push(L, arg3)
            push(L, arg4)
            if lua_pcall(L, 4, 1, errfunc) != 0:
                lua_pop(L, 1)
        else:
            print_error(L, "lua_tinker::call() attempt to call global `%s' (not a function)", name)

        lua_remove(L, -2)
        return pop<RVal>(L)

    # template<typename RVal, typename T1, typename T2, typename T3, typename T4, typename T5>  (duck typing has entered the chat)
    def call(L, name, arg1, arg2, arg3, arg4, arg5) -> "RVal":
        lua_pushcclosure(L, on_error, 0)
        errfunc = lua_gettop(L)

        lua_getglobal(L, name)
        if lua_isfunction(L, -1):
            push(L, arg1)
            push(L, arg2)
            push(L, arg3)
            push(L, arg4)
            push(L, arg5)
            if lua_pcall(L, 5, 1, errfunc) != 0:
                lua_pop(L, 1)
        else:
            print_error(L, "lua_tinker::call() attempt to call global `%s' (not a function)", name)

        lua_remove(L, -2)
        return pop<RVal>(L)

    # template<typename RVal, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6>  (duck typing has entered the chat)
    def call(L, name, arg1, arg2, arg3, arg4, arg5, arg6) -> "RVal":
        lua_pushcclosure(L, on_error, 0)
        errfunc = lua_gettop(L)

        lua_getglobal(L, name)
        if lua_isfunction(L, -1):
            push(L, arg1)
            push(L, arg2)
            push(L, arg3)
            push(L, arg4)
            push(L, arg5)
            push(L, arg6)
            if lua_pcall(L, 6, 1, errfunc) != 0:
                lua_pop(L, 1)
        else:
            print_error(L, "lua_tinker::call() attempt to call global `%s' (not a function)", name)

        lua_remove(L, -2)
        return pop<RVal>(L)

    # template<typename RVal, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6, typename T7>  (duck typing has entered the chat)
    def call(L, name, arg1, arg2, arg3, arg4, arg5, arg6, arg7) -> "RVal":
        lua_pushcclosure(L, on_error, 0)
        errfunc = lua_gettop(L)

        lua_getglobal(L, name)
        if lua_isfunction(L, -1):
            push(L, arg1)
            push(L, arg2)
            push(L, arg3)
            push(L, arg4)
            push(L, arg5)
            push(L, arg6)
            push(L, arg7)
            if lua_pcall(L, 7, 1, errfunc) != 0:
                lua_pop(L, 1)
        else:
            print_error(L, "lua_tinker::call() attempt to call global `%s' (not a function)", name)

        lua_remove(L, -2)
        return pop<RVal>(L)

    # template<typename RVal, typename T1, typename T2, typename T3, typename T4, typename T5, typename T6, typename T7, typename T8>  (duck typing has entered the chat)
    def call(L, name, arg1, arg2, arg3, arg4, arg5, arg6, arg7, arg8) -> "RVal":
        lua_pushcclosure(L, on_error, 0)
        errfunc = lua_gettop(L)

        lua_getglobal(L, name)
        if lua_isfunction(L, -1):
            push(L, arg1)
            push(L, arg2)
            push(L, arg3)
            push(L, arg4)
            push(L, arg5)
            push(L, arg6)
            push(L, arg7)
            push(L, arg8)
            if lua_pcall(L, 8, 1, errfunc) != 0:
                lua_pop(L, 1)
        else:
            print_error(L, "lua_tinker::call() attempt to call global `%s' (not a function)", name)

        lua_remove(L, -2)
        return pop<RVal>(L)
    # }



    # class helper
    def meta_get(L) -> "int": ...
    def meta_set(L) -> "int": ...
    def push_meta(L, name) -> None: ...

    # template<typename T>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class class_name:
        # global name
        def name(self, name=None) -> "char":
            temp = ""
            if name:
                strcpy(temp, name)
            return temp

    # API class init impork C++ Class
    # template<typename T>  (duck typing has entered the chat)
    def class_add(L, name) -> None:
        class_name<T>.name(name)

        lua_newtable(L)

        lua_pushstring(L, "__name")
        lua_pushstring(L, name)
        lua_rawset(L, -3)

        lua_pushstring(L, "__index")
        lua_pushcclosure(L, meta_get, 0)
        lua_rawset(L, -3)

        lua_pushstring(L, "__newindex")
        lua_pushcclosure(L, meta_set, 0)
        lua_rawset(L, -3)

        lua_pushstring(L, "__gc")
        lua_pushcclosure(L, destroyer<T>, 0)
        lua_rawset(L, -3)

        lua_setglobal(L, name)

    # API Tinker Class Inheritence
    # template<typename T, typename P>  (duck typing has entered the chat)
    def class_inh(L) -> None:
        push_meta(L, class_name<T>.name())
        if lua_istable(L, -1):
            lua_pushstring(L, "__parent")
            push_meta(L, class_name<P>.name())
            lua_rawset(L, -3)
        lua_pop(L, 1)

    # API Tinker Class Constructor
    # template<typename Class, typename F>  (duck typing has entered the chat)
    def class_con(L, func) -> None:
        push_meta(L, class_name<Class>.name())
        if lua_istable(L, -1):
            lua_newtable(L)
            lua_pushstring(L, "__call")
            lua_pushcclosure(L, func, 0)
            lua_rawset(L, -3)
            lua_setmetatable(L, -2)
        lua_pop(L, 1)

    # API Tinker Class Functions import C++ Class member func
    # template<typename Class, typename F>  (duck typing has entered the chat)
    def class_def(L, name, func) -> None:
        push_meta(L, class_name<Class>.name())
        if lua_istable(L, -1):
            lua_pushstring(L, name)
            new(lua_newuserdata(L, len(F))) F(func)
            push_functor(L, func)
            lua_rawset(L, -3)
        lua_pop(L, 1)

    # API Tinker Class member Variables
    # template<typename T, typename BASE, typename VAR>  (duck typing has entered the chat)
    def class_mem(L, name, val) -> None:
        push_meta(L, class_name<T>.name())
        if lua_istable(L, -1):
            lua_pushstring(L, name)
            new(lua_newuserdata(L, len(mem_var<BASE, VAR>))) mem_var<BASE, VAR>(val)
            lua_rawset(L, -3)
        lua_pop(L, 1)


    # Table Object on Stack
    @dataclass  # was a struct
    class table_obj:
        def __init__(self, L, index): ...
        def __del__(self): ...

        def inc_ref(self) -> None: ...
        def dec_ref(self) -> None: ...

        def validate(self) -> "bool": ...
        def size(self) -> "int":
            if validate():
                lua_pushinteger(m_L, luaL_len(m_L, m_index))  #only use in table here
                return pop<int>(m_L)
            else:
                return 0

        # template<typename T>  (duck typing has entered the chat)
        def set(self, index, object) -> None:
            if validate():
                lua_pushinteger(m_L, index)
                push(m_L, object)
                lua_settable(m_L, m_index)

        # template<typename T>  (duck typing has entered the chat)
        def set(self, name, object) -> None:
            if validate():
                lua_pushstring(m_L, name)
                push(m_L, object)
                lua_settable(m_L, m_index)

        #add by szd [2010/04/06]
        # template <typename T>  (duck typing has entered the chat)
        def rawset(self, index, object) -> None:
            if validate():
                lua_pushinteger(m_L, index)
                push(m_L, object)
                lua_rawseti(m_L, m_index, index)

        # template <typename T>  (duck typing has entered the chat)
        def rawset(self, name, object) -> None:
            if validate():
                lua_pushstring(m_L, name)
                push(m_L, object)
                lua_rawset(m_L, m_index)

        # template<typename T>  (duck typing has entered the chat)
        def get(self, index) -> "T":
            assert(index <= size() and "lua_tinker::table_obj::get index should <= size()")
            if validate():
                lua_pushinteger(m_L, index)
                lua_gettable(m_L, m_index)
            else:
                lua_pushnil(m_L)

            return pop<T>(m_L)


        # template<typename T>  (duck typing has entered the chat)
        def get(self, name) -> "T":
            if validate():
                lua_pushstring(m_L, name)
                lua_gettable(m_L, m_index)
            else:
                lua_pushnil(m_L)

            return pop<T>(m_L)



        # template <typename T>  (duck typing has entered the chat)
        def rawget(self, index) -> "T":
            assert(index <= size() and "lua_tinker::table_obj::get index should <= size()")
            if validate():
                lua_rawgeti(m_L, m_index, index)
            else:
                lua_pushnil(m_L)

            return pop<T>(m_L)

        # template<typename T>  (duck typing has entered the chat)
        def rawget(self, name) -> "T":
            if validate():
                lua_pushstring(m_L, name)
                lua_rawget(m_L, m_index)
            else:
                lua_pushnil(m_L)

            return pop<T>(m_L)

        def getIndex(self) -> "int":
            return m_index

        # private:  (we are all consenting adults here)
        self.m_L: "lua_State" = None
        self.m_index: "int" = None
        self.m_pointer: "void" = None
        self.m_ref: "int" = None



    # Table Object Holder
    @dataclass  # was a struct
    class table:
        def __init__(self, L, index): ...
        def __init__(self, L, name): ...
        #  table(lua_State* L);
        #  table(const table& input);

        def __del__(self): ...

        # template<typename T>  (duck typing has entered the chat)
        def set(self, index, object) -> None:
            m_obj.set(index, object)

        # template<typename T>  (duck typing has entered the chat)
        def set(self, name, object) -> None:
            m_obj.set(name, object)

        # template<typename T>  (duck typing has entered the chat)
        def rawset(self, index, object) -> None:
            m_obj.rawset(index, object)

        # template<typename T>  (duck typing has entered the chat)
        def rawset(self, name, object) -> None:
            m_obj.rawset(name, object)

        # template<typename T>  (duck typing has entered the chat)
        def get(self, index) -> "T":
            return m_obj.get<T>(index)

        # template<typename T>  (duck typing has entered the chat)
        def get(self, name) -> "T":
            return m_obj.get<T>(name)

        # template<typename T>  (duck typing has entered the chat)
        def rawget(self, index) -> "T":
            return m_obj.rawget<T>(index)

        # template<typename T>  (duck typing has entered the chat)
        def rawget(self, name) -> "T":
            return m_obj.rawget<T>(name)

        #////////////////////////////////////////////////////////////////////////
        #NOTE size just return int key size, other type key not
        def size(self) -> "int":
            return m_obj.size()

        def empty(self) -> "bool":
            return m_obj.size() == 0

        def getIndex(self) -> "int":
            return m_obj.getIndex()


        # private:  (we are all consenting adults here)
        self.m_obj: "table_obj" = None

# namespace lua_tinker


# #endif //_LUA_TINKER_H_
