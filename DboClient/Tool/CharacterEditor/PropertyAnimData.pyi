# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/PropertyAnimData.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/CharacterEditor/PropertyAnimData.h` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __PROPERTY_ANIM_DATA_H__  (preprocessor? i barely know her)
__PROPERTY_ANIM_DATA_H__ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000

from PropertyListCtrl import *  # noqa: F403 (it is fine)
from UserMessageID import *  # noqa: F403 (it is fine)
from ToolData import *  # noqa: F403 (it is fine)
##include "EffPrecompile.h"

ID_PD_FILE_NAME1 = 1
ID_PD_FILE_NAME2 = 2
ID_PD_FILE_NAME3 = 3

ID_PD_BLEND_TYPE1 = 4
ID_PD_BLEND_TYPE2 = 5
ID_PD_BLEND_TYPE3 = 6

ID_PD_BLEND_TIME1 = 7
ID_PD_BLEND_TIME2 = 8
ID_PD_BLEND_TIME3 = 9


CAnimAdaptablePropertyItemManager = object  # forward declaration (python: "what is a forward declaration")

# Only as an example
#///////////////////////////////////////////////////////////////////////////
# CMyData

class CPropertyAnimData(CObject):
    def __init__(self, d): ...
    self.operator = (const CPropertyAnimData& d)

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    #void UpdateData(SAnimData *pAnimData);

    # Data
    # private:  (we are all consenting adults here)
    #SAnimData *m_pAnimData;

    # friend CAnimAdaptablePropertyItemManager  (python has no friends)

def __del__(self):
    pass  # TODO(snake): port the rest of this



#///////////////////////////////////////////////////////////////////////////
# CMyAdaptablePropertyItemManager

class CAnimAdaptablePropertyItemManager(CPropertyItemManagerAdaptable):
    def __init__(self, d): ...
    self.operator = (const CAnimAdaptablePropertyItemManager& d)

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def UpdateData(self, pToolAnimData) -> None: ...

    def SetData(self, pData) -> "bool":
        return True
    def GetData(self, pData) -> "bool":
        return True

    def OnDataChanged(self, pPropertyItem, pWndPropertyListCtrl, nIndex) -> None: ...
    def OnLButtonDblClick(self, pPropertyItem, pWndPropertyListCtrl, nIndex) -> None: ...
    def OnLButtonDown(self, pPropertyItem, pWndPropertyListCtrl, nIndex) -> None: ...
    # private:  (we are all consenting adults here)

    self.m_pData: "CObject" = None
    self.m_pToolAnimData: "SToolAnimData" = None

# #endif // !defined(AFX_PROPERTYLISTCTRLDLG_H__466FB4E7_6072_11D3_A7E3_006008C8B630__INCLUDED_)
