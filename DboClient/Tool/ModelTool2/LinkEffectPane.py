# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/LinkEffectPane.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/LinkEffectPane.cpp` (498 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# LinkEffectPane.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)
from PropertyPane import *  # noqa: F403 (it is fine)
from NtlPLLinkEffect import *  # noqa: F403 (it is fine)
from LinkEffectPane import *  # noqa: F403 (it is fine)


# CLinkEffectPane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    CLinkEffectPane* CLinkEffectPane.m_pInstance = None

def __init__(self):
    super().__init__()  # was a C++ initializer list: CResizeFormView(CLinkEffectPane::IDD)
    m_pCharacter = None
    m_pItem = None
    m_pObject = None
    m_pClump = None
    m_ePrevMode = MT_MODE_NONE

    m_pInstance = self

def __del__(self):
    pass  # TODO(snake): port the rest of this



def DoDataExchange(self, pDX) -> None:
    CFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_CB_EFFECT, m_cbEffect)
    DDX_Control(pDX, IDC_LIST_EFFECT, m_lbEffect)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeCbEffect):
        def ON_LBN_SELCHANGE(arg0, OnLbnSelchangeListEffect):
            def ON_WM_KEYDOWN():
                def ON_WM_DESTROY():
                    def END_MESSAGE_MAP():


                        # CLinkEffectPane diagnostics

                        # #ifdef _DEBUG  (preprocessor? i barely know her)
                        def AssertValid(self) -> None:
                            CResizeFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CResizeFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CLinkEffectPane message handlers

def OnInitialUpdate(self) -> None:
    CResizeFormView.OnInitialUpdate()

    SetResize(IDC_LIST_EFFECT, SZ_TOP_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_CB_EFFECT, SZ_BOTTOM_LEFT, SZ_BOTTOM_RIGHT)

def InitEffectList(self) -> None:
    if CModelToolApplication.GetInstance().IsNotChangeMode() and m_cbEffect.GetCount():
        return

    # OnInitialUpdate시에 부르면 Map에 아직 내용이 없다. 초기화 후에 불러야 한다.
    USES_CONVERSION

    m_cbEffect.ResetContent()

    # 파서로부터 데이터를 가져와서 설정한다.
    mapEffectProperty = CNtlPLPropertyContainer.GetInstance().Gets(PLENTITY_EFFECT)
    it = mapEffectProperty.begin()
    while True:  # was: for(; it != mapEffectProperty.end(); ++it)  TODO(snake): figure out what this loop does
        strEffectName = it.first
        sEffectName = (strEffectName.c_str())

        if CModelToolApplication.GetInstance().GetAppMode() == MT_MODE_OBJECT:
            if MTLogic_IsObjectEffect(strEffectName.c_str()):
                m_cbEffect.AddString(sEffectName)
        else:
            m_cbEffect.AddString(sEffectName)

    m_ePrevMode = CModelToolApplication.GetInstance().GetAppMode()

def SetEnable(self, bEnable) -> None:
    m_lbEffect.EnableWindow(bEnable)

    m_cbEffect.EnableWindow(bEnable)

    if bEnable:
        InitEffectList()

def SetCharacter(self, pCharacter) -> None:
    USES_CONVERSION

    if m_pCharacter == pCharacter:
        return

    m_pCharacter = pCharacter
    m_pItem = None
    m_pObject = None
    m_pClump = None
    ClearListItem()

    if not pCharacter:
        SetEnable(False)
    else:
        m_pClump = pCharacter.GetClump()

        # ListBox 내용을 Update한다.
        for i in range(0, pCharacter.GetProperty().m_vLinkEffect.size()):
            pEventEffect = pCharacter.GetProperty().m_vLinkEffect[i]
            if pEventEffect:
                nIndex = m_lbEffect.AddString((pEventEffect.chEffectName))
                pItemData = SLinkEffectItemData()
                vEffectInstance = pCharacter.GetVecLinkEffect()
                pItemData.pEffectInstance = (*vEffectInstance)[i]
                pItemData.pEventLinkEffect = pEventEffect

                m_lbEffect.SetItemData(nIndex, pItemData)
        SetEnable(True)

