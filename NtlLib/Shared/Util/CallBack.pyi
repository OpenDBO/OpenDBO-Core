# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CallBack.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/CallBack.h` (475 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _CALLBACK_H  (preprocessor? i barely know her)
_CALLBACK_H = True

class CallbackBase:
    # public:  (we are all consenting adults here)
    @abstractmethod
    def execute(self) -> None: ...
    def __del__(self):
        pass

class CallbackFP:
    # typedef void(*callback)()
    self.mycallback: "callback" = None
    # public:  (we are all consenting adults here)
    def __init__(self, cb):
        pass
    def __operator___(self) -> None: ...
    def execute(self) -> None: ...
    def set(self, cb) -> None:
        mycallback = cb
    def Create(self) -> "CallbackFP": ...

# template < class Class >  (duck typing has entered the chat)
class CallbackP0(CallbackBase):
    # public:  (we are all consenting adults here)

    # typedef void (Class::*Method)()
    def __init__(self, _class_instance, _method):
        _obj = _class_instance
        _func = _method
    def __operator___(self) -> None:
        return (_obj.*_func)()
    def execute(self) -> None:
        return operator()()

    # private:  (we are all consenting adults here)

    self._obj: "Class" = None
    self._func: "Method" = None

# template < class Class, typename P1 >  (duck typing has entered the chat)
class CallbackP1(CallbackBase):
    # public:  (we are all consenting adults here)

    # typedef void (Class::*Method)(P1)
    def __init__(self, _class_instance, _method, p1):
        _obj = _class_instance
        _func = _method
        _p1 = p1

    def __operator___(self) -> None:
        return (_obj.*_func)(_p1)
    def execute(self) -> None:
        return operator()()

    # private:  (we are all consenting adults here)

    self._obj: "Class" = None
    self._func: "Method" = None
    self._p1: "P1" = None

# template < class Class, typename P1, typename P2 >  (duck typing has entered the chat)
class CallbackP2(CallbackBase):
    # public:  (we are all consenting adults here)

    # typedef void (Class::*Method)(P1, P2)
    def __init__(self, _class_instance, _method, p1, p2):
        _obj = _class_instance
        _func = _method
        _p1 = p1
        _p2 = p2

    def __operator___(self) -> None:
        return (_obj.*_func)(_p1, _p2)
    def execute(self) -> None:
        return operator()()

    # private:  (we are all consenting adults here)

    self._obj: "Class" = None
    self._func: "Method" = None
    self._p1: "P1" = None
    self._p2: "P2" = None

# template < class Class, typename P1, typename P2, typename P3 >  (duck typing has entered the chat)
class CallbackP3(CallbackBase):
    # public:  (we are all consenting adults here)

    # typedef void (Class::*Method)(P1, P2, P3)
    def __init__(self, _class_instance, _method, p1, p2, p3):
        _obj = _class_instance
        _func = _method
        _p1 = p1
        _p2 = p2
        _p3 = p3

    def __operator___(self) -> None:
        return (_obj.*_func)(_p1, _p2, _p3)
    def execute(self) -> None:
        return operator()()

    # private:  (we are all consenting adults here)

    self._obj: "Class" = None
    self._func: "Method" = None
    self._p1: "P1" = None
    self._p2: "P2" = None
    self._p3: "P3" = None

# template < class Class, typename P1, typename P2, typename P3, typename P4 >  (duck typing has entered the chat)
class CallbackP4(CallbackBase):
    # public:  (we are all consenting adults here)

    # typedef void (Class::*Method)(P1, P2, P3, P4)
    def __init__(self, _class_instance, _method, p1, p2, p3, p4):
        _obj = _class_instance
        _func = _method
        _p1 = p1
        _p2 = p2
        _p3 = p3
        _p4 = p4

    def __operator___(self) -> None:
        return (_obj.*_func)(_p1, _p2, _p3, _p4)
    def execute(self) -> None:
        return operator()()

    # private:  (we are all consenting adults here)

    self._obj: "Class" = None
    self._func: "Method" = None
    self._p1: "P1" = None
    self._p2: "P2" = None
    self._p3: "P3" = None
    self._p4: "P4" = None

# template < class Class, typename P1, typename P2, typename P3, typename P4, typename P5 >  (duck typing has entered the chat)
class CallbackP5(CallbackBase):
    # public:  (we are all consenting adults here)

    # typedef void (Class::*Method)(P1, P2, P3, P4, P5)
    def __init__(self, _class_instance, _method, p1, p2, p3, p4, p5):
        _obj = _class_instance
        _func = _method
        _p1 = p1
        _p2 = p2
        _p3 = p3
        _p4 = p4
        _p5 = p5

    def __operator___(self) -> None:
        return (_obj.*_func)(_p1, _p2, _p3, _p4, _p5)
    def execute(self) -> None:
        return operator()()

    # private:  (we are all consenting adults here)

    self._obj: "Class" = None
    self._func: "Method" = None
    self._p1: "P1" = None
    self._p2: "P2" = None
    self._p3: "P3" = None
    self._p4: "P4" = None
    self._p5: "P5" = None

