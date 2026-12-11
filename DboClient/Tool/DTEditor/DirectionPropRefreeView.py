# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DirectionPropRefreeView.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/DirectionPropRefreeView.cpp` (712 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# DirectionPropRefreeView.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)

# presentation
from NtlPLCharacterParser import *  # noqa: F403 (it is fine)
from NtlCharacterXMLScript import *  # noqa: F403 (it is fine)

# simulation
from NtlSLCENode import *  # noqa: F403 (it is fine)

# DTEdit
from DirectionPropRefreeView import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    class eGridItemID(IntEnum):
        GRID_ITEM_ANGLE = auto()

        GRID_ITEM_POS_BUTTON = auto()
        GRID_ITEM_POS_X = auto()
        GRID_ITEM_POS_Y = auto()
        GRID_ITEM_POS_Z = auto()

        GRID_ITEM_MOVE_TYPE = auto()
        GRID_ITEM_MOVE_MOVE_SPEED = auto()
        GRID_ITEM_MOVE_BUTTON = auto()
        GRID_ITEM_MOVE_X = auto()
        GRID_ITEM_MOVE_Y = auto()
        GRID_ITEM_MOVE_Z = auto()

# CDirectionPropRefreeView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CResizeFormView(CDirectionPropRefreeView::IDD)
        ,m_eButtonInputType(BUTTON_INPUT_TYPE_NONE)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CResizeFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_REFREE, m_staticRefree)
    DDX_Control(pDX, IDC_LIST1, m_lcAnimationList)
    DDX_Control(pDX, IDC_LIST2, m_lcSelectedAnimationList)
    DDX_Control(pDX, IDC_COMBO1, m_ComboAnimPlayType)
    DDX_Control(pDX, IDC_LIST5, m_ListBoxNarrationList)
    DDX_Control(pDX, IDC_COMBO2, m_ComboBoxNarrationPlayType)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_DESTROY():
            def ON_WM_SIZE():
                def ON_BN_CLICKED(arg0, OnBnClickedButton_Delete):
                    def ON_BN_CLICKED(arg0, OnBnClickedButton_Up):
                        def ON_BN_CLICKED(arg0, OnBnClickedButton_Down):
                            def ON_LBN_DBLCLK(arg0, OnLbnDblclkList_AnimList):
                                def ON_REGISTERED_MESSAGE(arg0, arg1):
                                    def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeCombo1):
                                        def ON_BN_CLICKED(arg0, OnBnClickedButton_NarrationAdd):
                                            def ON_BN_CLICKED(arg0, OnBnClickedButton_NarrationDelete):
                                                def ON_BN_CLICKED(arg0, OnBnClickedButton_NarrationUp):
                                                    def ON_BN_CLICKED(arg0, OnBnClickedButton_NarrationDown):
                                                        def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeCombo_NarrationPlayType):
                                                            def ON_LBN_SELCHANGE(arg0, OnLbnSelchangeList_Narration):
                                                                def END_MESSAGE_MAP():


                                                                    # CDirectionPropRefreeView 진단입니다.

                                                                    # #ifdef _DEBUG  (preprocessor? i barely know her)
                                                                    def AssertValid(self) -> None:
                                                                        CResizeFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CResizeFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CDirectionPropRefreeView 메시지 처리기입니다.

def OnDestroy(self) -> None:
    CResizeFormView.OnDestroy()

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    DestroyListItem()

