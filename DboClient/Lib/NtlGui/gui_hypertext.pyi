# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_hypertext.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_hypertext.h` (245 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_HYPERTEXT_H__  (preprocessor? i barely know her)
__GUI_HYPERTEXT_H__ = True

from gui_define import *  # noqa: F403 (it is fine)

START_GUI

class NODE_TYPE(IntEnum):
    NT_CONTROL = auto()
    NT_FONT = auto()
    NT_COLOR = auto()
    NT_ATTRIBUTE = auto()
    NT_SENTENCE = auto()
    NT_TEXT = auto()
    NT_LINK = auto()
    NT_COUNT = auto()

class CNode:
    # protected:  (we are all consenting adults here)

    self.m_pPrev: "CNode" = None
    self.m_pNext: "CNode" = None

    # public:  (we are all consenting adults here)

    def __init__(self, m_pNext):
        pass
    def __del__(self):
        pass

    @abstractmethod
    def GetString(self) -> "str": ...
    @abstractmethod
    def GetType(self) -> "NODE_TYPE": ...

    # public:  (we are all consenting adults here)

    def GetPrev(self) -> "CNode":
        return m_pPrev
    def GetNext(self) -> "CNode":
        return m_pNext

    def SetPrev(self, pPrev) -> "VOID":
        m_pPrev = pPrev
    def SetNext(self, pNext) -> "VOID":
        m_pNext = pNext


class CControlNode(CNode):
    self.m_strControl: "str" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    def GetString(self) -> "str":
        return m_strControl
    def GetType(self) -> "NODE_TYPE":
        return NT_CONTROL

class CFontNode(CNode):
    self.m_strFont: "str" = None
    self.m_nFontSize: "int" = None
    self.m_nAttribute: "int" = None

    # public:  (we are all consenting adults here)

    def __init__(self, m_nAttribute):
        pass
    def __del__(self):
        pass

    def GetString(self) -> "str":
        return m_strFont
    def GetType(self) -> "NODE_TYPE":
        return NT_FONT

    def GetFontSize(self) -> "int":
        return m_nFontSize
    def GetAttribute(self) -> "int":
        return m_nAttribute

class CColorNode(CNode):
    self.m_strColor: "str" = None
    self.m_dwText: "COLORREF" = None
    self.m_dwTextBk: "COLORREF" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    def GetString(self) -> "str":
        return m_strColor
    def GetType(self) -> "NODE_TYPE":
        return NT_COLOR

    def GetTextColor(self) -> "COLORREF":
        return m_dwText
    def GetTextBkColor(self) -> "COLORREF":
        return m_dwTextBk


class CAttrNode(CNode):
    self.m_strAttr: "str" = None
    self.m_dwStyle: "DWORD" = None

    # public:  (we are all consenting adults here)

    def __init__(self, m_dwStyle):
        pass
    def __del__(self):
        pass

    def GetString(self) -> "str":
        return m_strAttr
    def GetType(self) -> "NODE_TYPE":
        return NT_ATTRIBUTE

    def GetStyle(self) -> "DWORD":
        return m_dwStyle



class CSentenceNode(CNode):
    self.m_strContent: "str" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    def GetString(self) -> "str":
        return m_strContent
    def GetType(self) -> "NODE_TYPE":
        return NT_SENTENCE

NodeList = list

class CTextNode(CNode):
    self.m_strKey: "str" = None
    self.m_strPrev: "str" = None
    self.m_strNext: "str" = None

    self.m_lstNodes: "NodeList" = None
    self.m_pCurrNode: "CNode" = None

    # public:  (we are all consenting adults here)

    def __init__(self, m_pCurrNode):
        pass
    def __del__(self):
        pass

    def GetString(self) -> "str":
        return m_strKey
    def GetType(self) -> "NODE_TYPE":
        return NT_TEXT

    # public:  (we are all consenting adults here)

    def AddNode(self, pNode) -> "bool": ...

    def First(self) -> "CNode": ...
    def Curr(self) -> "CNode": ...
    def Prev(self) -> "CNode": ...
    def Next(self) -> "CNode": ...
    def End(self) -> "CNode": ...

    def GetPrevText(self) -> "str":
        return m_strPrev
    def GetNextText(self) -> "str":
        return m_strNext

class CLinkNode(CNode):
    # protected:  (we are all consenting adults here)

    self.m_strKey: "str" = None
    self.m_strText: "str" = None
    self.m_strData: "str" = None
    self.m_pText: "CTextNode" = None

    # public:  (we are all consenting adults here)

    def __init__(self, m_pText):
        pass
    def __del__(self):
        pass

    def GetString(self) -> "str":
        return m_strKey
    def GetSentence(self) -> "str":
        return m_strText
    def GetData(self) -> "str":
        return m_strData
    def GetType(self) -> "NODE_TYPE":
        return NT_LINK

    # public:  (we are all consenting adults here)

    def GetText(self) -> "CTextNode":
        return m_pText
    def SetText(self, pText) -> "bool": ...


TextMap = dict

class CHyperText:
    self.m_lstNodes: "NodeList" = None
    self.m_mapTexts: "TextMap" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Clear(self) -> "VOID": ...
    def LinkAll(self) -> "bool": ...

    # public:  (we are all consenting adults here)

    def AddNode(self, pNode) -> "bool": ...

    def RegisterText(self, pText) -> "bool": ...
    def GetText(self, key) -> "CTextNode": ...

class CHyperTextBuilder:
    class _STATE(IntEnum):  # scan state
        NONE = auto()
        START = auto()
        END = auto()
        TITLE = auto()
        PREV = auto()
        NEXT = auto()
        SENTENCE = auto()
        LINK = auto()
        CONTROL = auto()
        FONT = auto()
        COLOR = auto()
        ATTRIBUTE = auto()
        SKIPLINE = auto()

    self.m_HyperText: "CHyperText" = None
    self.m_pCurrText: "CTextNode" = None
    self.m_cLastKey: "char" = None

    self.m_Seps = [None] * 10  # was char[10]

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetHyperText(self) -> "CHyperText":
        return &m_HyperText

    def BuildControl(self, c) -> "CControlNode": ...
    def BuildFont(self, content) -> "CFontNode": ...
    def BuildColor(self, color, bkcolor) -> "CColorNode": ...
    def BuildAttribute(self, attr) -> "CAttrNode": ...
    def BuildSentence(self, content) -> "CSentenceNode": ...
    def BuildText(self, key) -> "CTextNode": ...
    def BuildLink(self, link) -> "CLinkNode": ...

    # public:  (we are all consenting adults here)

    def Build(self, filename) -> "bool": ...
    def Parse(self, fp) -> "bool": ...

    # private:  (we are all consenting adults here)

    def IsKey(self, c, key) -> "bool": ...
    def Scan(self, fp, key) -> "char": ...
    def SkipLine(self, fp) -> "bool": ...

    def ScanBlock(self, fp) -> "char": ...  # < ........ >
    def ScanString(self, fp) -> "char": ...  # ..........

    def GetLastKey(self) -> "char":
        return m_cLastKey

    def GetState(self, c) -> "_STATE": ...

END_GUI

# #endif // !defined(AFX_HYPERTEXT_H__D1812322_7833_43C4_A592_50F27663F2B9__INCLUDED_)