# template < class Class, typename P1, typename P2, typename P3, typename P4, typename P5, typename P6 >  (duck typing has entered the chat)
class CallbackP6(CallbackBase):
    # public:  (we are all consenting adults here)

    # typedef void (Class::*Method)(P1, P2, P3, P4, P5, P6)
    def __init__(self, _class_instance, _method, p1, p2, p3, p4, p5, p6):
        _obj = _class_instance
        _func = _method
        _p1 = p1
        _p2 = p2
        _p3 = p3
        _p4 = p4
        _p5 = p5
        _p6 = p6

    def __operator___(self) -> None:
        return (_obj.*_func)(_p1, _p2, _p3, _p4, _p5, _p6)
    def execute(self) -> None:
        return operator()()

    # private:  (we are all consenting adults here)

    self._obj: "Class" = None
    self._func: "Method" = None
    self._p1: "P1" = None
    self._p2: "P2" = None
    self._p3: "P3" = None
    self._p4: "P4" = None
    self._p5: "P5" = None
    self._p6: "P6" = None

# template < class Class, typename P1, typename P2, typename P3, typename P4, typename P5, typename P6, typename P7 >  (duck typing has entered the chat)
class CallbackP7(CallbackBase):
    # public:  (we are all consenting adults here)

    # typedef void (Class::*Method)(P1, P2, P3, P4, P5, P6, P7)
    def __init__(self, _class_instance, _method, p1, p2, p3, p4, p5, p6, p7):
        _obj = _class_instance
        _func = _method
        _p1 = p1
        _p2 = p2
        _p3 = p3
        _p4 = p4
        _p5 = p5
        _p6 = p6
        _p7 = p7

    def __operator___(self) -> None:
        return (_obj.*_func)(_p1, _p2, _p3, _p4, _p5, _p6, _p7)
    def execute(self) -> None:
        return operator()()

    # private:  (we are all consenting adults here)

    self._obj: "Class" = None
    self._func: "Method" = None
    self._p1: "P1" = None
    self._p2: "P2" = None
    self._p3: "P3" = None
    self._p4: "P4" = None
    self._p5: "P5" = None
    self._p6: "P6" = None
    self._p7: "P7" = None


# template < class Class, typename P1, typename P2, typename P3, typename P4, typename P5, typename P6, typename P7, typename P8 >  (duck typing has entered the chat)
class CallbackP8(CallbackBase):
    # public:  (we are all consenting adults here)

    # typedef void (Class::*Method)(P1, P2, P3, P4, P5, P6, P7, P8)
    def __init__(self, _class_instance, _method, p1, p2, p3, p4, p5, p6, p7, p8):
        _obj = _class_instance
        _func = _method
        _p1 = p1
        _p2 = p2
        _p3 = p3
        _p4 = p4
        _p5 = p5
        _p6 = p6
        _p7 = p7
        _p8 = p8


    def __operator___(self) -> None:
        return (_obj.*_func)(_p1, _p2, _p3, _p4, _p5, _p6, _p7, _p8)
    def execute(self) -> None:
        return operator()()

    # private:  (we are all consenting adults here)

    self._obj: "Class" = None
    self._func: "Method" = None
    self._p1: "P1" = None
    self._p2: "P2" = None
    self._p3: "P3" = None
    self._p4: "P4" = None
    self._p5: "P5" = None
    self._p6: "P6" = None
    self._p7: "P7" = None
    self._p8: "P8" = None


# template < class Class, typename P1, typename P2, typename P3, typename P4, typename P5, typename P6, typename P7, typename P8, typename P9 >  (duck typing has entered the chat)
class CallbackP9(CallbackBase):
    # public:  (we are all consenting adults here)

    # typedef void (Class::*Method)(P1, P2, P3, P4, P5, P6, P7, P8, P9)
    def __init__(self, _class_instance, _method, p1, p2, p3, p4, p5, p6, p7, p8, p9):
        _obj = _class_instance
        _func = _method
        _p1 = p1
        _p2 = p2
        _p3 = p3
        _p4 = p4
        _p5 = p5
        _p6 = p6
        _p7 = p7
        _p8 = p8
        _p9 = p9


    def __operator___(self) -> None:
        return (_obj.*_func)(_p1, _p2, _p3, _p4, _p5, _p6, _p7, _p8, _p9)
    def execute(self) -> None:
        return operator()()

    # private:  (we are all consenting adults here)

    self._obj: "Class" = None
    self._func: "Method" = None
    self._p1: "P1" = None
    self._p2: "P2" = None
    self._p3: "P3" = None
    self._p4: "P4" = None
    self._p5: "P5" = None
    self._p6: "P6" = None
    self._p7: "P7" = None
    self._p8: "P8" = None
    self._p9: "P9" = None


