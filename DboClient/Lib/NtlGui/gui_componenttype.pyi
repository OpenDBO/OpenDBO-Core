# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_componenttype.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_componenttype.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_COMPONENTTYPE_H__  (preprocessor? i barely know her)
__GUI_COMPONENTTYPE_H__ = True

from gui_define import *  # noqa: F403 (it is fine)

START_GUI

CComponent = object  # forward declaration (python: "what is a forward declaration")
CSurfaceManager = object  # forward declaration (python: "what is a forward declaration")

#: Component Type
class CComponentType:
    # public:  (we are all consenting adults here)
    #! Construction:
    #: component type 생성자.
    def __init__(self):
        pass

    #: component type 소멸자.
    def __del__(self):
        pass

    #: create component
    @abstractmethod
    def CreateComponent(self, pParent, pSurfaceManager) -> "CComponent": ...

    #: Has option
    def HasOption(self, optionname) -> "bool":
        return m_stlOption.find(optionname) != m_stlOption.end()

    @dataclass  # was a struct
    class SOptionType:
        class EDatatype(IntEnum):
            STRING = auto()
            BOOL = auto()
            NUMBER = auto()
    #: Options

    stlOPTION_MAP = dict
    self.m_stlOption: "stlOPTION_MAP" = None


END_GUI

# #endif
