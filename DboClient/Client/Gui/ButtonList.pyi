# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ButtonList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/ButtonList.h` (361 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# 버튼리스트의 플래그들
BL_MULTI_SELECT = 0x00000001 ///< 토글버튼을 이용한 멀티 선택 가능

# template <typename _TClass, typename _TData = void*>  (duck typing has entered the chat)
class CButtonList:
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class SItem:
        self.strText: "str" = None
        self.TData: "_TData" = None

    @dataclass  # was a struct
    class SButtonItem:
        self.pButton: "gui.CButton" = None
        self.slotClicked: "gui.CSlot" = None
        self.slotToggled: "gui.CSlot" = None  #/< 토글이 눌러질때로 클릭으로 인식한다 (by agebreak)
        self.pItem: "SItem" = None

    # typedef gui::CButton*				(_TClass::*PCBCREATEITEM)()
    # typedef void						(_TClass::*PCBDESTROYITEM)(gui::CButton* pButton)
    # typedef void						(_TClass::*PCBCLICKEDITEM)(RwInt32 iIndex)
    ITEMVEC = list
    BUTTONITEMVEC = list

    # protected:  (we are all consenting adults here)
    self.m_pOwnerClass: "_TClass" = None
    self.m_pCreateItem: "PCBCREATEITEM" = None
    self.m_pDestroyItem: "PCBDESTROYITEM" = None
    self.m_pClickedItem: "PCBCLICKEDITEM" = None

    self.m_vecItem: "ITEMVEC" = None
    self.m_vecButtonItem: "BUTTONITEMVEC" = None

    self.m_iLeft: "RwInt32" = None
    self.m_iTop: "RwInt32" = None
    self.m_iMarginHeight: "RwInt32" = None
    self.m_iMaxVisible: "RwInt32" = None
    self.m_iValue: "RwInt32" = None

    self.m_pDialog: "gui.CDialog" = None
    self.m_slotPaint: "gui.CSlot" = None

    self.m_bUpdate: "RwBool" = None
    self.m_bLocate: "RwBool" = None
    self.m_nFlag: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParentComponent, pOwnerClass, pCreateItem, pDestroyItem, pClickedItem, iLeft, iTop, iMarginHeight, iMaxVisible, nFlag=None) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Show(self, bShow) -> None: ...

    def SetValue(self, iValue) -> None: ...
    def GetValue(self) -> "RwInt32":
        return m_iValue
    def SetMaxVisible(self, iMaxVisible) -> None: ...
    def GetMaxVisible(self) -> "RwInt32":
        return m_iMaxVisible
    def GetSize(self) -> "RwInt32": ...
    def GetButton(self, nIndex) -> "gui.CButton": ...

    def OnPaint(self) -> None: ...
    def OnButtonItemClicked(self, pComponent) -> None: ...
    def OnButtonToggled(self, pComponent, bToggle) -> None: ...

    def AddItem(self, strText, tData) -> None: ...
    def ClearItem(self) -> None: ...
    def GetItem(self, iValue) -> "SItem":
        return *m_vecItem.at(iValue)

    def GetSelect(self) -> "RwInt32": ...  #/< 현재 선택된 버튼의 인덱스를 반환한다. 선택된게 없으면 -1을 반환. Select 상태에서 사용한다.

    def LocateItem(self) -> None: ...
    def UpdateItem(self) -> None: ...

# template<typename _TClass, typename _TData>  (duck typing has entered the chat)
CButtonList<_TClass, _TData>.CButtonList() : m_pOwnerClass(None), m_pCreateItem(None), m_pDestroyItem(None), m_pClickedItem(None),
m_iLeft(0), m_iTop(0), m_iMarginHeight(0), m_iMaxVisible(0), m_iValue(0), m_pDialog(None), m_bLocate(False), m_bUpdate(False), m_nFlag(None)

# template<typename _TClass, typename _TData>  (duck typing has entered the chat)
CButtonList<_TClass, _TData>.~CButtonList()