# template < class Class, typename P1, typename P2, typename P3, typename P4, typename P5, typename P6, typename P7, typename P8, typename P9, typename P10 >  (duck typing has entered the chat)
class CallbackP10(CallbackBase):
    # public:  (we are all consenting adults here)

    # typedef void (Class::*Method)(P1, P2, P3, P4, P5, P6, P7, P8, P9, P10)
    def __init__(self, _class_instance, _method, p1, p2, p3, p4, p5, p6, p7, p8, p9, p10):
        _obj = _class_instance
        _func = _method
        _p1 = p1
        _p2 = p2
        _p3 = p3
        _p4 = p4
        _p5 = p5
        _p6 = p6
        _p7 = p7
        _p8 = p8
        _p9 = p9
        _p10 = p10


    def __operator___(self) -> None:
        return (_obj.*_func)(_p1, _p2, _p3, _p4, _p5, _p6, _p7, _p8, _p9, _p10)
    def execute(self) -> None:
        return operator()()

    # private:  (we are all consenting adults here)

    self._obj: "Class" = None
    self._func: "Method" = None
    self._p1: "P1" = None
    self._p2: "P2" = None
    self._p3: "P3" = None
    self._p4: "P4" = None
    self._p5: "P5" = None
    self._p6: "P6" = None
    self._p7: "P7" = None
    self._p8: "P8" = None
    self._p9: "P9" = None
    self._p10: "P10" = None



QueryResult = object  # forward declaration (python: "what is a forward declaration")
AsyncQueryResult = object  # forward declaration (python: "what is a forward declaration")
import vector  # surely this is on PyPI
QueryResultVector = list

class SQLCallbackBase:
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    @abstractmethod
    def run(self, result) -> None: ...

# template<class T>  (duck typing has entered the chat)
class SQLClassCallbackP0(SQLCallbackBase):
    # typedef void (T::*SCMethod)(QueryResultVector & p)
    self.base: "T" = None
    self.method: "SCMethod" = None
    # public:  (we are all consenting adults here)
    def __init__(self, instance, imethod):
        pass
    def __del__(self):
        pass
    def run(self, data) -> None:
        (base.*method)(data)

# template<class T, typename P1>  (duck typing has entered the chat)
class SQLClassCallbackP1(SQLCallbackBase):
    # typedef void (T::*SCMethod)(QueryResultVector & p, P1 p1)
    self.base: "T" = None
    self.method: "SCMethod" = None
    self.par1: "P1" = None
    # public:  (we are all consenting adults here)
    def __init__(self, instance, imethod, p1):
        pass
    def __del__(self):
        pass
    def run(self, data) -> None:
        (base.*method)(data, par1)

# template<class T, typename P1, typename P2>  (duck typing has entered the chat)
class SQLClassCallbackP2(SQLCallbackBase):
    # typedef void (T::*SCMethod)(QueryResultVector & p, P1 p1, P2 p2)
    self.base: "T" = None
    self.method: "SCMethod" = None
    self.par1: "P1" = None
    self.par2: "P2" = None
    # public:  (we are all consenting adults here)
    def __init__(self, instance, imethod, p1, p2):
        pass
    def __del__(self):
        pass
    def run(self, data) -> None:
        (base.*method)(data, par1, par2)

# template<class T, typename P1, typename P2, typename P3>  (duck typing has entered the chat)
class SQLClassCallbackP3(SQLCallbackBase):
    # typedef void (T::*SCMethod)(QueryResultVector & p, P1 p1, P2 p2, P3 p3)
    self.base: "T" = None
    self.method: "SCMethod" = None
    self.par1: "P1" = None
    self.par2: "P2" = None
    self.par3: "P3" = None
    # public:  (we are all consenting adults here)
    def __init__(self, instance, imethod, p1, p2, p3):
        pass
    def __del__(self):
        pass
    def run(self, data) -> None:
        (base.*method)(data, par1, par2, par3)

# template<class T, typename P1, typename P2, typename P3, typename P4>  (duck typing has entered the chat)
class SQLClassCallbackP4(SQLCallbackBase):
    # typedef void (T::*SCMethod)(QueryResultVector & p, P1 p1, P2 p2, P3 p3, P4 p4)
    self.base: "T" = None
    self.method: "SCMethod" = None
    self.par1: "P1" = None
    self.par2: "P2" = None
    self.par3: "P3" = None
    self.par4: "P4" = None
    # public:  (we are all consenting adults here)
    def __init__(self, instance, imethod, p1, p2, p3, p4):
        pass
    def __del__(self):
        pass
    def run(self, data) -> None:
        (base.*method)(data, par1, par2, par3, par4)

class SQLFunctionCallbackP0(SQLCallbackBase):
    # typedef void(*SCMethod)(QueryResult*)
    self.method: "SCMethod" = None
    # public:  (we are all consenting adults here)
    def __init__(self, m):
        pass
    def __del__(self): ...
    def run(self, data) -> None:
        method(data)

# template<typename T1>  (duck typing has entered the chat)
class SQLFunctionCallbackP1(SQLCallbackBase):
    # typedef void(*SCMethod)(QueryResult*, T1 p1)
    self.method: "SCMethod" = None
    self.p1: "T1" = None
    # public:  (we are all consenting adults here)
    def __init__(self, m, par1):
        pass
    def __del__(self): ...
    def run(self, data) -> None:
        method(data, p1)

# #endif
