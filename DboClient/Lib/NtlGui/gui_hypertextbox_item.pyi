# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_hypertextbox_item.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_hypertextbox_item.h` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_MDSTATICBOX_ITEM_H__  (preprocessor? i barely know her)
__GUI_MDSTATICBOX_ITEM_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_hypertext import *  # noqa: F403 (it is fine)

START_GUI

class CHyperTextBox_Item:
    # public:  (we are all consenting adults here)

    int m_nPosX,m_nPosY
    int m_nCX,m_nCY
    self.m_strString: "str" = None
    self.m_textcolor: "COLORREF" = None
    self.m_bkcolor: "COLORREF" = None
    self.m_nBkMode: "int" = None
    self.m_nFontIdx: "int" = None
    self.m_pNode: "CNode" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Clear()

    def __init__(self, nX, nY, nCX, nCY, str, textcolor, bkcolor, nBkMode, nFontIdx, pNode):
        Clear()

        m_nPosX = nX
        m_nPosY = nY
        m_nCX = nCX
        m_nCY = nCY
        m_strString = str
        m_textcolor = textcolor
        m_bkcolor = bkcolor
        m_nBkMode = nBkMode
        m_nFontIdx = nFontIdx
        m_pNode = pNode

    def __del__(self):
        pass  # TODO(snake): port the rest of this

    def Clear(self, arg1) -> "VOID":
        m_nPosX = 0
        m_nPosY = 0
        m_nCX = 0
        m_nCY = 0
        m_strString = ""
        m_textcolor = 0
        m_bkcolor = 0
        m_nBkMode = BK_TRANSPARENT
        m_nFontIdx = -1
        m_pNode = None

    def SetPos(self, nX, nY) -> "VOID":
        m_nPosX = nX
        m_nPosY = nY

    def SetSize(self, nCX, nCY) -> "VOID":
        m_nCX = nCX
        m_nCY = nCY

END_GUI

# #endif
