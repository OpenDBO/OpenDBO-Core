# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteSpawnSearch.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteSpawnSearch.cpp` (1204 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteSpawnSearch.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from ProgressWnd import *  # noqa: F403 (it is fine)
from PaletteSpawnSearch import *  # noqa: F403 (it is fine)
from SpawnManager import *  # noqa: F403 (it is fine)
from SpawnContainer import *  # noqa: F403 (it is fine)
from Spawn import *  # noqa: F403 (it is fine)
from SpawnInstNode import *  # noqa: F403 (it is fine)
from NtlWeControlUi import *  # noqa: F403 (it is fine)
from CameraAttrDlg import *  # noqa: F403 (it is fine)
from PaletteSpawnPath import *  # noqa: F403 (it is fine)
from PaletteSpawn import *  # noqa: F403 (it is fine)
from SpawnManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)

from NtlSLApi import *  # noqa: F403 (it is fine)

from TableContainer import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from MObTable import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)

from NtlWEUtil import *  # noqa: F403 (it is fine)

# CPaletteSpawnSearch 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteSpawnSearch::IDD, pParent)
        def m_StrMinLvl(_T) -> ",":
            def m_StrMaxLvl(_T) -> ",":
                def m_StrSpawnIndex(_T) -> ",":
                    def m_StrSpawnCountInfo(_T) -> ",":
                        def m_strFieldNumber(_T) -> ",":
                            def m_strNestCount(_T) -> ",":
                                def m_strCoolTime(_T) -> ",":
                                    def m_strWanderRange(_T) -> ",":
                                        def m_strMoveRange(_T) -> ",":
                                            def m_strDelayTime(_T) -> ",":
                                                def m_strPathIndex(_T) -> ",":
                                                    def m_strSpawnGroupIdx(_T) -> ",":
                                                        def m_strPlayScriptIdx(_T) -> ",":
                                                            def m_strPlayScriptSceneIdx(_T) -> ",":
                                                                def m_strAIScriptIdx(_T) -> ",":
                                                                    def m_strAIScriptSceneIdx(_T) -> ",":
                                                                        for i in range(0, ESPAWNLIST_NUM):
                                                                            m_AscendingSortFlags[i] = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_LIST_OPTION, m_SpawnListOptionCombo)
    DDX_Control(pDX, IDC_SPAWN_LIST, m_SpawnList)
    DDX_Text(pDX, IDC_LEVEL_MIN, m_StrMinLvl)
    DDX_Text(pDX, IDC_LEVEL_MAX, m_StrMaxLvl)
    DDX_Text(pDX, IDC_SPAWN_INDEX, m_StrSpawnIndex)
    DDX_Text(pDX, IDC_SPAWN_COUNT_INFO, m_StrSpawnCountInfo)
    DDX_Text(pDX, IDC_FIELD_NUMBER, m_strFieldNumber)
    DDX_Text(pDX, IDC_INDEX, m_strIndex)
    DDX_Text(pDX, IDC_NEST_COUNT, m_strNestCount)
    DDX_Text(pDX, IDC_COOL_TIME, m_strCoolTime)
    DDX_Text(pDX, IDC_WANDER_RANGE, m_strWanderRange)
    DDX_Text(pDX, IDC_MOVE_RANGE, m_strMoveRange)
    DDX_Text(pDX, IDC_DELAY_TIME, m_strDelayTime)
    DDX_Text(pDX, IDC_PATH_INDEX, m_strPathIndex)
    DDX_Text(pDX, IDC_SPAWN_GROUP_IDX, m_strSpawnGroupIdx)
    DDX_Text(pDX, IDC_PLAYSCRIPT_IDX, m_strPlayScriptIdx)
    DDX_Text(pDX, IDC_PLAYSCRIPT_SCENE_IDX, m_strPlayScriptSceneIdx)
    DDX_Control(pDX, IDC_COMBO1, m_cbMoveType)
    DDX_Text(pDX, IDC_AISCRIPT_IDX, m_strAIScriptIdx)
    DDX_Text(pDX, IDC_AISCRIPT_SCENE_IDX, m_strAIScriptSceneIdx)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_NOTIFY(arg0, arg1, OnLvnItemchangedPathlist):
        def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeListOption):
            def ON_NOTIFY(arg0, arg1, OnLvnItemchangedSpawnList):
                def ON_BN_CLICKED(arg0, OnBnClickedCreate):
                    def ON_BN_CLICKED(arg0, OnBnClickedDelete):
                        def ON_BN_CLICKED(arg0, OnBnClickedCancel):
                            def ON_NOTIFY(arg0, arg1, OnLvnColumnclickSpawnList):
                                def ON_BN_CLICKED(arg0, OnBnClickedPortal):
                                    def ON_BN_CLICKED(arg0, OnBnClickedIndexOk):
                                        def ON_BN_CLICKED(arg0, OnBnClickedNestCountOk):
                                            def ON_BN_CLICKED(arg0, OnBnClickedCoolTimeOk):
                                                def ON_BN_CLICKED(arg0, OnBnClickedMoveTypeOk):
                                                    def ON_BN_CLICKED(arg0, OnBnClickedWanderRangeOk):
                                                        def ON_BN_CLICKED(arg0, OnBnClickedMoveRangeOk):
                                                            def ON_BN_CLICKED(arg0, OnBnClickedDelayTimeOk):
                                                                def ON_BN_CLICKED(arg0, OnBnClickedPathIndexOk):
                                                                    def ON_BN_CLICKED(arg0, OnBnClickedSpawnGroupIdxOk):
                                                                        def ON_BN_CLICKED(arg0, OnBnClickedPlayscriptIdxOk):
                                                                            def ON_BN_CLICKED(arg0, OnBnClickedPlayscriptSceneIdxOk):
                                                                                def ON_BN_CLICKED(arg0, OnBnClickedAllOk):
                                                                                    def ON_BN_CLICKED(arg0, OnBnClickedAiscriptIdxOk):
                                                                                        def ON_BN_CLICKED(arg0, OnBnClickedAiscriptSceneIdxOk):
                                                                                            def ON_BN_CLICKED(arg0, OnBnClickedExportSpawnList):
                                                                                                def ON_BN_CLICKED(arg0, OnBnClickedExportRuleOut):
                                                                                                    def END_MESSAGE_MAP():

                                                                                                        # CPaletteSpawnSearch 메시지 처리기입니다.
                                                                                                        def PreTranslateMessage(self, pMsg) -> "BOOL":
                                                                                                            match pMsg.wParam:
                                                                                                                case VK_ESCAPE:
                                                                                                                    return True
                                                                                                                case VK_RETURN:
                                                                                                                    return True
                                                                                                                case _:
                                                                                                                    break

                                                                                                            return CDialog.PreTranslateMessage(pMsg)

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    SetWindowPos(CWnd.wndTopMost, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE)

    m_SpawnListOptionCombo.SetCurSel(0)

    m_SpawnList.InsertColumn(ESPAWNLIST_FIELD_NUMBER, "Field Number", LVCFMT_CENTER, 80)
    m_SpawnList.InsertColumn(ESPAWNLIST_INDEX, "Index", LVCFMT_CENTER, 40)
    m_SpawnList.InsertColumn(ESPAWNLIST_NAME, "Name", LVCFMT_CENTER, 40)
    m_SpawnList.InsertColumn(ESPAWNLIST_LEVEL, "Level", LVCFMT_CENTER, 40)
    m_SpawnList.InsertColumn(ESPAWNLIST_POSITION, "Position", LVCFMT_CENTER, 80)
    m_SpawnList.InsertColumn(ESPAWNLIST_NEST_COUNT, "Nest Count", LVCFMT_CENTER, 80)
    m_SpawnList.InsertColumn(ESPAWNLIST_COOL_TIME, "Cool Time", LVCFMT_CENTER, 80)
    m_SpawnList.InsertColumn(ESPAWNLIST_MOVE_TYPE, "Move Type", LVCFMT_CENTER, 80)
    m_SpawnList.InsertColumn(ESPAWNLIST_WANDER_RANGE, "Wander Range", LVCFMT_CENTER, 80)
    m_SpawnList.InsertColumn(ESPAWNLIST_MOVE_RANGE, "Move Range", LVCFMT_CENTER, 80)
    m_SpawnList.InsertColumn(ESPAWNLIST_DELAY_TIME, "Delay Time", LVCFMT_CENTER, 80)
    m_SpawnList.InsertColumn(ESPAWNLIST_PATH_INDEX, "Path Index", LVCFMT_CENTER, 80)
    m_SpawnList.InsertColumn(ESPAWNLIST_SPAWN_GROUP_INDEX, "Spawn Group Idx", LVCFMT_CENTER, 80)
    m_SpawnList.InsertColumn(ESPAWNLIST_PLAY_SCRIPT_INDEX, "PlayScript Idx", LVCFMT_CENTER, 80)
    m_SpawnList.InsertColumn(ESPAWNLIST_PLAY_SCRIPT_SCENE_INDEX, "PlayScript Scene Idx", LVCFMT_CENTER, 80)
    m_SpawnList.InsertColumn(ESPAWNLIST_AI_SCRIPT_INDEX, "AIScript Idx", LVCFMT_CENTER, 80)
    m_SpawnList.InsertColumn(ESPAWNLIST_AI_SCRIPT_SCENE_INDEX, "AIScript Scene Idx", LVCFMT_CENTER, 80)
    m_SpawnList.SetExtendedStyle(LVS_EX_GRIDLINES | LVS_EX_FULLROWSELECT)

    UpdateData(False)

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnLvnItemchangedPathlist(self, pNMHDR, pResult) -> None:
    pNMLV = LPNMLISTVIEW(pNMHDR)
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    *pResult = 0