# template<typename _TClass, typename _TData>  (duck typing has entered the chat)
RwBool CButtonList<_TClass, _TData>.Create(gui.CComponent* pParentComponent, _TClass* pOwnerClass, PCBCREATEITEM pCreateItem, PCBDESTROYITEM pDestroyItem, PCBCLICKEDITEM pClickedItem, RwInt32 iLeft, RwInt32 iTop, RwInt32 iMarginHeight, RwInt32 iMaxVisible, RwInt32 nFlag /* = None */)
    m_pOwnerClass = pOwnerClass
    m_pCreateItem = pCreateItem
    m_pDestroyItem = pDestroyItem
    m_pClickedItem = pClickedItem

    m_iLeft = iLeft
    m_iTop = iTop
    m_iMarginHeight = iMarginHeight
    m_nFlag = nFlag

    m_pDialog = NTL_NEW gui.CDialog(pParentComponent, GetNtlGuiManager().GetSurfaceManager())
    m_slotPaint = m_pDialog.SigPaint().Connect(self, CButtonList<_TClass, _TData>.OnPaint)

    SetMaxVisible(iMaxVisible)
    LocateItem()
    UpdateItem()
    return True

# template<typename _TClass, typename _TData>  (duck typing has entered the chat)
void CButtonList<_TClass, _TData>.Destroy()
    for i in range(0, m_vecButtonItem.size()):
        pButtonItem = m_vecButtonItem.at(i)
        if pButtonItem:
            (m_pOwnerClass.*m_pDestroyItem)(pButtonItem.pButton)
            NTL_DELETE(pButtonItem)
    m_vecButtonItem.clear()

    for i in range(0, m_vecItem.size()):
        pItem = m_vecItem.at(i)
        if pItem:
            NTL_DELETE(pItem)
    m_vecItem.clear()

    if m_pDialog:
        NTL_DELETE(m_pDialog)
        m_pDialog = None

# template<typename _TClass, typename _TData>  (duck typing has entered the chat)
void CButtonList<_TClass, _TData>.SetValue(RwInt32 iValue)
    m_iValue = iValue
    m_bUpdate = True

# template<typename _TClass, typename _TData>  (duck typing has entered the chat)
void CButtonList<_TClass, _TData>.SetMaxVisible(RwInt32 iMaxVisible)
    while m_vecButtonItem.size() != iMaxVisible:
        if m_vecButtonItem.size() < iMaxVisible:
            pButtonItem = NTL_NEW SButtonItem
            pButtonItem.pButton = (m_pOwnerClass.*m_pCreateItem)()
            pButtonItem.slotClicked = pButtonItem.pButton.SigClicked().Connect(self, CButtonList<_TClass, _TData>.OnButtonItemClicked)
            pButtonItem.slotToggled = pButtonItem.pButton.SigToggled().Connect(self, CButtonList<_TClass, _TData>.OnButtonToggled)
            pButtonItem.pItem = None

            pButtonItem.pButton.SetParent(m_pDialog, True)
            m_vecButtonItem.push_back(pButtonItem)
        else:
            pButtonItem = m_vecButtonItem.back()
            if pButtonItem:
                (m_pOwnerClass.*m_pDestroyItem)(pButtonItem.pButton)
                NTL_DELETE(pButtonItem)
            m_vecButtonItem.pop_back()

    m_iMaxVisible = m_vecButtonItem.size()
    m_bLocate = True

# template<typename _TClass, typename _TData>  (duck typing has entered the chat)
void CButtonList<_TClass, _TData>.OnPaint()
    if m_bLocate:
        LocateItem()
    if m_bUpdate:
        UpdateItem()

# template<typename _TClass, typename _TData>  (duck typing has entered the chat)
void CButtonList<_TClass, _TData>.OnButtonItemClicked(gui.CComponent* pComponent)
    for i in range(0, m_vecButtonItem.size()):
        if pComponent == m_vecButtonItem.at(i).pButton:
            (m_pOwnerClass.*m_pClickedItem)(i + m_iValue)
            break

