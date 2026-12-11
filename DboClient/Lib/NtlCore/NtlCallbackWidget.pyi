# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlCallbackWidget.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlCallbackWidget.h` (326 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlCallbackWidget.h
# Author		: HyungSuk, Jang
# Copyright	: (占쏙옙)NTL
# Date			: 2005. 8. 22
# Abstract		: callback widget
#
# Desc         :
#


# #ifndef __NTL_CALLBACKWIDGET_H__  (preprocessor? i barely know her)
__NTL_CALLBACKWIDGET_H__ = True

class CNtlCallbackParam0:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def Call(self) -> "int": ...

# template <class Callbackclass>  (duck typing has entered the chat)
class CNtlCallbackWidget0(CNtlCallbackParam0):
    # public:  (we are all consenting adults here)

    # typedef int (Callbackclass::*Callback)(void)

    #: Method Slot V0 Constructor
    def __init__(self, cbclass, callback):
        super().__init__()  # was a C++ initializer list: m_cbclass(cbclass), m_callback(callback)

        def Call(self) -> "int":
            return (m_cbclass.*m_callback)()

    # public:  (we are all consenting adults here)

    self.m_cbclass: "Callbackclass" = None
    self.m_callback: "Callback" = None


class CNtlCallbackParam1:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def Call(self, param1) -> "int": ...

# template <class Callbackclass>  (duck typing has entered the chat)
class CNtlCallbackWidget1(CNtlCallbackParam1):
    # public:  (we are all consenting adults here)

    # typedef int (Callbackclass::*Callback)(uintptr_t param1)

    #: Method Slot V0 Constructor
    def __init__(self, cbclass, callback):
        super().__init__()  # was a C++ initializer list: m_cbclass(cbclass), m_callback(callback)

        def Call(self, param1) -> "int":
            return (m_cbclass.*m_callback)(param1)

    # public:  (we are all consenting adults here)

    self.m_cbclass: "Callbackclass" = None
    self.m_callback: "Callback" = None

class CNtlCallbackParam2:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def Call(self, param1, param2) -> "int": ...

# template <class Callbackclass>  (duck typing has entered the chat)
class CNtlCallbackWidget2(CNtlCallbackParam2):
    # public:  (we are all consenting adults here)

    # typedef int (Callbackclass::*Callback)(uintptr_t param1,uintptr_t param2)

    def __init__(self, cbclass, callback):
        super().__init__()  # was a C++ initializer list: m_cbclass(cbclass), m_callback(callback)

        def Call(self, param1, param2) -> "int":
            return (m_cbclass.*m_callback)(param1,param2)

    # public:  (we are all consenting adults here)

    self.m_cbclass: "Callbackclass" = None
    self.m_callback: "Callback" = None

class CNtlCallbackParam3:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def Call(self, param1, param2, param3) -> "int": ...

# template <class Callbackclass>  (duck typing has entered the chat)
class CNtlCallbackWidget3(CNtlCallbackParam3):
    # public:  (we are all consenting adults here)

    # typedef int (Callbackclass::*Callback)(unsigned int param1, unsigned int param2, unsigned int param3)

    #: Method Slot V0 Constructor
    def __init__(self, cbclass, callback):
        super().__init__()  # was a C++ initializer list: m_cbclass(cbclass), m_callback(callback)

def Call(param1, param2, param3) -> "int":
    return (m_cbclass.*m_callback)(param1, param2, param3)

# public:  (we are all consenting adults here)

m_cbclass: "Callbackclass" = None
m_callback: "Callback" = None


class CNtlCallbackParam4:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def Call(self, param1, param2, param3, param4) -> "int": ...

# template <class Callbackclass>  (duck typing has entered the chat)
class CNtlCallbackWidget4(CNtlCallbackParam4):
    # public:  (we are all consenting adults here)

    # typedef int (Callbackclass::*Callback)(unsigned int param1, unsigned int param2, unsigned int param3, unsigned int param4)

    #: Method Slot V0 Constructor
    def __init__(self, cbclass, callback):
        super().__init__()  # was a C++ initializer list: m_cbclass(cbclass), m_callback(callback)

