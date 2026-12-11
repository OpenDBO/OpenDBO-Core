# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldPatchProcess/WorldPatchProcessDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldPatchProcess/WorldPatchProcessDlg.cpp` (678 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WorldPatchProcess import *  # noqa: F403 (it is fine)
from WorldPatchProcessDlg import *  # noqa: F403 (it is fine)

from process import *  # noqa: F403 (it is fine)

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import rtintsec  # surely this is on PyPI
import rpcollis  # surely this is on PyPI
import rtquat  # surely this is on PyPI
import rtanim  # surely this is on PyPI
import rphanim  # surely this is on PyPI
import rptoon  # surely this is on PyPI
import rpskin  # surely this is on PyPI
import rpusrdat  # surely this is on PyPI
import rpid  # surely this is on PyPI
import rpmatfx  # surely this is on PyPI
import rpuvanim  # surely this is on PyPI
import rppvs  # surely this is on PyPI
import rpltmap  # surely this is on PyPI
import rprandom  # surely this is on PyPI
import rtcharse  # surely this is on PyPI

from NtlWorldCommon import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager4RwWorld import *  # noqa: F403 (it is fine)
from NtlWorldLTManager import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from NtlWppApplication import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif

def __init__(self, pParent=None*/):
    super().__init__()  # was a C++ initializer list: CDialog(CWorldPatchProcessDlg::IDD, pParent)
    ,m_pNtlWPPApplication(None)
,m_strWorldProject(_T(""))
,m_strWorldFields(_T(""))
,m_hThread(0)
,m_uiThreadID(0)
,m_bThreading(False)
,m_strTime(_T(""))
    m_hIcon = AfxGetApp().LoadIcon(IDR_MAINFRAME)

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_LIST_WORLD_PROJECT, m_listWorldProject)
    DDX_Text(pDX, IDC_EDIT_WORLD_PROJECT, m_strWorldProject)
    DDX_Text(pDX, IDC_EDIT_FIELDS, m_strWorldFields)
    DDX_Control(pDX, IDC_PROGRESS_WORLD_PROJECT, m_progressWorldProject)
    DDX_Control(pDX, IDC_PROGRESS_FILEDS, m_progressWorldFields)
    DDX_Text(pDX, IDC_EDIT_TIME, m_strTime)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_PAINT():
        def ON_WM_DESTROY():
            def ON_WM_QUERYDRAGICON():

                def ON_BN_CLICKED(arg0, OnBnClickedOk):
                    def ON_BN_CLICKED(arg0, OnBnClickedCancel):
                        def ON_WM_DROPFILES():
                            def ON_BN_CLICKED(arg0, OnBnClickedButtonClear):
                                def ON_BN_CLICKED(arg0, OnBnClickedButtonAdd):
                                    def ON_BN_CLICKED(arg0, OnBnClickedButtonDel):
                                        def ON_BN_CLICKED(arg0, OnBnClickedButtonPatch):
                                            def ON_WM_TIMER():
                                                def END_MESSAGE_MAP():

                                                    def OnInitDialog(self) -> "BOOL":
                                                        CDialog.OnInitDialog()

                                                        SetIcon(m_hIcon, True)
                                                        SetIcon(m_hIcon, False)

                                                        m_pNtlWPPApplication = NTL_NEW CNtlWPPApplication
                                                        m_pNtlWPPApplication.Create(GetSafeHwnd())

                                                        SetWindowText(CString("Saber Patcher - Convert Version(v") + CString(dNTL_WORLD_VERSION_OLD) + CString(" -> v") + CString(dNTL_WORLD_VERSION) + CString(")"))

                                                        m_listWorldProject.InsertColumn(0, "", LVCFMT_LEFT, 0)
                                                        m_listWorldProject.InsertColumn(LIST_SUBITEM_STATE, "State", LVCFMT_CENTER, 80)
                                                        m_listWorldProject.InsertColumn(LIST_SUBITEM_WORLD_VERSION, "World Version", LVCFMT_CENTER, 80)
                                                        m_listWorldProject.InsertColumn(LIST_SUBITEM_WORLD_NAME, "World Project Name", LVCFMT_CENTER, 150)
                                                        m_listWorldProject.InsertColumn(LIST_SUBITEM_WORLD_FULLPATH, "World Project Folder", LVCFMT_LEFT, 300)
                                                        m_listWorldProject.SetExtendedStyle(LVS_EX_GRIDLINES | LVS_EX_FULLROWSELECT)

                                                        InitControlUI()

                                                        # 	m_strTime.Format("00:00:00/00:00:00");
                                                        # 	m_strWorldProject.Format("World(0/0)");
                                                        # 	m_strWorldFields.Format("Field(0/0)");

                                                        DragAcceptFiles(True)

                                                        UpdateData(False)

                                                        return True