# template<typename _TClass, typename _TData>  (duck typing has entered the chat)
void CButtonList<_TClass, _TData>.OnButtonToggled(gui.CComponent* pComponent, bool bToggle)
    if not bToggle:
        return

    if not (m_nFlag & BL_MULTI_SELECT):  #/< 멀티 셀렉트가 아니면 하나만 선택 가능
        for i in range(0, m_vecButtonItem.size()):
            if pComponent != m_vecButtonItem[i].pButton:
                m_vecButtonItem[i].pButton.SetDown(False)

    for i in range(0, m_vecButtonItem.size()):
        if pComponent == m_vecButtonItem[i].pButton:
            (m_pOwnerClass.*m_pClickedItem)(i + m_iValue)
            break

# template<typename _TClass, typename _TData>  (duck typing has entered the chat)
void CButtonList<_TClass, _TData>.AddItem(const str& strText, const _TData& tData)
    pItem = NTL_NEW SItem
    pItem.strText = strText
    pItem.TData = tData

    m_vecItem.push_back(pItem)
    m_bUpdate = True

# template<typename _TClass, typename _TData>  (duck typing has entered the chat)
void CButtonList<_TClass, _TData>.ClearItem()
    for i in range(0, m_vecButtonItem.size()):
        if m_vecButtonItem.at(i).pButton.IsToggleButton():
            # 토글된 버튼이 있으면 모두 해제한다.
            m_vecButtonItem[i].pButton.SetDown(False)

    for i in range(0, m_vecItem.size()):
        pItem = m_vecItem.at(i)
        if pItem:
            NTL_DELETE(pItem)
    m_vecItem.clear()
    m_bUpdate = True
    SetValue(0)

# template<typename _TClass, typename _TData>  (duck typing has entered the chat)
void CButtonList<_TClass, _TData>.Show(bool bShow)
    m_pDialog.Show(bShow)

# template<typename _TClass, typename _TData>  (duck typing has entered the chat)
void CButtonList<_TClass, _TData>.LocateItem()
    iLeft = 0
    iTop = 0
    iMaxWidth = 0
    for i in range(0, m_vecButtonItem.size()):
        pButton = m_vecButtonItem.at(i).pButton

        pButton.SetPosition(iLeft, iTop)

        if iMaxWidth < pButton.GetWidth():
            iMaxWidth = pButton.GetWidth()
        iTop += pButton.GetHeight() + m_iMarginHeight

    m_pDialog.SetPosition(CRectangle(m_iLeft, m_iTop, m_iLeft + iMaxWidth, m_iTop + iTop - m_iMarginHeight))
    m_bLocate = False

# template<typename _TClass, typename _TData>  (duck typing has entered the chat)
void CButtonList<_TClass, _TData>.UpdateItem()
    iValue = m_iValue
    for i in range(0, m_vecButtonItem.size()):
        pButtonItem = m_vecButtonItem.at(i)

        if iValue < m_vecItem.size():
            pButtonItem.pItem = m_vecItem.at(iValue += 1)
            pButtonItem.pButton.SetText(pButtonItem.pItem.strText)
            pButtonItem.pButton.Show(True)
            pButtonItem.pButton.Enable(True)
        else:
            pButtonItem.pItem = None
            pButtonItem.pButton.Show(False)
            pButtonItem.pButton.Enable(False)
    m_bUpdate = False

# template<typename _TClass, typename _TData>  (duck typing has entered the chat)
RwInt32 CButtonList<_TClass, _TData>.GetSize()
    return m_vecItem.size()

# template<typename _TClass, typename _TData>  (duck typing has entered the chat)
gui.CButton* CButtonList<_TClass, _TData>.GetButton(RwInt32 nIndex)
    NTL_ASSERT(nIndex < m_vecButtonItem.size(), "Fail")
    if nIndex >= m_vecButtonItem.size():
        return None

    return m_vecButtonItem[nIndex].pButton

# template<typename _TClass, typename _TData>  (duck typing has entered the chat)
RwInt32 CButtonList<_TClass, _TData>.GetSelect()
    nRet = -1
    for i in range(0, m_vecButtonItem.size()):
        pButton = m_vecButtonItem[i].pButton
        if pButton.IsToggleButton() and pButton.IsDown():
            nRet = i
            break

    return nRet
