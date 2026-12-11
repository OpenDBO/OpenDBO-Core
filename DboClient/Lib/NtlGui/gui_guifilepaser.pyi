# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_guifilepaser.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_guifilepaser.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_GUIFILEPARSER_H__  (preprocessor? i barely know her)
__GUI_GUIFILEPARSER_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)

START_GUI

CComponent = object  # forward declaration (python: "what is a forward declaration")
CComponentType = object  # forward declaration (python: "what is a forward declaration")

class CGUIFileParser:
    # public:  (we are all consenting adults here)

    def __init__(self, filename): ...

    @dataclass  # was a struct
    class ComponentInfo:
        # public:  (we are all consenting adults here)
        def __init__(self):
            type = ""
            pComponentType = None
            pComponent = None

        str name,type
        self.pComponentType: "CComponentType" = None
        self.Options: "CComponentOptions" = None
        self.pComponent: "CComponent" = None

        list m_stlChildren

    stlCOMPONENT_MAP = dict
    stlCOMPONENT_SORT_MAP = std.multimap<int, ComponentInfo >
    stlVARIABLE_PAIR = std.pair<str, str>
    stlGLOBAL_LIST = list

    def GetComponents(self, arg1) -> "stlCOMPONENT_MAP":
        return m_stlCompMap
    def GetSortedComponents(self, arg1) -> "stlCOMPONENT_SORT_MAP":
        return m_stlCompSortMap
    def Globals(self) -> "stlGLOBAL_LIST":
        return m_stlGlobals

    def ReadError(self, strError) -> "VOID": ...

    # private:  (we are all consenting adults here)

    self.m_strError: "str" = None

    # private:  (we are all consenting adults here)

    def ConcatenateStringlist(self, expression) -> "str": ...
    def EvaluateExpression(self, expression) -> "str": ...
    def IsComponentType(self, tok) -> "CComponentType": ...

    self.m_stlCompMap: "stlCOMPONENT_MAP" = None
    self.m_stlCompSortMap: "stlCOMPONENT_SORT_MAP" = None
    self.m_stlGlobals: "list" = None


END_GUI

# #endif