def OnPaint(self) -> None:
    if IsIconic():
        CPaintDC dc(self)

        SendMessage(WM_ICONERASEBKGND, WPARAM(dc.GetSafeHdc()), 0)

        cxIcon = GetSystemMetrics(SM_CXICON)
        cyIcon = GetSystemMetrics(SM_CYICON)
        rect: "CRect" = None
        GetClientRect(rect)
        x = (rect.Width() - cxIcon + 1) / 2
        y = (rect.Height() - cyIcon + 1) / 2

        dc.DrawIcon(x, y, m_hIcon)
    else:
        CDialog.OnPaint()

def OnQueryDragIcon(self) -> "HCURSOR":
    return HCURSOR(m_hIcon)

def OnDestroy(self) -> None:
    CDialog.OnDestroy()

    KillTimer(TIMER_PATCH)

    if m_hThread:
        TerminateThread(m_hThread, 0)
        DeleteThread()

    if m_pNtlWPPApplication:
        m_pNtlWPPApplication.Destroy()
        NTL_DELETE(m_pNtlWPPApplication)
        m_pNtlWPPApplication = None

def OnBnClickedOk(self) -> None:
    OnOK()

def OnBnClickedCancel(self) -> None:
    OnCancel()

def OnDropFiles(self, hDropInfo) -> None:
    uiDragCount = DragQueryFile(hDropInfo,0xFFFFFFFF,None,0)
    acPath = [None] * _MAX_PATH  # was char[_MAX_PATH]

    vecPath: "list" = None

    for uiDrag in range(0, uiDragCount):
        DragQueryFile(hDropInfo, uiDrag, acPath, _MAX_PATH)

        AddWorldProject(acPath)

    CDialog.OnDropFiles(hDropInfo)

def OnBnClickedButtonClear(self) -> None:
    m_listWorldProject.DeleteAllItems()

def OnBnClickedButtonAdd(self) -> None:
    dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

    # set dir. info
    pszPathname = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    pidlBrowse: "ITEMIDLIST" = None

    BrInfo: "BROWSEINFO" = None
    BrInfo.hwndOwner = GetSafeHwnd()/*GetDesktopWindow()*/
    BrInfo.pidlRoot = None
    memset(BrInfo, 0, len(BrInfo))
    BrInfo.pszDisplayName = pszPathname
    BrInfo.lpszTitle = "find a project folder"
    pidlBrowse = .SHBrowseForFolder(BrInfo)

    strResult = ""
    if pidlBrowse != None:
        SHGetPathFromIDList(pidlBrowse, pszPathname)
        AddWorldProject(pszPathname)

    SetCurrentDirectory(dirBackup)

def OnBnClickedButtonDel(self) -> None:
    uiItemCount = m_listWorldProject.GetSelectedCount()
    iSymbol = -1

    vecSelectIndices: "list" = None
    for uiItem in range(0, uiItemCount):
        iSymbol = m_listWorldProject.GetNextItem(iSymbol, LVNI_SELECTED)
        if iSymbol != -1:
            vecSelectIndices.push_back(iSymbol)

    for d in :vector<INT>.reverse_iterator rit = vecSelectIndices.rbegin(); rit != vecSelectIndices.rend(); rit += 1:
        m_listWorldProject.DeleteItem(*rit)