def SetItem(self, pItem) -> None:
    USES_CONVERSION

    if m_pItem == pItem:
        return

    m_pItem = pItem
    m_pCharacter = None
    m_pObject = None
    m_pClump = None
    ClearListItem()

    if not pItem:
        SetEnable(False)
    else:
        m_pClump = pItem.GetClumpInfo().GetClump()

        # ListBox 내용을 Update한다.
        for i in range(0, pItem.GetProperty().m_vLinkEffect.size()):
            pEventEffect = pItem.GetProperty().m_vLinkEffect[i]
            if pEventEffect:
                nIndex = m_lbEffect.AddString((pEventEffect.chEffectName))
                pItemData = SLinkEffectItemData()
                vEffectInstance = pItem.GetVecLinkEffect()
                pItemData.pEffectInstance = (*vEffectInstance)[i]
                pItemData.pEventLinkEffect = pEventEffect

                m_lbEffect.SetItemData(nIndex, pItemData)

        SetEnable(True)

def SetObject(self, pObject) -> None:
    USES_CONVERSION

    if m_pObject == pObject:
        return

    m_pObject = pObject
    m_pCharacter = None
    m_pItem = None
    m_pClump = None
    ClearListItem()

    if not pObject:
        SetEnable(False)
    else:
        m_pClump = pObject.GetClump()

        # ListBox 내용을 Update한다.
        for i in range(0, pObject.GetProperty().m_vLinkEffect.size()):
            pEventEffect = pObject.GetProperty().m_vLinkEffect[i]
            if pEventEffect:
                nIndex = m_lbEffect.AddString((pEventEffect.chEffectName))
                pItemData = SLinkEffectItemData()
                vEffectInstance = pObject.GetVecLinkEffect()
                pItemData.pEffectInstance = (*vEffectInstance)[i]
                pItemData.pEventLinkEffect = pEventEffect

                m_lbEffect.SetItemData(nIndex, pItemData)
        SetEnable(True)


def OnCbnSelchangeCbEffect(self) -> None:
    nSelIndex = m_cbEffect.GetCurSel()
    strEffect: "CString" = None
    m_cbEffect.GetLBText(nSelIndex, strEffect)

    AddLinkEffect(strEffect)

#
# Link Effect를 추가한다.
# \param streffectName 추가할 Effect의 이름
# return 추가된 Link Effect의 포인터, 실패하면 NULL을 반환한다.
def AddLinkEffect(self, streffectName) -> "SEventLinkEffect":
    if not m_pCharacter and not m_pObject and not m_pItem:
        return None

    USES_CONVERSION

    pEventLinkEffect = SEventLinkEffect()
    sprintf_s(pEventLinkEffect.chEffectName, "%s", (streffectName))

    pEffect = AttachEffect(pEventLinkEffect)
    if not pEffect:
        NTL_DELETE(pEventLinkEffect)
        return pEventLinkEffect

    # 리스트 박스에 추가한다.
    pItemData = SLinkEffectItemData()
    pItemData.pEffectInstance = pEffect
    pItemData.pEventLinkEffect = pEventLinkEffect

    nIndex = m_lbEffect.AddString(streffectName)
    m_lbEffect.SetItemData(nIndex, pItemData)
    m_lbEffect.SetCurSel(nIndex)

    # 프로퍼티에 추가한다.
    if m_pCharacter:
        m_pCharacter.GetProperty().m_vLinkEffect.push_back(pEventLinkEffect)
    elif m_pObject:
        m_pObject.GetProperty().m_vLinkEffect.push_back(pEventLinkEffect)
    elif m_pItem:
        m_pItem.GetProperty().m_vLinkEffect.push_back(pEventLinkEffect)

    OnLbnSelchangeListEffect()

    return pEventLinkEffect

def OnLbnSelchangeListEffect(self) -> None:
    if not m_pClump:
        return

    # 리스트 박스에서 항목을 선택하면, Property Pane에 데이터를 설정한다.
    nIndex = m_lbEffect.GetCurSel()
    if nIndex < 0:
        return

    pLinkEffectItemData = m_lbEffect.GetItemData(nIndex)
    if not pLinkEffectItemData:
        return

    GetSafeInstance(CPropertyPane).SetEvent(pLinkEffectItemData.pEventLinkEffect, m_pClump)