def OnCreate(self, lpCreateStruct) -> "int":
    if CWnd.OnCreate(lpCreateStruct) == -1:
        return -1

    if m_PropGrid.Create(CRect(0, 0, 0, 0), self, IDS_STRING_REFREE):
        strTemp: "CString" = None


        # Direction type
        m_pCategoryItem = m_PropGrid.AddCategory("Direction Type")

        strTemp.LoadString(IDS_STRING_REFREE)
        m_pDirectionTypeItemEnum = (m_pCategoryItem.AddChildItem(CPropertyGridItemEnum(_T("Type"), 1)))
        m_pDirectionTypeItemEnum.GetConstraints().AddConstraint(strTemp, 1)
        m_pDirectionTypeItemEnum.SetEnum(1)
        m_pDirectionTypeItemEnum.SetReadOnly(True)

        m_pGridItemAngle = (m_pCategoryItem.AddChildItem(CPropertyGridItemDouble(_T("Angle"), 0.)))
        m_pGridItemAngle.SetID(GRID_ITEM_ANGLE)

        m_pCategoryItem.Expand()

        # Move
        m_pCategoryItem = m_PropGrid.AddCategory("Move")

        m_pGridItemMoveType = (m_pCategoryItem.AddChildItem(CPropertyGridItemEnum(_T("Type"), 1)))
        m_pGridItemMoveType.GetConstraints().AddConstraint(_T("STOP"), 0)
        m_pGridItemMoveType.GetConstraints().AddConstraint(_T("EDGE"), 1)
        m_pGridItemMoveType.GetConstraints().AddConstraint(_T("TARGET"), 2)
        m_pGridItemMoveType.SetEnum(1)
        m_pGridItemMoveType.SetID(GRID_ITEM_MOVE_TYPE)

        m_pGridItemMoveSpeed = (m_pCategoryItem.AddChildItem(CPropertyGridItemDouble(_T("Speed"), 0)))
        m_pGridItemMoveSpeed.SetID(GRID_ITEM_MOVE_MOVE_SPEED)

        m_pGridItemPosButton = m_pCategoryItem.AddChildItem(CCustomItemButton(_T("Position"), True, True))
        m_pGridItemPosButton.SetID(GRID_ITEM_POS_BUTTON)

        m_pGridItemPosX = (m_pCategoryItem.AddChildItem(CPropertyGridItemDouble(_T("X"), 0, _T("%.6f"))))
        m_pGridItemPosY = (m_pCategoryItem.AddChildItem(CPropertyGridItemDouble(_T("Y"), 0, _T("%.6f"))))
        m_pGridItemPosZ = (m_pCategoryItem.AddChildItem(CPropertyGridItemDouble(_T("Z"), 0, _T("%.6f"))))

        m_pGridItemPosX.SetID(GRID_ITEM_POS_X)
        m_pGridItemPosY.SetID(GRID_ITEM_POS_Y)
        m_pGridItemPosZ.SetID(GRID_ITEM_POS_Z)

        m_pGridItemTargetButton = m_pCategoryItem.AddChildItem(CCustomItemButton(_T("Target Postion"), True, True))
        m_pGridItemTargetButton.SetID(GRID_ITEM_MOVE_BUTTON)

        m_pGridItemTargetX = (m_pCategoryItem.AddChildItem(CPropertyGridItemDouble(_T("X"), 0, _T("%.6f"))))
        m_pGridItemTargetY = (m_pCategoryItem.AddChildItem(CPropertyGridItemDouble(_T("Y"), 0, _T("%.6f"))))
        m_pGridItemTargetZ = (m_pCategoryItem.AddChildItem(CPropertyGridItemDouble(_T("Z"), 0, _T("%.6f"))))

        m_pGridItemTargetX.SetID(GRID_ITEM_MOVE_X)
        m_pGridItemTargetY.SetID(GRID_ITEM_MOVE_Y)
        m_pGridItemTargetZ.SetID(GRID_ITEM_MOVE_Z)

        m_pCategoryItem.Expand()

    return 0

def OnInitialUpdate(self) -> None:
    CResizeFormView.OnInitialUpdate()


def OnSize(self, nType, cx, cy) -> None:
    CResizeFormView.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    if m_PropGrid.GetSafeHwnd() and m_staticRefree.GetSafeHwnd():
        rc: "RECT" = None

        m_staticRefree.GetWindowRect(rc)
        ScreenToClient(rc)
        m_PropGrid.MoveWindow(rc)

def OnShowWindow(self, bShow, nStatus) -> None:
    CWnd.OnShowWindow(bShow, nStatus)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    if not bShow:
        m_eButtonInputType = BUTTON_INPUT_TYPE_NONE