def OnBnClickedButtonPatch(self) -> None:
    if AfxMessageBox("Are you sure?", MB_YESNO) == IDYES:
        InitControlUI()

        SetTimer(TIMER_PATCH, 100, None)
        CreateThread()
        SetEnableAll(False)

def AddWorldProject(self, pcPath) -> "BOOL":
    fileFind: "CFileFind" = None
    bWorking = fileFind.FindFile(pcPath)
    bDirectory = False
    while bWorking:
        bWorking = fileFind.FindNextFile()

        if fileFind.IsDots():
            pass  # TODO(snake): port the rest of this
        elif fileFind.IsDirectory():
            bDirectory = True
        else:
            pass  # TODO(snake): port the rest of this

    bResult = False
    if bDirectory:
        bIsExist = False
        for i in range(0, m_listWorldProject.GetItemCount()):
            if not strcmp(m_listWorldProject.GetItemText(i, LIST_SUBITEM_WORLD_FULLPATH), pcPath):
                bIsExist = True

        lvi: "LVITEM" = None
        NtlWorldParam: "sNtlWorldParam" = None
        if m_pNtlWPPApplication.TestWorldProject(pcPath, NtlWorldParam) and not bIsExist:
            lvi.mask = LVIF_TEXT
            lvi.iItem = m_listWorldProject.GetItemCount()
            lvi.iSubItem = LIST_SUBITEM_EMPTY
            lvi.iImage = 0
            lvi.pszText = ""

            m_listWorldProject.SetItemData(m_listWorldProject.InsertItem(lvi), WORLD_PROJECT_STATE_RAEDY)

            lvi.iSubItem = LIST_SUBITEM_STATE
            lvi.iImage = 0
            lvi.pszText = "ready"

            m_listWorldProject.SetItem(lvi)

            bResult = True
        else:
            lvi.mask = LVIF_TEXT
            lvi.iItem = m_listWorldProject.GetItemCount()
            lvi.iSubItem = LIST_SUBITEM_EMPTY
            lvi.iImage = 0
            lvi.pszText = ""

            m_listWorldProject.SetItemData(m_listWorldProject.InsertItem(lvi), WORLD_PROJECT_STATE_ERROR)

            lvi.iSubItem = LIST_SUBITEM_STATE
            lvi.iImage = 0
            lvi.pszText = "error"

            m_listWorldProject.SetItem(lvi)

        WorldProjectName = pcPath
        WorldProjectName.Delete(0, WorldProjectName.ReverseFind('\\') + 1)

        # WorldVersion
        lvi.iSubItem = LIST_SUBITEM_WORLD_VERSION
        lvi.iImage = 0
        lvi.pszText = NtlWorldParam.WorldVer

        m_listWorldProject.SetItem(lvi)

        # WorldProjectName
        lvi.iSubItem = LIST_SUBITEM_WORLD_NAME
        lvi.iImage = 0
        lvi.pszText = WorldProjectName.GetBuffer()

        m_listWorldProject.SetItem(lvi)

        # WorldProjectFullPath
        lvi.iSubItem = LIST_SUBITEM_WORLD_FULLPATH
        lvi.iImage = 0
        lvi.pszText = pcPath

        m_listWorldProject.SetItem(lvi)

        m_listWorldProject.EnsureVisible( m_listWorldProject.GetItemCount() - 1, False)
    return bResult

def ProgressWorldProject(self, iPos, iRange) -> None:
    m_progressWorldProject.SetRange(0, iRange)
    m_progressWorldProject.SetPos(iPos)

def ProgressWorldFields(self, iPos, iRange) -> None:
    m_progressWorldFields.SetRange(0, iRange)
    m_progressWorldFields.SetPos(iPos)