def OnCbnSelchangeListOption(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnLvnItemchangedSpawnList(self, pNMHDR, pResult) -> None:
    pNMLV = LPNMLISTVIEW(pNMHDR)
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.

    if pNMLV and (pNMLV.uNewState == (LVIS_FOCUSED | LVIS_SELECTED)):
        RefreshSpawnCount()
        ReFreshModification()

    *pResult = 0

def OnBnClickedCreate(self) -> None:
    RefreshSpawnList()

def OnBnClickedDelete(self) -> None:
    SelCount = m_SpawnList.GetSelectedCount()
    FirstItemSymbol = -1

    if SelCount > 0:
        for i in range(0, SelCount):
            FirstItemSymbol = m_SpawnList.GetNextItem(FirstItemSymbol, LVNI_SELECTED)
            if FirstItemSymbol != -1:
                _StrField = m_SpawnList.GetItemText(FirstItemSymbol, 0)
                _StrIndex = m_SpawnList.GetItemText(FirstItemSymbol, 1)
                _StrName = m_SpawnList.GetItemText(FirstItemSymbol, 2)
                _StrLevel = m_SpawnList.GetItemText(FirstItemSymbol, 3)
                _StrPos = m_SpawnList.GetItemText(FirstItemSymbol, 4)
                _StrCNM = m_SpawnList.GetItemText(FirstItemSymbol, 5)

                _ByField = RwInt32(atoi(_StrField.GetBuffer(0)))
                _ByIndex = RwInt32(atoi(_StrIndex.GetBuffer(0)))
                _ByLevel = RwInt32(atoi(_StrLevel.GetBuffer(0)))
                _ByCNM = RwInt32(atoi(_StrCNM.GetBuffer(0)))
                _ByPos: "RwV3d" = None

                TmpIndex = _StrPos.Find(',')
                _StrX = _StrPos.Left(TmpIndex); _StrPos.Delete(0, TmpIndex + 2)

                TmpIndex = _StrPos.Find(',')
                _StrY = _StrPos.Left(TmpIndex); _StrPos.Delete(0, TmpIndex + 2)

                _StrZ = _StrPos

                _ByPos.x = RwReal(atof(_StrX.GetBuffer(0)))
                _ByPos.y = RwReal(atof(_StrY.GetBuffer(0)))
                _ByPos.z = RwReal(atof(_StrZ.GetBuffer(0)))

                #GetSpawnInstance()->OnDeleteSpawn(_ByField, _ByIndex, _StrName.GetBuffer(0), _ByLevel, _ByPos, _ByCNM);
                GetSpawnInstance().OnDeleteSpawn(_ByPos)

    RefreshSpawnList()

def OnBnClickedCancel(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    OnCancel()

def InsertNode(self, _FieldNum, _Index, Name, _SpawnLvl, _Pos, pData) -> "VOID":
    lvi: "LVITEM" = None
    SpawnData = [None] * ESPAWNLIST_NUM  # was CString[ESPAWNLIST_NUM]

    Tmp = Name.c_str()
    Idx = RwInt32(Tmp.Find('(')); CSpawn* pSpawn = CSpawn(pData); SpawnData[ESPAWNLIST_FIELD_NUMBER].Format("%d", _FieldNum); SpawnData[ESPAWNLIST_INDEX].Format("%d", _Index); SpawnData[ESPAWNLIST_NAME] = Tmp.Left(Idx); SpawnData[ESPAWNLIST_LEVEL].Format("%d", _SpawnLvl); SpawnData[ESPAWNLIST_POSITION].Format("%.2f, %.2f, %.2f", _Pos.x, _Pos.y, _Pos.z); SpawnData[ESPAWNLIST_NEST_COUNT].Format("%d", pSpawn.GetNestMemberCnt()); SpawnData[ESPAWNLIST_COOL_TIME].Format("%d", pSpawn.GetSpawnMacro().m_CoolTime); SpawnData[ESPAWNLIST_MOVE_TYPE].Format("%d", pSpawn.GetSpawnMacro().m_MoveType); SpawnData[ESPAWNLIST_WANDER_RANGE].Format("%.2f", pSpawn.GetSpawnMacro().m_WanderRange); SpawnData[ESPAWNLIST_MOVE_RANGE].Format("%.2f", pSpawn.GetSpawnMacro().m_MoveRange); SpawnData[ESPAWNLIST_DELAY_TIME].Format("%.2f", pSpawn.GetSpawnMacro().m_DelayTime); SpawnData[ESPAWNLIST_PATH_INDEX].Format("%d", pSpawn.GetPathIndex()); SpawnData[ESPAWNLIST_SPAWN_GROUP_INDEX].Format("%u", pSpawn.GetGroupIdx()); SpawnData[ESPAWNLIST_PLAY_SCRIPT_INDEX].Format("%u", pSpawn.GetPlayScriptIdx()); SpawnData[ESPAWNLIST_PLAY_SCRIPT_SCENE_INDEX].Format("%u", pSpawn.GetPlayScriptSceneIdx()); SpawnData[ESPAWNLIST_AI_SCRIPT_INDEX].Format("%u", pSpawn.GetAIScriptIdx()); SpawnData[ESPAWNLIST_AI_SCRIPT_SCENE_INDEX].Format("%u", pSpawn.GetAIScriptSceneIdx()); lvi.mask = LVIF_TEXT; lvi.iItem = m_SpawnList.GetItemCount(); lvi.iImage = 0; for (int i = 0; i < ESPAWNLIST_NUM; i += 1)
    SpawnIdx = atoi(m_StrSpawnIndex.GetBuffer(0))

    # by level
    if DatumMode == 0:
        if MinLvl < 0 or not MinLvl or MaxLvl < 0 or not MaxLvl:
            AfxMessageBox("Min Level, Max Level can't be negative values or zero.")
            return False
    # by index
    elif DatumMode == 1:
        if not SpawnIdx:
            AfxMessageBox("MOB or NPC index can't be zero.")
            return False

    pSC = GetSpawnInstance().GetSpawnContainer()
    The = pSC.SIN_BEGIN()
    iNum = 0
    iIndex = 0

    while The != pSC.SIN_END():
        pSIN = The.second
        vector<CSpawn*>.iterator TheSpawn = pSIN.BEGIN()

        while TheSpawn != pSIN.END():
            iNum += 1
            TheSpawn += 1
        The += 1

    CProgressWnd WndProgress(AfxGetMainWnd(), "Spawn")
    WndProgress.GoModal()
    WndProgress.SetRange(0, iNum)

    The = pSC.SIN_BEGIN()
    while The != pSC.SIN_END():
        pSIN = The.second
        vector<CSpawn*>.iterator TheSpawn = pSIN.BEGIN()

        while TheSpawn != pSIN.END():
            pCurSpawn = (*TheSpawn)

            # get a current level
            Tmp = pCurSpawn.m_Name.c_str()
            IdxF = RwInt32(Tmp.Find('(')); RwInt32 IdxR = RwInt32(Tmp.Find("레")); RwInt32 IdxDiff = IdxR - IdxF; CString Level = Tmp; Level.Delete(0, IdxF + 1); RwInt32 CntNumber = RwInt32(Level.Find("레")); Level = Level.Left(CntNumber); RwInt32 CurLvl = RwInt32(atoi(Level.GetBuffer(0))); if(DatumMode == 0)
            m_strAIScriptIdx.Format("%u", pSpawn.GetAIScriptIdx())
            m_strAIScriptSceneIdx.Format("%u", pSpawn.GetAIScriptSceneIdx())
        #FirstItemSymbol = m_SpawnList.GetNextItem(FirstItemSymbol, LVNI_SELECTED);
    UpdateData(False)

def OnSortData(self, _Index) -> "RwBool":
    pLc = GetDlgItem(IDC_SPAWN_LIST)
    totItems = pLc.GetItemCount()

    # Callback Item Setting
    for i in range(0, totItems):
        dw = pLc.GetItemData(i)
        txt = pLc.GetItemText(i, _Index)

        pLc.SetItemData(i, (CSortData(txt, dw)))

    if _Index == 2 or _Index == 4:
        pLc.SortItems(StringCompare, m_AscendingSortFlags[_Index])
    else:
        pLc.SortItems(NumberCompare, m_AscendingSortFlags[_Index])

    for i in range(0, totItems):
        pItem = (pLc.GetItemData(i))
        ASSERT(pItem)

        pLc.SetItemData(i, pItem.m_dw)

        del pItem

    return True

def OnLvnColumnclickSpawnList(self, pNMHDR, pResult) -> None:
    pNMLV = LPNMLISTVIEW(pNMHDR)

    if not OnSortData(pNMLV.iSubItem):
        return

    m_AscendingSortFlags[pNMLV.iSubItem] = not m_AscendingSortFlags[pNMLV.iSubItem]

    *pResult = 0

def OnBnClickedPortal(self) -> None:
    SelCount = m_SpawnList.GetSelectedCount()

    if SelCount > 1:
        AfxMessageBox("can't portal to multi path points please choose one path point.")
        return

    if not SelCount:
        AfxMessageBox("please choose a path point.")
        return

    SelIndex = m_SpawnList.GetSelectionMark()
    FirstItemSymbol = -1

    FirstItemSymbol = m_SpawnList.GetNextItem(FirstItemSymbol, LVNI_SELECTED)
    if FirstItemSymbol != -1:
        _StrPos = m_SpawnList.GetItemText(FirstItemSymbol, 4)
        _ByPos: "RwV3d" = None

        TmpIndex = _StrPos.Find(',')
        _StrX = _StrPos.Left(TmpIndex)
        _StrPos.Delete(0, TmpIndex + 2)

        TmpIndex = _StrPos.Find(',')
        _StrY = _StrPos.Left(TmpIndex)
        _StrPos.Delete(0, TmpIndex + 2)

        _StrZ = _StrPos

        _ByPos.x = RwReal(atof(_StrX.GetBuffer(0)))
        _ByPos.y = RwReal(atof(_StrY.GetBuffer(0)))
        _ByPos.z = RwReal(atof(_StrZ.GetBuffer(0)))

        GetSpawnInstance().OnPortalTo(_ByPos)

        # force the camera to be free
        CNtlWeControlUi.GetInstance().SetActiveWeController(dGETAPP().GetNtlGameCamera())
        dGETFRM().m_pCameraPortal.SetCurCamMode(0)

def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_SHOWWINDOW:
            break
        case WM_CLOSE:
            dGETFRM().m_pSpawnPalette.ShowWindow(SW_SHOW)
            dGETFRM().m_pSpawnPalette.m_PathDialogOpend = False
            dGETFRM().m_pSpawnPalette.ShowWindow(SW_SHOW)
            dGETFRM().m_pSpawnPalette.m_NavigatorDialogOpend = False
            GetSpawnInstance().SetPathModeActive(False)
            GetSpawnInstance().SetNavigatorModeActive(False)
            break

    return CDialog.WindowProc(message, wParam, lParam)
def OnBnClickedIndexOk(self) -> None:
    UpdateData(True)
    FirstItemSymbol = m_SpawnList.GetNextItem(-1, LVNI_SELECTED)
    while FirstItemSymbol != -1:
        pSpawn = m_SpawnList.GetItemData(FirstItemSymbol)
        if pSpawn != None:
            GetSpawnInstance().ChangeSpawnModel(pSpawn, atoi(m_strIndex))
            RefreshSpawnListItem(FirstItemSymbol, pSpawn)
        FirstItemSymbol = m_SpawnList.GetNextItem(FirstItemSymbol, LVNI_SELECTED)
    UpdateData(False)

def OnBnClickedNestCountOk(self) -> None:
    UpdateData(True)
    FirstItemSymbol = m_SpawnList.GetNextItem(-1, LVNI_SELECTED)
    while FirstItemSymbol != -1:
        pSpawn = m_SpawnList.GetItemData(FirstItemSymbol)
        if pSpawn != None:
            GetSpawnInstance().ChangeSpawnNestCount(pSpawn, atoi(m_strNestCount))
            RefreshSpawnListItem(FirstItemSymbol, pSpawn)
        FirstItemSymbol = m_SpawnList.GetNextItem(FirstItemSymbol, LVNI_SELECTED)
    UpdateData(False)

def OnBnClickedCoolTimeOk(self) -> None:
    UpdateData(True)
    FirstItemSymbol = m_SpawnList.GetNextItem(-1, LVNI_SELECTED)
    while FirstItemSymbol != -1:
        pSpawn = m_SpawnList.GetItemData(FirstItemSymbol)
        if pSpawn != None:
            GetSpawnInstance().ChangeSpawnCoolTime(pSpawn, atoi(m_strCoolTime))
            RefreshSpawnListItem(FirstItemSymbol, pSpawn)
        FirstItemSymbol = m_SpawnList.GetNextItem(FirstItemSymbol, LVNI_SELECTED)
    UpdateData(False)

def OnBnClickedMoveTypeOk(self) -> None:
    UpdateData(True)
    FirstItemSymbol = m_SpawnList.GetNextItem(-1, LVNI_SELECTED)
    while FirstItemSymbol != -1:
        pSpawn = m_SpawnList.GetItemData(FirstItemSymbol)
        if pSpawn != None:
            GetSpawnInstance().ChangeSpawnMoveType(pSpawn, m_cbMoveType.GetCurSel())
            RefreshSpawnListItem(FirstItemSymbol, pSpawn)
        FirstItemSymbol = m_SpawnList.GetNextItem(FirstItemSymbol, LVNI_SELECTED)

    UpdateData(False)

def OnBnClickedWanderRangeOk(self) -> None:
    UpdateData(True)
    FirstItemSymbol = m_SpawnList.GetNextItem(-1, LVNI_SELECTED)
    while FirstItemSymbol != -1:
        pSpawn = m_SpawnList.GetItemData(FirstItemSymbol)
        if pSpawn != None:
            GetSpawnInstance().ChangeSpawnWanderRange(pSpawn, RwReal(atof(m_strWanderRange)))
            RefreshSpawnListItem(FirstItemSymbol, pSpawn)
        FirstItemSymbol = m_SpawnList.GetNextItem(FirstItemSymbol, LVNI_SELECTED)
    UpdateData(False)

def OnBnClickedMoveRangeOk(self) -> None:
    UpdateData(True)
    FirstItemSymbol = m_SpawnList.GetNextItem(-1, LVNI_SELECTED)
    while FirstItemSymbol != -1:
        pSpawn = m_SpawnList.GetItemData(FirstItemSymbol)
        if pSpawn != None:
            GetSpawnInstance().ChangeSpawnMoveRange(pSpawn, RwReal(atof(m_strMoveRange)))
            RefreshSpawnListItem(FirstItemSymbol, pSpawn)
        FirstItemSymbol = m_SpawnList.GetNextItem(FirstItemSymbol, LVNI_SELECTED)
    UpdateData(False)

def OnBnClickedDelayTimeOk(self) -> None:
    UpdateData(True)
    FirstItemSymbol = m_SpawnList.GetNextItem(-1, LVNI_SELECTED)
    while FirstItemSymbol != -1:
        pSpawn = m_SpawnList.GetItemData(FirstItemSymbol)
        if pSpawn != None:
            GetSpawnInstance().ChangeSpawnDelayTime(pSpawn, RwReal(atof(m_strDelayTime)))
            RefreshSpawnListItem(FirstItemSymbol, pSpawn)
        FirstItemSymbol = m_SpawnList.GetNextItem(FirstItemSymbol, LVNI_SELECTED)
    UpdateData(False)

def OnBnClickedPathIndexOk(self) -> None:
    UpdateData(True)
    FirstItemSymbol = m_SpawnList.GetNextItem(-1, LVNI_SELECTED)
    while FirstItemSymbol != -1:
        pSpawn = m_SpawnList.GetItemData(FirstItemSymbol)
        if pSpawn != None:
            GetSpawnInstance().ChangeSpawnPathIndex(pSpawn, atoi(m_strPathIndex))
            RefreshSpawnListItem(FirstItemSymbol, pSpawn)
        FirstItemSymbol = m_SpawnList.GetNextItem(FirstItemSymbol, LVNI_SELECTED)
    UpdateData(False)

def OnBnClickedSpawnGroupIdxOk(self) -> None:
    UpdateData(True)
    FirstItemSymbol = m_SpawnList.GetNextItem(-1, LVNI_SELECTED)
    while FirstItemSymbol != -1:
        pSpawn = m_SpawnList.GetItemData(FirstItemSymbol)
        if pSpawn != None:
            GetSpawnInstance().ChangeSpawnGroupIndex(pSpawn, DWORD(atoi(m_strSpawnGroupIdx)))
            RefreshSpawnListItem(FirstItemSymbol, pSpawn)
        FirstItemSymbol = m_SpawnList.GetNextItem(FirstItemSymbol, LVNI_SELECTED)
    UpdateData(False)

def OnBnClickedPlayscriptIdxOk(self) -> None:
    UpdateData(True)
    FirstItemSymbol = m_SpawnList.GetNextItem(-1, LVNI_SELECTED)
    while FirstItemSymbol != -1:
        pSpawn = m_SpawnList.GetItemData(FirstItemSymbol)
        if pSpawn != None:
            GetSpawnInstance().ChangeSpawnPlayScriptIndex(pSpawn, DWORD(atoi(m_strPlayScriptIdx)))
            RefreshSpawnListItem(FirstItemSymbol, pSpawn)
        FirstItemSymbol = m_SpawnList.GetNextItem(FirstItemSymbol, LVNI_SELECTED)
    UpdateData(False)

def OnBnClickedPlayscriptSceneIdxOk(self) -> None:
    UpdateData(True)
    FirstItemSymbol = m_SpawnList.GetNextItem(-1, LVNI_SELECTED)
    while FirstItemSymbol != -1:
        pSpawn = m_SpawnList.GetItemData(FirstItemSymbol)
        if pSpawn != None:
            GetSpawnInstance().ChangeSpawnPlayScriptSceneIndex(pSpawn, DWORD(atoi(m_strPlayScriptSceneIdx)))
            RefreshSpawnListItem(FirstItemSymbol, pSpawn)
        FirstItemSymbol = m_SpawnList.GetNextItem(FirstItemSymbol, LVNI_SELECTED)
    UpdateData(False)

def OnBnClickedAllOk(self) -> None:
    UpdateData(True)
    if AfxMessageBox("Do you want modify data?", MB_YESNO) == IDYES:
        FirstItemSymbol = m_SpawnList.GetNextItem(-1, LVNI_SELECTED)
        while FirstItemSymbol != -1:
            pSpawn = m_SpawnList.GetItemData(FirstItemSymbol)
            if pSpawn != None:
                GetSpawnInstance().ChangeSpawnModel(pSpawn, atoi(m_strIndex))
                GetSpawnInstance().ChangeSpawnNestCount(pSpawn, atoi(m_strNestCount))
                GetSpawnInstance().ChangeSpawnCoolTime(pSpawn, atoi(m_strCoolTime))
                GetSpawnInstance().ChangeSpawnMoveType(pSpawn, m_cbMoveType.GetCurSel())
                GetSpawnInstance().ChangeSpawnWanderRange(pSpawn, RwReal(atof(m_strWanderRange)))
                GetSpawnInstance().ChangeSpawnMoveRange(pSpawn, RwReal(atof(m_strMoveRange)))
                GetSpawnInstance().ChangeSpawnDelayTime(pSpawn, RwReal(atof(m_strDelayTime)))
                GetSpawnInstance().ChangeSpawnPathIndex(pSpawn, atoi(m_strPathIndex))
                GetSpawnInstance().ChangeSpawnGroupIndex(pSpawn, DWORD(atoi(m_strSpawnGroupIdx)))
                GetSpawnInstance().ChangeSpawnPlayScriptIndex(pSpawn, DWORD(atoi(m_strPlayScriptIdx)))
                GetSpawnInstance().ChangeSpawnPlayScriptSceneIndex(pSpawn, DWORD(atoi(m_strPlayScriptSceneIdx)))
                GetSpawnInstance().ChangeSpawnAIScriptIndex(pSpawn, DWORD(atoi(m_strAIScriptIdx)))
                GetSpawnInstance().ChangeSpawnAIScriptSceneIndex(pSpawn, DWORD(atoi(m_strAIScriptSceneIdx)))
                RefreshSpawnListItem(FirstItemSymbol, pSpawn)
            FirstItemSymbol = m_SpawnList.GetNextItem(FirstItemSymbol, LVNI_SELECTED)
    UpdateData(False)

def OnBnClickedAiscriptIdxOk(self) -> None:
    UpdateData(True)
    FirstItemSymbol = m_SpawnList.GetNextItem(-1, LVNI_SELECTED)
    while FirstItemSymbol != -1:
        pSpawn = m_SpawnList.GetItemData(FirstItemSymbol)
        if pSpawn != None:
            GetSpawnInstance().ChangeSpawnAIScriptIndex(pSpawn, DWORD(atoi(m_strAIScriptIdx)))
            RefreshSpawnListItem(FirstItemSymbol, pSpawn)
        FirstItemSymbol = m_SpawnList.GetNextItem(FirstItemSymbol, LVNI_SELECTED)
    UpdateData(False)

def OnBnClickedAiscriptSceneIdxOk(self) -> None:
    UpdateData(True)
    FirstItemSymbol = m_SpawnList.GetNextItem(-1, LVNI_SELECTED)
    while FirstItemSymbol != -1:
        pSpawn = m_SpawnList.GetItemData(FirstItemSymbol)
        if pSpawn != None:
            GetSpawnInstance().ChangeSpawnAIScriptSceneIndex(pSpawn, DWORD(atoi(m_strAIScriptSceneIdx)))
            RefreshSpawnListItem(FirstItemSymbol, pSpawn)
        FirstItemSymbol = m_SpawnList.GetNextItem(FirstItemSymbol, LVNI_SELECTED)
    UpdateData(False)

def OnBnClickedExportSpawnList(self) -> None:
    if AfxMessageBox("Are you sure?", MB_YESNO) == IDNO:
        return

    dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

    CFileDialog FileDlg(False, "export files", "*.txt", OFN_HIDEREADONLY, "Export Files (*.txt)|*.txt||")
    FileDlg.m_ofn.lpstrInitialDir = "Tool\\SABER"
    if FileDlg.DoModal() == IDCANCEL:
        .SetCurrentDirectory(dirBackup)
        return

    # tool
    pFile = None
    FileTitle = FileDlg.GetPathName().GetBuffer(0)

    if .fopen_s(pFile, FileTitle.c_str(), "wb") != 0:
        DBO_TRACE(False, "file open failed. (" << FileTitle.c_str() << ")")
        .SetCurrentDirectory(dirBackup)
        return

    iNum = m_SpawnList.GetItemCount()

    CProgressWnd WndProgress(AfxGetMainWnd(), "Export")
    WndProgress.GoModal()
    WndProgress.SetRange(0, iNum)

    for i in range(0, iNum):
        for iField in range(0, ESPAWNLIST_NUM):
            str = m_SpawnList.GetItemText(i, iField)
            fprintf_s(pFile, "%s\t", str.GetBuffer(0))
        fprintf_s(pFile, "\r\n")

        cText = [None] * 64  # was RwChar[64]
        .sprintf_s(cText, 64, "%d / %d export", i, iNum)
        WndProgress.SetText(cText)
        WndProgress.StepIt()
        WndProgress.PeekAndPump()
    fclose(pFile)

    .SetCurrentDirectory(dirBackup)

    WndProgress.SetText("Done.")

def OnBnClickedExportRuleOut(self) -> None:
    if AfxMessageBox("Are you sure?", MB_YESNO) == IDNO:
        return

    dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

    CFileDialog FileDlg(False, "export files", "*.txt", OFN_HIDEREADONLY, "Export Files (*.txt)|*.txt||")
    FileDlg.m_ofn.lpstrInitialDir = "Tool\\SABER"
    if FileDlg.DoModal() == IDCANCEL:
        .SetCurrentDirectory(dirBackup)
        return

    # tool
    pFile = None
    FileTitle = FileDlg.GetPathName().GetBuffer(0)

    if .fopen_s(pFile, FileTitle.c_str(), "wb") != 0:
        DBO_TRACE(False, "file open failed. (" << FileTitle.c_str() << ")")
        .SetCurrentDirectory(dirBackup)
        return
    .SetCurrentDirectory(dirBackup)

    vOldPos = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))

    pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()
    pFields = CNtlWorldField(pFieldMgr.GetFields())

    pSC = GetSpawnInstance().GetSpawnContainer()
    The = pSC.SIN_BEGIN()

    iCnt = 0
    iNum = 0
    while The != pSC.SIN_END():
        iNum += 1
        The += 1

    CProgressWnd WndProgress(AfxGetMainWnd(), "Export")
    WndProgress.GoModal()
    WndProgress.SetRange(0, iNum)

    The = pSC.SIN_BEGIN()
    while The != pSC.SIN_END():
        pSIN = The.second
        vector<CSpawn*>.iterator TheSpawn = pSIN.BEGIN()

        iFieldIdx = The.first
        MPos = pFields[iFieldIdx].GetSPos()

        # move to new field area and update(camera, app.)
        MPos.x += dGET_WORLD_PARAM().WorldSectorSize
        MPos.z += dGET_WORLD_PARAM().WorldSectorSize
        MPos.y = (*RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))).y

        pFieldMgr.SetAnotherField(True)
        ((AfxGetApp())).m_NtlWEApplication.GetNtlPLWorldEntity().SetPortalPosition(MPos)
        CNtlWeControlUi.GetInstance().Update()
        ((AfxGetApp())).m_NtlWEApplication.OnIdle()

        # 		while(TheSpawn != pSIN->END())
        # 		{
        # 			CSpawn* pCurSpawn = (*TheSpawn);
        #
        # 			CNtlPLGlobal::m_pWHEntity	= NULL;
        # 			RwV3d vTestPos				= pCurSpawn->m_T; vTestPos.y += 512.0f;
        # 			if (GetSceneManager()->GetWorldHeight(&vTestPos, vTestPos.y, NULL))
        # 			{
        # 				if (vTestPos.y > pCurSpawn->m_T.y)
        # 				{
        # 					CString Tmp		= pCurSpawn->m_Name.c_str();
        # 					RwInt32 IdxF	= static_cast<RwInt32>(Tmp.Find('('));
        # 					RwInt32 IdxR	= static_cast<RwInt32>(Tmp.Find("레"));
        # 					RwInt32 IdxDiff	= IdxR - IdxF;
        # 					CString Level	= Tmp;
        #
        # 					Level.Delete(0, IdxF + 1);
        # 					RwInt32 CntNumber = static_cast<RwInt32>(Level.Find("레"));
        # 					Level = Level.Left(CntNumber);
        #
        # 					RwInt32 CurLvl	= static_cast<RwInt32>(atoi(Level.GetBuffer(0)));
        #
        # 					CString Tmp2	= pCurSpawn->m_Name.c_str();
        # 					RwInt32 Idx		= static_cast<RwInt32>(Tmp.Find('('));
        #
        # 					CString SpawnData[ESPAWNLIST_NUM];
        #
        # 					SpawnData[ESPAWNLIST_FIELD_NUMBER].Format("%d", iFieldIdx);
        # 					SpawnData[ESPAWNLIST_INDEX].Format("%d", pCurSpawn->m_MdlGUID);
        # 					SpawnData[ESPAWNLIST_NAME] = Tmp2.Left(Idx);
        # 					SpawnData[ESPAWNLIST_LEVEL].Format("%d", CurLvl);
        # 					SpawnData[ESPAWNLIST_POSITION].Format("%.2f, %.2f, %.2f", pCurSpawn->m_T.x, pCurSpawn->m_T.y, pCurSpawn->m_T.z);
        #
        # 					SpawnData[ESPAWNLIST_NEST_COUNT].Format("%d", pCurSpawn->GetNestMemberCnt());
        # 					SpawnData[ESPAWNLIST_COOL_TIME].Format("%d", pCurSpawn->GetSpawnMacro().m_CoolTime);
        # 					SpawnData[ESPAWNLIST_MOVE_TYPE].Format("%d", pCurSpawn->GetSpawnMacro().m_MoveType);
        # 					SpawnData[ESPAWNLIST_WANDER_RANGE].Format("%.2f", pCurSpawn->GetSpawnMacro().m_WanderRange);
        # 					SpawnData[ESPAWNLIST_MOVE_RANGE].Format("%.2f", pCurSpawn->GetSpawnMacro().m_MoveRange);
        # 					SpawnData[ESPAWNLIST_DELAY_TIME].Format("%.2f", pCurSpawn->GetSpawnMacro().m_DelayTime);
        # 					SpawnData[ESPAWNLIST_PATH_INDEX].Format("%d", pCurSpawn->GetPathIndex());
        # 					SpawnData[ESPAWNLIST_SPAWN_GROUP_INDEX].Format("%u", pCurSpawn->GetGroupIdx());
        # 					SpawnData[ESPAWNLIST_PLAY_SCRIPT_INDEX].Format("%u", pCurSpawn->GetPlayScriptIdx());
        # 					SpawnData[ESPAWNLIST_PLAY_SCRIPT_SCENE_INDEX].Format("%u", pCurSpawn->GetPlayScriptSceneIdx());
        # 					SpawnData[ESPAWNLIST_AI_SCRIPT_INDEX].Format("%u", pCurSpawn->GetAIScriptIdx());
        # 					SpawnData[ESPAWNLIST_AI_SCRIPT_SCENE_INDEX].Format("%u", pCurSpawn->GetAIScriptSceneIdx());
        #
        # 					for (RwInt32 iDataFields = 0; iDataFields < ESPAWNLIST_NUM; ++iDataFields)
        # 					{
        # 						fprintf_s(pFile, "%s\t", SpawnData[iDataFields].GetBuffer(0));
        # 					}
        # 					if (CNtlPLGlobal::m_pWHEntity)
        # 					{
        # 						fprintf_s(pFile, "%s\t", CNtlPLGlobal::m_pWHEntity->GetName());
        # 					}
        # 					fprintf_s(pFile, "\r\n");
        # 				}
        # 			}
        #
        # 			++TheSpawn;
        # 		}

        while TheSpawn != pSIN.END():
            pCurSpawn = (*TheSpawn)
            fHeight: "RwReal" = None

            if GetSceneManager().GetTerrainHeight(pCurSpawn.m_T, fHeight):
                if fHeight > pCurSpawn.m_T.y:
                    Tmp = pCurSpawn.m_Name.c_str()
                    IdxF = RwInt32(Tmp.Find('(')); RwInt32 IdxR = RwInt32(Tmp.Find("레")); RwInt32 IdxDiff = IdxR - IdxF; CString Level = Tmp; Level.Delete(0, IdxF + 1); RwInt32 CntNumber = RwInt32(Level.Find("레")); Level = Level.Left(CntNumber); RwInt32 CurLvl = RwInt32(atoi(Level.GetBuffer(0))); CString Tmp2 = pCurSpawn.m_Name.c_str(); RwInt32 Idx = RwInt32(Tmp.Find('(')); CString SpawnData[ESPAWNLIST_NUM]; SpawnData[ESPAWNLIST_FIELD_NUMBER].Format("%d", iFieldIdx); SpawnData[ESPAWNLIST_INDEX].Format("%d", pCurSpawn.m_MdlGUID); SpawnData[ESPAWNLIST_NAME] = Tmp2.Left(Idx); SpawnData[ESPAWNLIST_LEVEL].Format("%d", CurLvl); SpawnData[ESPAWNLIST_POSITION].Format("%.2f, %.2f, %.2f", pCurSpawn.m_T.x, pCurSpawn.m_T.y, pCurSpawn.m_T.z); SpawnData[ESPAWNLIST_NEST_COUNT].Format("%d", pCurSpawn.GetNestMemberCnt()); SpawnData[ESPAWNLIST_COOL_TIME].Format("%d", pCurSpawn.GetSpawnMacro().m_CoolTime); SpawnData[ESPAWNLIST_MOVE_TYPE].Format("%d", pCurSpawn.GetSpawnMacro().m_MoveType); SpawnData[ESPAWNLIST_WANDER_RANGE].Format("%.2f", pCurSpawn.GetSpawnMacro().m_WanderRange); SpawnData[ESPAWNLIST_MOVE_RANGE].Format("%.2f", pCurSpawn.GetSpawnMacro().m_MoveRange); SpawnData[ESPAWNLIST_DELAY_TIME].Format("%.2f", pCurSpawn.GetSpawnMacro().m_DelayTime); SpawnData[ESPAWNLIST_PATH_INDEX].Format("%d", pCurSpawn.GetPathIndex()); SpawnData[ESPAWNLIST_SPAWN_GROUP_INDEX].Format("%u", pCurSpawn.GetGroupIdx()); SpawnData[ESPAWNLIST_PLAY_SCRIPT_INDEX].Format("%u", pCurSpawn.GetPlayScriptIdx()); SpawnData[ESPAWNLIST_PLAY_SCRIPT_SCENE_INDEX].Format("%u", pCurSpawn.GetPlayScriptSceneIdx()); SpawnData[ESPAWNLIST_AI_SCRIPT_INDEX].Format("%u", pCurSpawn.GetAIScriptIdx()); SpawnData[ESPAWNLIST_AI_SCRIPT_SCENE_INDEX].Format("%u", pCurSpawn.GetAIScriptSceneIdx()); fprintf_s(pFile, "%.2f\t", (fHeight - pCurSpawn.m_T.y)); for (RwInt32 iDataFields = 0; iDataFields < ESPAWNLIST_NUM; iDataFields += 1) { fprintf_s(pFile, "%s\t", SpawnData[iDataFields].GetBuffer(0)); } fprintf_s(pFile, "\r\n"); } } TheSpawn += 1; } RwChar cText[64]; .sprintf_s(cText, 64, "%d / %d export", iCnt += 1, iNum); WndProgress.SetText(cText); WndProgress.StepIt(); WndProgress.PeekAndPump(); The += 1; } WndProgress.SetText("Done."); fclose(pFile); pFieldMgr.SetAnotherField(True); ((AfxGetApp())).m_NtlWEApplication.GetNtlPLWorldEntity().SetPortalPosition(vOldPos); CNtlWeControlUi.GetInstance().Update(); ((AfxGetApp())).m_NtlWEApplication.OnIdle(); }