def SetProperty(self, pNode) -> None:
    m_pCurRefreeData = pNode

    m_iLastSelectedIndex_in_ListBoxNarrationList = LB_ERR

    v3Pos = m_pCurRefreeData.GetRefreePosition()

    m_pGridItemAngle.SetDouble(m_pCurRefreeData.GetAngleY())

    m_pGridItemPosX.SetDouble(v3Pos.x)
    m_pGridItemPosY.SetDouble(v3Pos.y)
    m_pGridItemPosZ.SetDouble(v3Pos.z)

    m_pGridItemMoveType.SetEnum( m_pCurRefreeData.GetMoveType() )
    m_pGridItemMoveSpeed.SetDouble( m_pCurRefreeData.GetMoveSpeed() )

    v3Pos = m_pCurRefreeData.GetTargetPos()

    m_pGridItemTargetX.SetDouble(v3Pos.x)
    m_pGridItemTargetY.SetDouble(v3Pos.y)
    m_pGridItemTargetZ.SetDouble(v3Pos.z)


    SetAnimIDEnum()

    if m_pCurRefreeData:
        vecAnim = m_pCurRefreeData.GetAnimList()
        for i in range(0, m_lcAnimationList.GetCount()):
            pAnimData = m_lcAnimationList.GetItemData(i)

            for each( RwUInt32 uiAnimID in vecAnim )
                if uiAnimID == pAnimData.uiAnimID:
                    m_lcSelectedAnimationList.AddString(pAnimData.strAnimName)
                    m_lcSelectedAnimationList.SetItemData(m_lcSelectedAnimationList.GetCount() - 1, pAnimData)
                    break

    m_ComboAnimPlayType.AddString(_T("Random"))
    m_ComboAnimPlayType.AddString(_T("Sequence"))
    m_ComboAnimPlayType.AddString(_T("Loop"))

    m_ComboAnimPlayType.SetCurSel( m_pCurRefreeData.GetAnimPlayType() )



    if m_pCurRefreeData:
        acBuffer = ""
        vecNarration = m_pCurRefreeData.GetNarrationList()
        for i in range(0, vecNarration.size()):
            iNarrationIndex = vecNarration[i]
            itoa(iNarrationIndex, acBuffer, 10)
            m_ListBoxNarrationList.AddString( acBuffer )

    m_ComboBoxNarrationPlayType.AddString(_T("Random"))
    m_ComboBoxNarrationPlayType.AddString(_T("Sequence"))

    m_ComboBoxNarrationPlayType.SetCurSel( m_pCurRefreeData.GetNarrationPlayType() )

def OnGridNotify(self, wParam, lParam) -> "LRESULT":
    if not m_pCurRefreeData:
        return 0

    if lParam != 0:
        pItem = lParam

        match pItem.GetID():
            case GRID_ITEM_ANGLE:
                fAngle = m_pGridItemAngle.GetDouble()
                if m_pCurRefreeData:
                    m_pCurRefreeData.SetAngleY(fAngle)

                break
            case GRID_ITEM_POS_BUTTON:
                m_eButtonInputType = BUTTON_INPUT_TYPE_POS
                break
            case GRID_ITEM_POS_X:
                v3Pos = m_pCurRefreeData.GetRefreePosition()
                v3Pos.x = m_pGridItemPosX.GetDouble()
                m_pCurRefreeData.SetRefreePosition(v3Pos)
                break
            case GRID_ITEM_POS_Y:
                v3Pos = m_pCurRefreeData.GetRefreePosition()
                v3Pos.y = m_pGridItemPosY.GetDouble()
                m_pCurRefreeData.SetRefreePosition(v3Pos)
                break
            case GRID_ITEM_POS_Z:
                v3Pos = m_pCurRefreeData.GetRefreePosition()
                v3Pos.z = m_pGridItemPosZ.GetDouble()
                m_pCurRefreeData.SetRefreePosition(v3Pos)
                break
            case GRID_ITEM_MOVE_TYPE:
                m_pCurRefreeData.SetMoveType( (CNtlSLCENodeReferee.ERefreeMoveType)m_pGridItemMoveType.GetEnum() )
                break
            case GRID_ITEM_MOVE_MOVE_SPEED:
                m_pCurRefreeData.SetMoveSpeed( m_pGridItemMoveSpeed.GetDouble() )
                break
            case GRID_ITEM_MOVE_BUTTON:
                m_eButtonInputType = BUTTON_INPUT_TYPE_TARGET_POS
                break
            case GRID_ITEM_MOVE_X:
                v3Pos = m_pCurRefreeData.GetTargetPos()
                v3Pos.x = m_pGridItemTargetX.GetDouble()
                m_pCurRefreeData.SetTargetPos(v3Pos)
                break
            case GRID_ITEM_MOVE_Y:
                v3Pos = m_pCurRefreeData.GetTargetPos()
                v3Pos.y = m_pGridItemTargetX.GetDouble()
                m_pCurRefreeData.SetTargetPos(v3Pos)
                break
            case GRID_ITEM_MOVE_Z:
                v3Pos = m_pCurRefreeData.GetTargetPos()
                v3Pos.z = m_pGridItemTargetX.GetDouble()
                m_pCurRefreeData.SetTargetPos(v3Pos)
                break

    return 0

