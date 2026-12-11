# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/PropertyAnimData.py

Python module, lovingly hand-ported from `DboClient/Tool/CharacterEditor/PropertyAnimData.cpp` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from PropertyAnimData import *  # noqa: F403 (it is fine)
##include "NewAssetOpen.h"
from CharacterEditor import *  # noqa: F403 (it is fine)
##include "NtlPLResourceManager.h"

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////////
# CPropertyItemListYesNo

def BEGIN_LIST_ITEM_DATA_TYPE(arg0):
    LPCTSTR_STRING_ITEM_DATA(_T("No")),
def LPCTSTR_STRING_ITEM_DATA(Yes):
    def END_LIST_ITEM_DATA_TYPE(arg0):

        #///////////////////////////////////////////////////////////////////////////
        # CPropertyItemListDataType

        def BEGIN_LIST_ITEM_DATA_TYPE(arg0):
            LPCTSTR_STRING_ITEM_DATA(_T("Only data")),
LPCTSTR_STRING_ITEM_DATA(_T("Input line")),
LPCTSTR_STRING_ITEM_DATA(_T("Data item")),
LPCTSTR_STRING_ITEM_DATA(_T("List")),
LPCTSTR_STRING_ITEM_DATA(_T("Form")),
def LPCTSTR_STRING_ITEM_DATA(Macro):
    def END_LIST_ITEM_DATA_TYPE(arg0):

        #///////////////////////////////////////////////////////////////////////////
        # CPropertyItemListDataFormatType

        def BEGIN_LIST_ITEM_DATA_TYPE(arg0):
            LPCTSTR_STRING_ITEM_DATA(_T("Number")),
LPCTSTR_STRING_ITEM_DATA(_T("Currency")),
LPCTSTR_STRING_ITEM_DATA(_T("Time")),
LPCTSTR_STRING_ITEM_DATA(_T("Date")),
def LPCTSTR_STRING_ITEM_DATA(type):
    def END_LIST_ITEM_DATA_TYPE(arg0):
        #///////////////////////////////////////////////////////////////////////////
        # CMyData
        def BEGIN_LIST_ITEM_DATA_TYPE(arg0):
            LPCTSTR_STRING_ITEM_DATA(_T("Blend_Tween")),
def LPCTSTR_STRING_ITEM_DATA(Blend_Mix):
    def END_LIST_ITEM_DATA_TYPE(arg0):

        def __init__(self):
            pass  # TODO(snake): port the rest of this

#
# void CPropertyAnimData::UpdateData(SAnimData *pAnimData)
# {
# m_pAnimData = pAnimData;
# }

#///////////////////////////////////////////////////////////////////////////
# CMyAdaptablePropertyItemManager

def __init__(self):

    def BEGIN_PROPERTY_TAB(AnimFileName, false):
        def PROPERTY_ITEM(arg0, arg1, FileName, true):
            #PROPERTY_ITEM(ID_PD_BLEND_TYPE1, CPropertyItemListBlendType, _T("BlendType"), true)
            #PROPERTY_ITEM(ID_PD_BLEND_TIME1, CPropertyItemString, _T("BlendInterval"), true)
            def END_PROPERTY_TAB():

                m_pToolAnimData = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def UpdateData(self, pToolAnimData) -> None:
    pNewTab = GetCategoryTab(0)
    pNewTab.SetEnabled(True)

    #pNewTab = GetCategoryTab(1);
    #pNewTab->SetEnabled(false);

    #pNewTab = GetCategoryTab(2);
    #pNewTab->SetEnabled(false);

    def BEGIN_ITERATE_PROPERTY_ITEMS():
        def SET_ITEM_STRING(arg0, c_str):
            def END_ITERATE_PROPERTY_ITEMS():

                m_pToolAnimData = pToolAnimData

def OnDataChanged(self, pPropertyItem, pWndPropertyListCtrl, nIndex) -> None:
    CheckState(pWndPropertyListCtrl, nIndex, pPropertyItem.GetPropertyID())

def OnLButtonDblClick(self, pPropertyItem, pWndPropertyListCtrl, nIndex) -> None:
    pass  # TODO(snake): port the rest of this


def OnLButtonDown(self, pPropertyItem, pWndPropertyListCtrl, nIndex) -> None:
    if pPropertyItem.GetPropertyID() == ID_PD_FILE_NAME1:
        theApp.m_pAnimationSetDialog.SetAnimationFileOpen(m_pToolAnimData)