#
# LinkEffect를 생성하여 부착한다.
# \param pEventLinkEffect 생성할 Effect의 프로퍼티
# return 생성된 Effect객체. 실패시에는 NULL을 반환
def AttachEffect(self, pEventLinkEffect) -> "CNtlInstanceEffect":
    USES_CONVERSION

    if not pEventLinkEffect:
        return None

    pEffectInstance = None

    if m_pCharacter:
        pEffectInstance = m_pCharacter.AttachLinkEffect(pEventLinkEffect)
    elif m_pObject:
        pEffectInstance = m_pObject.AttachLinkEffect(pEventLinkEffect)
    elif m_pItem:
        pEffectInstance = m_pItem.AttachLinkEffect(pEventLinkEffect)
    else:
        return False

    if not pEffectInstance:
        strMsg: "CString" = None
        strMsg.Format("[%s] Link Effect Can't Use AutoDelete Effect", (pEventLinkEffect.chEffectName))
        MessageBox(strMsg,None, MB_ICONERROR)

    return pEffectInstance

def DeleteEffect(self, pLinkEffectItemData) -> None:
    if not pLinkEffectItemData:
        return

    if m_pCharacter:
        list.iterator it = m_pCharacter.GetProperty().m_vLinkEffect.begin()
        while True:  # was: for(;it != m_pCharacter->GetProperty()->m_vLinkEffect.end(); ++it)  TODO(snake): figure out what this loop does
            pEffect = *it
            if pEffect == pLinkEffectItemData.pEventLinkEffect:
                m_pCharacter.GetProperty().m_vLinkEffect.erase(it)
                break

        if pLinkEffectItemData.pEffectInstance:
            m_pCharacter.DetachLinkEffect(pLinkEffectItemData.pEffectInstance)
    elif m_pItem:
        list.iterator it = m_pItem.GetProperty().m_vLinkEffect.begin()
        while True:  # was: for(;it != m_pItem->GetProperty()->m_vLinkEffect.end(); ++it)  TODO(snake): figure out what this loop does
            pEffect = *it
            if pEffect == pLinkEffectItemData.pEventLinkEffect:
                m_pItem.GetProperty().m_vLinkEffect.erase(it)
                break

        if pLinkEffectItemData.pEventLinkEffect:
            m_pItem.DetachLinkEffect(pLinkEffectItemData.pEffectInstance)
    elif m_pObject:
        list.iterator it = m_pObject.GetProperty().m_vLinkEffect.begin()
        while True:  # was: for(;it != m_pObject->GetProperty()->m_vLinkEffect.end(); ++it)  TODO(snake): figure out what this loop does
            pEffect = *it
            if pEffect == pLinkEffectItemData.pEventLinkEffect:
                m_pObject.GetProperty().m_vLinkEffect.erase(it)
                break

        if pLinkEffectItemData.pEffectInstance:
            m_pObject.DetachLinkEffect(pLinkEffectItemData.pEffectInstance)

    NTL_DELETE(pLinkEffectItemData.pEventLinkEffect)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if GetFocus() == m_lbEffect and pMsg.message == WM_KEYDOWN:
        if pMsg.wParam == VK_DELETE:
            nIndex = m_lbEffect.GetCurSel()
            if nIndex >= 0:
                pEffect = m_lbEffect.GetItemData(nIndex)
                DeleteEffect(pEffect)
                NTL_DELETE(pEffect)

                m_lbEffect.DeleteString(nIndex)


    return CResizeFormView.PreTranslateMessage(pMsg)

def UpdateEffect(self, pEventLinkEffect) -> "RwBool":
    if not pEventLinkEffect:
        return False

    nIndex = m_lbEffect.GetCurSel()
    pItemData = m_lbEffect.GetItemData(nIndex)
    if pItemData and pItemData.pEventLinkEffect == pEventLinkEffect:
        pNewEffect = None
        if m_pCharacter:
            m_pCharacter.DetachLinkEffect(pItemData.pEffectInstance)
            pNewEffect = m_pCharacter.AttachLinkEffect(pEventLinkEffect)
        elif m_pObject:
            m_pObject.DetachLinkEffect(pItemData.pEffectInstance)
            pNewEffect = m_pObject.AttachLinkEffect(pEventLinkEffect)
        elif m_pItem:
            m_pItem.DetachLinkEffect(pItemData.pEffectInstance)
            pNewEffect = m_pItem.AttachLinkEffect(pEventLinkEffect)
        else:
            return False

        pItemData.pEffectInstance = pNewEffect
        return True

    return False

def ClearListItem(self) -> None:
    for i in range(0, m_lbEffect.GetCount()):
        pItemData = m_lbEffect.GetItemData(i)
        if pItemData:
            NTL_DELETE(pItemData)

    m_lbEffect.ResetContent()
def OnDestroy(self) -> None:
    ClearListItem()

    CResizeFormView.OnDestroy()