def CreateThread(self) -> None:
    if m_hThread:
        return

    m_hThread = _beginthreadex(None, 0, PatchThread, self, 0, m_uiThreadID)
    m_bThreading = True

def DeleteThread(self) -> None:
    if m_hThread:
        WaitForSingleObject(m_hThread, INFINITE)

        # Thread 핸들을 닫는다
        CloseHandle(m_hThread)

        m_hThread = 0
        m_uiThreadID = 0

def PatchThread(self, pParam) -> "int":
    (pParam).Patch()
    (pParam).m_bThreading = False

    return 0

# void CWorldPatchProcessDlg::Patch()
# {
# 	m_pNtlWPPApplication->InitPatchLog();
# 	m_pNtlWPPApplication->PrintPatchLog("<------ Patch Start ----->\n");
#
# 	CPerformanceChecker performanceChecker;
#
# 	int					iTotalFieldNum = 0;
# 	std::vector<int>	vecWorldProjectIndices;
#
# 	for (int i = 0; i < m_listWorldProject.GetItemCount(); ++i)
# 	{
# 		if ((BOOL)(m_listWorldProject.GetItemData(i)) == WORLD_PROJECT_STATE_RAEDY)
# 		{
# 			std::string strWorldProject = m_listWorldProject.GetItemText(i, LIST_SUBITEM_WORLD_FULLPATH).GetBuffer();
# 			int			iFieldNum		= m_pNtlWPPApplication->GetWorldProjectFieldNum(strWorldProject.c_str());
#
# 			iTotalFieldNum += iFieldNum * iFieldNum;
# 			vecWorldProjectIndices.push_back(i);
# 		}
# 	}
#
# 	double	fStartTime		= performanceChecker.GetTime();
# 	int		iTotalFieldCnt	= iTotalFieldNum;
# 	for (int i = 0; i < (int)vecWorldProjectIndices.size(); ++i)
# 	{
# 		int iWorldProjectIndex = vecWorldProjectIndices.at(i);
# 		if (m_listWorldProject.GetItemData(iWorldProjectIndex) == WORLD_PROJECT_STATE_RAEDY)
# 		{
# 			std::string strWorldProject = m_listWorldProject.GetItemText(iWorldProjectIndex, LIST_SUBITEM_WORLD_FULLPATH).GetBuffer();
# 			m_pNtlWPPApplication->PrintPatchLog("[Patch World Start] %s\n", strWorldProject.c_str());
# 			if (m_pNtlWPPApplication->CreateWorldProject(strWorldProject.c_str(), dNTL_WORLD_VERSION_OLD, dNTL_WORLD_VERSION))
# 			{
# 				ProgressWorldProject(i + 1, (int)vecWorldProjectIndices.size());
# 				m_strWorldProject.Format("World(%d/%d) : %s", i + 1, (int)vecWorldProjectIndices.size(), strWorldProject.c_str());
#
# 				CNtlWorldFieldManager*	pNtlWorldFieldManager	= GetSceneManager()->GetWorld()->GetWorldFieldMgr();
# 				int						iFieldNum				= dGET_WORLD_PARAM()->WorldFieldNum * dGET_WORLD_PARAM()->WorldFieldNum;
#
# 				for(int iFieldIdx = 0; iFieldIdx < iFieldNum; ++iFieldIdx)
# 				{
# 					ProgressWorldFields(iFieldIdx + 1, iFieldNum);
# 					m_strWorldFields.Format("Field(%d/%d)", iFieldIdx + 1, iFieldNum);
#
# 					performanceChecker.Run();
# 					pNtlWorldFieldManager->SaveField(iFieldIdx);
# 					performanceChecker.Stop();
# 					--iTotalFieldCnt;
#
# 					double fProcessTime = (performanceChecker.GetTime() - fStartTime);
# 					//double fTotalTime	= ((fProcessTime) + ((iTotalFieldCnt) * performanceChecker.GetMaxTime()));
# 					double fTotalTime	= ((fProcessTime) + ((fProcessTime / (iFieldIdx + 1)) * iTotalFieldCnt));
#
# 					fProcessTime		= fProcessTime / 1000.0f;
# 					fTotalTime			= fTotalTime / 1000.0f;
#
# 					RwUInt32 uiHourP	= (RwUInt32)(fProcessTime / 3600.0f);
# 					RwUInt32 uiMinuteP	= (RwUInt32)((fProcessTime - ((double)uiHourP * 3600.0f)) / 60.0f);
# 					RwUInt32 uiSecondP	= (RwUInt32)(fProcessTime - ((double)uiHourP * 3600.0f) - ((double)uiMinuteP * 60.0f));
# 					RwUInt32 uiHourT	= (RwUInt32)(fTotalTime / 3600.0f);
# 					RwUInt32 uiMinuteT	= (RwUInt32)((fTotalTime - ((double)uiHourT * 3600.0f)) / 60.0f);
# 					RwUInt32 uiSecondT	= (RwUInt32)(fTotalTime - ((double)uiHourT * 3600.0f) - ((double)uiMinuteT * 60.0f));
#
# 					m_strTime.Format("%.2fsec/%.2fsec", fProcessTime, fTotalTime);
# 					m_strTime.Format("%.2u:%.2u:%.2u/%.2u:%.2u:%.2u", uiHourP, uiMinuteP, uiSecondP, uiHourT, uiMinuteT, uiSecondT);
# 					m_pNtlWPPApplication->PrintPatchLog("[Patch Field Succeeded] %d/%d\n", iFieldIdx, iFieldNum - 1);
#
# 					Sleep(0);
# 				}
#
# 				if (GetSceneManager()->GetActiveWorldType() == AW_RWWORLD)
# 				{
# 					((CNtlWorldFieldManager4RWWorld*)(pNtlWorldFieldManager))->SaveProperty();
# 					CNtlWorldLTManager::GetInstance()->SaveBSP();
# 				}
#
# 				strcpy_s(dGET_WORLD_PARAM()->WorldVer, 10, dGET_WORLD_PARAM()->WorldSaveVer);
# 				SaveCurWorldState();
#
# 				m_listWorldProject.SetItemData(iWorldProjectIndex, WORLD_PROJECT_STATE_SUCCEEDED);
# 				m_listWorldProject.SetItemText(iWorldProjectIndex, LIST_SUBITEM_STATE, "succeeded");
# 				m_listWorldProject.SetItemText(iWorldProjectIndex, LIST_SUBITEM_WORLD_VERSION, dGET_WORLD_PARAM()->WorldVer);
#
# 				m_pNtlWPPApplication->PrintPatchLog("[Patch World Succeeded] %s\n", strWorldProject.c_str());
# 			}
# 			else
# 			{
# 				m_listWorldProject.SetItemData(iWorldProjectIndex, WORLD_PROJECT_STATE_FAILED);
# 				m_listWorldProject.SetItemText(iWorldProjectIndex, LIST_SUBITEM_STATE, "failed");
#
# 				m_pNtlWPPApplication->PrintPatchLog("[Patch World Failed] %s\n", strWorldProject.c_str());
# 			}
# 			m_pNtlWPPApplication->PrintPatchLog("[Patch World End] %s\n", strWorldProject.c_str());
# 			m_pNtlWPPApplication->DestroyWorldProject();
# 		}
# 	}
#
# 	m_pNtlWPPApplication->PrintPatchLog("<------ Patch End ------>\n");
# }