def Call(param1, param2, param3, param4) -> "int":
    return (m_cbclass.*m_callback)(param1, param2, param3, param4)

# public:  (we are all consenting adults here)

m_cbclass: "Callbackclass" = None
m_callback: "Callback" = None


class CNtlCallbackVPParam1:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def Call(self, param1) -> "int": ...

# template <class Callbackclass>  (duck typing has entered the chat)
class CNtlCallbackVPWidget1(CNtlCallbackVPParam1):
    # public:  (we are all consenting adults here)

    # typedef int (Callbackclass::*Callback)(void* param1)

    #: Method Slot V0 Constructor
    def __init__(self, cbclass, callback):
        super().__init__()  # was a C++ initializer list: m_cbclass(cbclass), m_callback(callback)

        def Call(self, param1) -> "int":
            return (m_cbclass.*m_callback)(param1)

    # public:  (we are all consenting adults here)

    self.m_cbclass: "Callbackclass" = None
    self.m_callback: "Callback" = None

class CNtlCallbackVPParam2:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def Call(self, param1, param2) -> "int": ...

# template <class Callbackclass>  (duck typing has entered the chat)
class CNtlCallbackVPWidget2(CNtlCallbackVPParam2):
    # public:  (we are all consenting adults here)

    # typedef int (Callbackclass::*Callback)( void* param1, void* param2 )

    def __init__(self, cbclass, callback):
        super().__init__()  # was a C++ initializer list: m_cbclass(cbclass), m_callback(callback)

        def Call(self, param1, param2) -> "int":
            return (m_cbclass.*m_callback)( param1, param2 )

    # public:  (we are all consenting adults here)

    self.m_cbclass: "Callbackclass" = None
    self.m_callback: "Callback" = None


class CNtlCallbackVPParam3:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def Call(self, param1, param2, param3) -> "int": ...

# template <class Callbackclass>  (duck typing has entered the chat)
class CNtlCallbackVPWidget3(CNtlCallbackVPParam3):
    # public:  (we are all consenting adults here)

    # typedef int (Callbackclass::* Callback)(void* param1, void* param2, void* param3)

    def __init__(self, cbclass, callback):
        super().__init__()  # was a C++ initializer list: m_cbclass(cbclass), m_callback(callback)

def Call(param1, param2, param3) -> "int":
    return (m_cbclass.*m_callback)(param1, param2, param3)

# public:  (we are all consenting adults here)

m_cbclass: "Callbackclass" = None
m_callback: "Callback" = None


class CNtlCallbackParam1bool:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def Call(self, param1) -> "int": ...

# template <class Callbackclass>  (duck typing has entered the chat)
class CNtlCallbackWidget1bool(CNtlCallbackParam1bool):
    # public:  (we are all consenting adults here)

    # typedef int (Callbackclass::*Callback)(bool param1)

    #: Method Slot V0 Constructor
    def __init__(self, cbclass, callback):
        super().__init__()  # was a C++ initializer list: m_cbclass(cbclass), m_callback(callback)

        def Call(self, param1) -> "int":
            return (m_cbclass.*m_callback)(param1)

    # public:  (we are all consenting adults here)

    self.m_cbclass: "Callbackclass" = None
    self.m_callback: "Callback" = None

class CNtlCallbackParam1float:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def Call(self, param1) -> "int": ...

# template <class Callbackclass>  (duck typing has entered the chat)
class CNtlCallbackWidget1float(CNtlCallbackParam1float):
    # public:  (we are all consenting adults here)

    # typedef int (Callbackclass::*Callback)(float param1)

    #: Method Slot V0 Constructor
    def __init__(self, cbclass, callback):
        super().__init__()  # was a C++ initializer list: m_cbclass(cbclass), m_callback(callback)

        def Call(self, param1) -> "int":
            return (m_cbclass.*m_callback)(param1)

    # public:  (we are all consenting adults here)

    self.m_cbclass: "Callbackclass" = None
    self.m_callback: "Callback" = None

# #endif