def SetPickInfo(self, pPickInfo) -> None:
    if m_eButtonInputType == BUTTON_INPUT_TYPE_NONE:
        return
    elif m_eButtonInputType == BUTTON_INPUT_TYPE_POS:
        m_pGridItemPosX.SetDouble(pPickInfo.vPickPos.x)
        m_pGridItemPosY.SetDouble(pPickInfo.vPickPos.y)
        m_pGridItemPosZ.SetDouble(pPickInfo.vPickPos.z)

        m_pCurRefreeData.SetRefreePosition(pPickInfo.vPickPos)
    elif m_eButtonInputType == BUTTON_INPUT_TYPE_TARGET_POS:
        m_pGridItemTargetX.SetDouble(pPickInfo.vPickPos.x)
        m_pGridItemTargetY.SetDouble(pPickInfo.vPickPos.y)
        m_pGridItemTargetZ.SetDouble(pPickInfo.vPickPos.z)

        m_pCurRefreeData.SetTargetPos(pPickInfo.vPickPos)


    m_eButtonInputType = BUTTON_INPUT_TYPE_NONE

def SetAnimIDEnum(self) -> None:
    if m_lcAnimationList.GetCount() > 0:
        return

    iCount = 0
    pstrAnimName = None
    parser: "CNtlPLCharacterParser" = None
    xmlScript: "CNtlCharacterXMLScript" = None
    charPropery: "CNtlPLCharacterProperty" = None

    chCurDir = [None] * 1024  # was TCHAR[1024]
    GetCurrentDirectory(1024, chCurDir)
    strFullName = chCurDir
    strFullName += "\\devdata\\character\\N_HFI_M_H1.XML"

    if xmlScript.LoadCharacterScript(strFullName.c_str(), charPropery) == False:
        # 심판의 애니메이션 XML 파일이 없다
        AfxMessageBox("Can not found N_HFI_M_H1.XML file")
        return

    pAnimTable = charPropery.GetAnimTable()
    if not pAnimTable:
        AfxMessageBox("Not exist animation table of N_HFI_M_H1.XML")
        return

    # Common animation set
    for i in range(COMMON_ANIMATION_START, COMMON_ANIMATION_END + 1):
        pstrAnimName = parser.GetNPCMatchTable().GetString(i)
        if not pstrAnimName:
            continue

        pAnimData = NTL_NEW sANIM_DATA

        pAnimData.uiAnimID = i
        pAnimData.strAnimName = pstrAnimName.c_str()

        m_lcAnimationList.InsertString(iCount, pstrAnimName.c_str() )
        m_lcAnimationList.SetItemData(iCount, pAnimData)

        iCount += 1

    # trigger animation set
    for i in range(PC_TRIGGER_ANIMATION_START, PC_TRIGGER_ANIMATION_END + 1):
        pstrAnimName = parser.GetNPCMatchTable().GetString(i)
        if not pstrAnimName:
            continue

        pTypeAnimData = pAnimTable.Get(i)
        if not pTypeAnimData or pTypeAnimData.strAnimName.size() == 0:
            continue


        pAnimData = NTL_NEW sANIM_DATA

        pAnimData.uiAnimID = i
        pAnimData.strAnimName = pTypeAnimData.strAnimName.c_str()

        m_lcAnimationList.InsertString(iCount, pTypeAnimData.strAnimName.c_str() )
        m_lcAnimationList.SetItemData(iCount, pAnimData)

        iCount += 1