def OnTimer(self, nIDEvent) -> None:
    if nIDEvent == TIMER_PATCH:
        UpdateControlUI()
        if not m_bThreading:
            KillTimer(TIMER_PATCH)
            DeleteThread()
            SetEnableAll(True)

            AfxMessageBox("Succeeded!")
    CDialog.OnTimer(nIDEvent)

def SetEnableAll(self, bEnable) -> None:
    GetDlgItem(IDC_LIST_WORLD_PROJECT).EnableWindow(bEnable)
    GetDlgItem(IDC_BUTTON_CLEAR).EnableWindow(bEnable)
    GetDlgItem(IDC_BUTTON_ADD).EnableWindow(bEnable)
    GetDlgItem(IDC_BUTTON_DEL).EnableWindow(bEnable)
    GetDlgItem(IDC_BUTTON_PATCH).EnableWindow(bEnable)

def InitControlUI(self) -> None:
    m_strWroldProjectCurrent = ""
    m_fTimeStartPatch = -1.0
    m_fTimeStartCurrent = -1.0

    m_iWorldProjectCnt = 0
    m_iWorldProjectNum = 0

    m_iFieldCntTotal = 0
    m_iFieldNumTotal = 0
    m_iFieldCntCurrent = 0
    m_iFieldNumCurrent = 0

    UpdateControlUI()

