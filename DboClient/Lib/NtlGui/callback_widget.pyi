# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/callback_widget.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/callback_widget.h` (171 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# =======================================================================================
# //  Copyright  : (주)NTL-INC  , www.ntl-inc.com			                              //
# //  Version    : 0.1                                                                   //
# //  Author     : 장 형 석                                                              //
# //  E-mail     : jhssugi@hanmail.net                                                   //
# //  -----------------------------------------------------------------------------------//
# //  Engine Name : 해당사항 없음.                                                       //
# //  Name       : Callback Widget.													                              //
# //  Data       : 2002 . 12. 27                                                          //
# //  File Des.  : callback widget																												//
# =======================================================================================

# #ifndef __CALLBACKWIDGET_H__  (preprocessor? i barely know her)
__CALLBACKWIDGET_H__ = True

CPARAM = int

class CCallback_Param0:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def Call(self, arg1) -> "int": ...

# template <class Callbackclass>  (duck typing has entered the chat)
class CCallback_Widget0(CCallback_Param0):
    # public:  (we are all consenting adults here)

    # typedef int (Callbackclass::*Callback)(VOID)

    #: Method Slot V0 Constructor
    def __init__(self, cbclass, callback):
        super().__init__()  # was a C++ initializer list: m_cbclass(cbclass), m_callback(callback)

        def Call(self, arg1) -> "int":
            return (m_cbclass.*m_callback)()

    # public:  (we are all consenting adults here)

    self.m_cbclass: "Callbackclass" = None
    self.m_callback: "Callback" = None


class CCallback_Param1:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def Call(self, param1) -> "int": ...

# template <class Callbackclass>  (duck typing has entered the chat)
class CCallback_Widget1(CCallback_Param1):
    # public:  (we are all consenting adults here)

    # typedef int (Callbackclass::*Callback)(CPARAM param1)

    #: Method Slot V0 Constructor
    def __init__(self, cbclass, callback):
        super().__init__()  # was a C++ initializer list: m_cbclass(cbclass), m_callback(callback)

        def Call(self, param1) -> "int":
            return (m_cbclass.*m_callback)(param1)

    # public:  (we are all consenting adults here)

    self.m_cbclass: "Callbackclass" = None
    self.m_callback: "Callback" = None


class CCallback_Param2:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def Call(self, param1, param2) -> "int": ...

# template <class Callbackclass>  (duck typing has entered the chat)
class CCallback_Widget2(CCallback_Param2):
    # public:  (we are all consenting adults here)

    # typedef int (Callbackclass::*Callback)(CPARAM param1,CPARAM param2)

    def __init__(self, cbclass, callback):
        super().__init__()  # was a C++ initializer list: m_cbclass(cbclass), m_callback(callback)

        def Call(self, param1, param2) -> "int":
            return (m_cbclass.*m_callback)(param1,param2)

    # public:  (we are all consenting adults here)

    self.m_cbclass: "Callbackclass" = None
    self.m_callback: "Callback" = None

class CCallback_Param3:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def Call(self, param1, param2, param3) -> "int": ...

# template <class Callbackclass>  (duck typing has entered the chat)
class CCallback_Widget3(CCallback_Param3):
    # public:  (we are all consenting adults here)

    # typedef int (Callbackclass::*Callback)(CPARAM param1,CPARAM param2,CPARAM param3)

    #: Method Slot V0 Constructor
    def __init__(self, cbclass, callback):
        super().__init__()  # was a C++ initializer list: m_cbclass(cbclass), m_callback(callback)

        def Call(self, param1, param2, param3) -> "int":
            return (m_cbclass.*m_callback)(param1,param2,param3)

    # public:  (we are all consenting adults here)

    self.m_cbclass: "Callbackclass" = None
    self.m_callback: "Callback" = None


class CCallback_Param4:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def Call(self, param1, param2, param3, param4) -> "int": ...

# template <class Callbackclass>  (duck typing has entered the chat)
class CCallback_Widget4(CCallback_Param4):
    # public:  (we are all consenting adults here)

    # typedef int (Callbackclass::*Callback)(CPARAM param1,CPARAM param2,CPARAM param3,CPARAM param4)

    #: Method Slot V0 Constructor
    def __init__(self, cbclass, callback):
        super().__init__()  # was a C++ initializer list: m_cbclass(cbclass), m_callback(callback)

        def Call(self, param1, param2, param3, param4) -> "int":
            return (m_cbclass.*m_callback)(param1,param2,param3,param4)

    # public:  (we are all consenting adults here)

    self.m_cbclass: "Callbackclass" = None
    self.m_callback: "Callback" = None

# #endif