def OnLbnDblclkList_AnimList(self) -> None:
    # 선택된 m_lcAnimationList의 항목을 m_lcSelectedAnimationList에 추가한다

    iIndex = m_lcAnimationList.GetCurSel()
    pAnimData = m_lcAnimationList.GetItemData( iIndex )

    if m_pCurRefreeData.IsExistAnimId(pAnimData.uiAnimID):
        return

    m_pCurRefreeData.AppendAnimId(pAnimData.uiAnimID)

    m_lcSelectedAnimationList.AddString(pAnimData.strAnimName)
    m_lcSelectedAnimationList.SetItemData(m_lcSelectedAnimationList.GetCount() - 1, pAnimData)

def OnBnClickedButton_Delete(self) -> None:
    # m_lcSelectedAnimationList의 항목을 삭제한다

    iIndex = m_lcSelectedAnimationList.GetCurSel()
    if iIndex == LB_ERR:
        return

    if m_pCurRefreeData.IsPlay():
        AfxMessageBox(_T("Refree Playing!"))
        return

    pAnimData = m_lcSelectedAnimationList.GetItemData(iIndex)
    m_pCurRefreeData.RemoveAnimId(pAnimData.uiAnimID)

    m_lcSelectedAnimationList.DeleteString(iIndex)

def OnBnClickedButton_Up(self) -> None:
    # 선택된 m_lcSelectedAnimationList의 항목을 한단계 위로 올린다

    iIndex = m_lcSelectedAnimationList.GetCurSel()
    if iIndex == LB_ERR:
        return

    if iIndex <= 0:
        return

    if m_pCurRefreeData.IsPlay():
        AfxMessageBox(_T("Refree Playing!"))
        return

    pAnimData = m_lcSelectedAnimationList.GetItemData(iIndex)

    m_lcSelectedAnimationList.InsertString(iIndex - 1, pAnimData.strAnimName)
    m_lcSelectedAnimationList.SetItemData(iIndex - 1, pAnimData)

    m_lcSelectedAnimationList.DeleteString(iIndex + 1)

    m_lcSelectedAnimationList.SetCurSel(iIndex - 1)


    # CNtlSLCENode 정렬
    m_pCurRefreeData.RemoveAllAnimId()

    for i in range(0, m_lcSelectedAnimationList.GetCount()):
        pAnimData = m_lcSelectedAnimationList.GetItemData( i )
        m_pCurRefreeData.AppendAnimId(pAnimData.uiAnimID)

def OnBnClickedButton_Down(self) -> None:
    # 선택된 m_lcSelectedAnimationList의 항목을 한단계 아래로 올린다

    iIndex = m_lcSelectedAnimationList.GetCurSel()
    if iIndex == LB_ERR:
        return

    if iIndex >= m_lcSelectedAnimationList.GetCount() - 1:
        return

    if m_pCurRefreeData.IsPlay():
        AfxMessageBox(_T("Refree Playing!"))
        return

    pAnimData = m_lcSelectedAnimationList.GetItemData(iIndex)

    m_lcSelectedAnimationList.InsertString(iIndex + 2, pAnimData.strAnimName)
    m_lcSelectedAnimationList.SetItemData(iIndex + 2, pAnimData)

    m_lcSelectedAnimationList.SetCurSel(iIndex + 2)

    m_lcSelectedAnimationList.DeleteString(iIndex)


    # CNtlSLCENode 정렬
    m_pCurRefreeData.RemoveAllAnimId()

    for i in range(0, m_lcSelectedAnimationList.GetCount()):
        pAnimData = m_lcSelectedAnimationList.GetItemData( i )
        m_pCurRefreeData.AppendAnimId(pAnimData.uiAnimID)