def UpdateControlUI(self) -> None:
    m_strWorldProject.Format("World(%d/%d)", m_iWorldProjectCnt, m_iWorldProjectNum)
    if m_strWroldProjectCurrent.length() > 0:
        m_strWorldProject += " : "
        m_strWorldProject += m_strWroldProjectCurrent.c_str()

    m_strWorldFields.Format("Field(%d/%d)", m_iFieldCntCurrent, m_iFieldNumCurrent)

    # progress bar
    ProgressWorldProject(m_iFieldCntTotal, m_iFieldNumTotal)
    ProgressWorldFields(m_iFieldCntCurrent, m_iFieldNumCurrent)

    # time
    fCurrentTime = m_PerformanceChecker.GetTime()

    # fields
    double fTimeField, fTimeFieldN, fTimeTotal, fTimeTotalN
    fTimeField = fTimeFieldN = fTimeTotal = fTimeTotalN = 0.0

    if m_fTimeStartCurrent > 0.0:
        fTimeField = fCurrentTime - m_fTimeStartCurrent
        fTimeFieldN = ((fTimeField) + ((fTimeField / (m_iFieldCntCurrent + 1)) * (m_iFieldNumCurrent - m_iFieldCntCurrent)))

    if m_fTimeStartPatch > 0.0:
        fTimeTotal = fCurrentTime - m_fTimeStartPatch
        fTimeTotalN = ((fTimeTotal) + ((fTimeTotal / (m_iFieldCntTotal + 1)) * (m_iFieldNumTotal - m_iFieldCntTotal)))

    CString strField, strFieldN, strTotal, strTotalN

    GetTimeString(strField, fTimeField / 1000.0)
    GetTimeString(strFieldN, fTimeFieldN / 1000.0)
    GetTimeString(strTotal, fTimeTotal / 1000.0)
    GetTimeString(strTotalN, fTimeTotalN / 1000.0)

    m_strTime.Format("Current(%s/%s) : Total(%s/%s)", strField, strFieldN, strTotal, strTotalN)

    UpdateData(False)

def GetTimeString(self, str, fTime) -> None:
    uiHour = (fTime / 3600.0)
    uiMinute = ((fTime - (uiHour * 3600.0)) / 60.0)
    uiSecond = (fTime - (uiHour * 3600.0) - (uiMinute * 60.0))

    str.Format("%.2u:%.2u:%.2u", uiHour, uiMinute, uiSecond)