def DestroyListItem(self) -> None:
    for i in range(0, m_lcAnimationList.GetCount()):
        pAnimData = m_lcAnimationList.GetItemData(i)
        NTL_DELETE(pAnimData)

    m_lcAnimationList.ResetContent()
    m_lcSelectedAnimationList.ResetContent()

def OnCbnSelchangeCombo1(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    m_pCurRefreeData.SetAnimPlayType( m_ComboAnimPlayType.GetCurSel() )

def OnBnClickedButton_NarrationAdd(self) -> None:
    if not m_pCurRefreeData:
        return

    strText: "CString" = None
    GetDlgItemText(IDC_EDIT_NARRATION_ID, strText)

    iNarrationIndex = atoi(strText.GetString())
    if iNarrationIndex == 0:
        AfxMessageBox("You only can input number")
        return

    acBuffer = ""
    itoa(iNarrationIndex, acBuffer, 10)
    m_ListBoxNarrationList.AddString(acBuffer)
    m_pCurRefreeData.AppendNarrationIndex(iNarrationIndex)
    SetDlgItemText(IDC_EDIT_NARRATION_ID, _T(""))

def OnBnClickedButton_NarrationDelete(self) -> None:
    iIndex = m_ListBoxNarrationList.GetCurSel()
    if iIndex == LB_ERR:
        return

    if m_pCurRefreeData.IsPlay():
        AfxMessageBox(_T("Refree Playing!"))
        return

    m_pCurRefreeData.RemoveNarrationIndex(iIndex)
    m_ListBoxNarrationList.DeleteString(iIndex)

def OnLbnSelchangeList_Narration(self) -> None:
    m_iLastSelectedIndex_in_ListBoxNarrationList = m_ListBoxNarrationList.GetCurSel()

def OnBnClickedButton_NarrationUp(self) -> None:
    # 선택된 m_ListBoxNarrationList의 항목을 한단계 위로 올린다

    iIndex = m_ListBoxNarrationList.GetCurSel()
    if iIndex == LB_ERR:
        return

    if iIndex <= 0:
        return

    if m_pCurRefreeData.IsPlay():
        AfxMessageBox(_T("Refree Playing!"))
        return

    strText: "CString" = None
    m_ListBoxNarrationList.GetText(iIndex, strText)

    m_ListBoxNarrationList.InsertString(iIndex - 1, strText)
    m_ListBoxNarrationList.DeleteString(iIndex + 1)

    m_ListBoxNarrationList.SetCurSel(iIndex - 1)


    RefreshNarrationList()

def OnBnClickedButton_NarrationDown(self) -> None:
    # 선택된 m_ListBoxNarrationList의 항목을 한단계 아래로 올린다

    iIndex = m_ListBoxNarrationList.GetCurSel()
    if iIndex == LB_ERR:
        return

    if iIndex >= m_ListBoxNarrationList.GetCount() - 1:
        return

    if m_pCurRefreeData.IsPlay():
        AfxMessageBox(_T("Refree Playing!"))
        return

    strText: "CString" = None
    m_ListBoxNarrationList.GetText(iIndex, strText)

    m_ListBoxNarrationList.InsertString(iIndex + 2, strText)
    m_ListBoxNarrationList.SetCurSel(iIndex + 2)

    m_ListBoxNarrationList.DeleteString(iIndex)

    RefreshNarrationList()

def OnCbnSelchangeCombo_NarrationPlayType(self) -> None:
    m_pCurRefreeData.SetNarrationPlayType( m_ComboBoxNarrationPlayType.GetCurSel() )

def RefreshNarrationList(self) -> None:
    strText: "CString" = None

    # CNtlSLCENode 정렬
    m_pCurRefreeData.RemoveAllNarrationIndex()

    for i in range(0, m_ListBoxNarrationList.GetCount()):
        m_ListBoxNarrationList.GetText(i, strText)

        if strText.GetLength() > 0:
            iNarrationIndex = atoi(strText.GetString())
            m_pCurRefreeData.AppendNarrationIndex(iNarrationIndex)