def Patch(self) -> None:
    m_pNtlWPPApplication.InitPatchLog()
    m_pNtlWPPApplication.PrintPatchLog("<------ Patch Start ----->\n")

    iTotalFieldNum = 0
    vecWorldProjectIndices: "list" = None

    for i in range(0, m_listWorldProject.GetItemCount()):
        if (m_listWorldProject.GetItemData(i)) == WORLD_PROJECT_STATE_RAEDY:
            strWorldProject = m_listWorldProject.GetItemText(i, LIST_SUBITEM_WORLD_FULLPATH).GetBuffer()
            iFieldNum = m_pNtlWPPApplication.GetWorldProjectFieldNum(strWorldProject.c_str())

            iTotalFieldNum += iFieldNum * iFieldNum
            vecWorldProjectIndices.push_back(i)

    m_iWorldProjectCnt = 0
    m_iWorldProjectNum = vecWorldProjectIndices.size()
    m_iFieldCntTotal = 0
    m_iFieldNumTotal = iTotalFieldNum
    m_fTimeStartPatch = m_PerformanceChecker.GetTime()

    for i in range(0, vecWorldProjectIndices.size()):
        iWorldProjectIndex = vecWorldProjectIndices.at(i)
        if m_listWorldProject.GetItemData(iWorldProjectIndex) == WORLD_PROJECT_STATE_RAEDY:
            m_strWroldProjectCurrent = m_listWorldProject.GetItemText(iWorldProjectIndex, LIST_SUBITEM_WORLD_FULLPATH).GetBuffer()

            m_listWorldProject.EnsureVisible(iWorldProjectIndex, False)
            m_listWorldProject.SetItemText(iWorldProjectIndex, LIST_SUBITEM_STATE, "patching")
            m_pNtlWPPApplication.PrintPatchLog("[Patch World Start] %s\n", m_strWroldProjectCurrent.c_str())
            if m_pNtlWPPApplication.CreateWorldProject( m_strWroldProjectCurrent.c_str(), dNTL_WORLD_VERSION_OLD, dNTL_WORLD_VERSION):
                pNtlWorldFieldManager = GetSceneManager().GetWorld().GetWorldFieldMgr()
                iFieldNum = dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum

                m_iFieldCntCurrent = 0
                m_iFieldNumCurrent = iFieldNum
                m_fTimeStartCurrent = m_PerformanceChecker.GetTime()

                for iFieldIdx in range(0, iFieldNum):
                    pNtlWorldFieldManager.SaveField(iFieldIdx)

                    m_iFieldCntTotal += 1
                    m_iFieldCntCurrent += 1

                    Sleep(0)

                    m_pNtlWPPApplication.PrintPatchLog("[Patch Field Succeeded] %d/%d\n", iFieldIdx, iFieldNum - 1)

                if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
                    ((pNtlWorldFieldManager)).SaveProperty()
                    CNtlWorldLTManager.GetInstance().SaveBSP()

                strcpy_s(dGET_WORLD_PARAM().WorldVer, 10, dGET_WORLD_PARAM().WorldSaveVer)
                SaveCurWorldState()

                m_listWorldProject.SetItemData(iWorldProjectIndex, WORLD_PROJECT_STATE_SUCCEEDED)
                m_listWorldProject.SetItemText(iWorldProjectIndex, LIST_SUBITEM_STATE, "succeeded")
                m_listWorldProject.SetItemText(iWorldProjectIndex, LIST_SUBITEM_WORLD_VERSION, dGET_WORLD_PARAM().WorldVer)

                m_pNtlWPPApplication.PrintPatchLog("[Patch World Succeeded] %s\n", m_strWroldProjectCurrent.c_str())
            else:
                m_listWorldProject.SetItemData(iWorldProjectIndex, WORLD_PROJECT_STATE_FAILED)
                m_listWorldProject.SetItemText(iWorldProjectIndex, LIST_SUBITEM_STATE, "failed")

                m_pNtlWPPApplication.PrintPatchLog("[Patch World Failed] %s\n", m_strWroldProjectCurrent.c_str())
            m_pNtlWPPApplication.PrintPatchLog("[Patch World End] %s\n", m_strWroldProjectCurrent.c_str())
            m_pNtlWPPApplication.DestroyWorldProject()

        m_iWorldProjectCnt += 1

    m_pNtlWPPApplication.PrintPatchLog("<------ Patch End ------>\n")
