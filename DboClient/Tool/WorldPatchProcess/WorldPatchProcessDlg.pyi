# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldPatchProcess/WorldPatchProcessDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldPatchProcess/WorldPatchProcessDlg.h` (146 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from afxcmn import *  # noqa: F403 (it is fine)

from PerformanceChecker import *  # noqa: F403 (it is fine)

TIMER_PATCH = (7)
WORLD_PROJECT_STATE_ERROR = (0)
WORLD_PROJECT_STATE_RAEDY = (1)
WORLD_PROJECT_STATE_FAILED = (2)
WORLD_PROJECT_STATE_SUCCEEDED = (3)

LIST_SUBITEM_EMPTY = (0) // 사용하지 않는다
LIST_SUBITEM_STATE = (1) // 1부터 시작해야 한다.
LIST_SUBITEM_WORLD_VERSION = (2)
LIST_SUBITEM_WORLD_NAME = (3)
LIST_SUBITEM_WORLD_FULLPATH = (4)

CNtlWPPApplication = object  # forward declaration (python: "what is a forward declaration")

class CWorldPatchProcessDlg(CDialog):
    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...

    class AnonymousEnum3972(IntEnum):
        IDD = IDD_WORLDPATCHPROCESS_DIALOG

    # public:  (we are all consenting adults here)
    def ProgressWorldProject(self, iPos, iRange) -> None: ...
    def ProgressWorldFields(self, iPos, iRange) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...

    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnDestroy(self) -> "afx_msg void": ...
    def OnQueryDragIcon(self) -> "afx_msg HCURSOR": ...

    def OnBnClickedOk(self) -> "afx_msg void": ...
    def OnBnClickedCancel(self) -> "afx_msg void": ...
    def OnDropFiles(self, hDropInfo) -> "afx_msg void": ...

    def OnBnClickedButtonClear(self) -> "afx_msg void": ...
    def OnBnClickedButtonAdd(self) -> "afx_msg void": ...
    def OnBnClickedButtonDel(self) -> "afx_msg void": ...
    def OnBnClickedButtonPatch(self) -> "afx_msg void": ...

    def OnTimer(self, nIDEvent) -> "afx_msg void": ...

    def DECLARE_MESSAGE_MAP(self):

        def CreateThread(self) -> None: ...
    def DeleteThread(self) -> None: ...

    def InitControlUI(self) -> None: ...
    def UpdateControlUI(self) -> None: ...

    def GetTimeString(self, str, fTime) -> None: ...

    def SetEnableAll(self, bEnable) -> None: ...

    def AddWorldProject(self, pcPath) -> "BOOL": ...

    def Patch(self) -> None: ...

    def PatchThread(self, pParam) -> "int __stdcall": ...

    # protected:  (we are all consenting adults here)
    self.m_hThread: "HANDLE" = None
    self.m_uiThreadID: "int" = None
    self.m_bThreading: "BOOL" = None

    self.m_hIcon: "HICON" = None

    self.m_listWorldProject: "CListCtrl" = None

    self.m_strWorldProject: "CString" = None
    self.m_strWorldFields: "CString" = None
    self.m_strTime: "CString" = None
    self.m_progressWorldProject: "CProgressCtrl" = None
    self.m_progressWorldFields: "CProgressCtrl" = None

    self.m_PerformanceChecker: "CPerformanceChecker" = None

    self.m_pNtlWPPApplication: "CNtlWPPApplication" = None

    # Update Control Data
    self.m_strWroldProjectCurrent: "str" = None

    self.m_fTimeStartPatch: "double" = None
    self.m_fTimeStartCurrent: "double" = None

    self.m_iWorldProjectCnt: "int" = None
    self.m_iWorldProjectNum: "int" = None

    self.m_iFieldCntTotal: "int" = None
    self.m_iFieldNumTotal: "int" = None
    self.m_iFieldCntCurrent: "int" = None
    self.m_iFieldNumCurrent: "int" = None

# STDMETHODIMP CWorldPatchProcessDlg::ListCtrlDrop(LPDATAOBJECT pDataObject, DWORD dwKeyState, POINTL pt, LPDWORD pdwEffect)
# {
# 	AFX_MANAGE_STATE(AfxGetStaticModuleState());  // init MFC
#
# 	COleDataObject dataobj;
# 	TCHAR          szItem[MAX_PATH];
# 	UINT           uNumFiles;
# 	HGLOBAL        hglobal;
# 	HDROP          hdrop;
# 	dataobj.Attach(pDataObject, FALSE);
#
# 	// Read the list of items from the data object.  They're stored in HDROP
# 	// form, so just get the HDROP handle and then use the drag 'n' drop APIs
# 	// on it.
# 	hglobal = dataobj.GetGlobalData(CF_HDROP);
# 	if (NULL != hglobal)
# 	{
# 		hdrop = (HDROP)GlobalLock(hglobal);
# 		uNumFiles = DragQueryFile(hdrop, 0xFFFFFFFF, NULL, 0); //넘어온 파일갯수
# 		for (UINT uFile = 0; uFile < uNumFiles; ++uFile)
# 		{
# 			DragQueryFile(hdrop, uFile, szItem, MAX_PATH); // 넘어온 파일명 추출
# 		}
# 		GlobalUnlock (hglobal);
#
# 	}
# 	dataobj.Detach();
# 	/*FORMATETC fmtetc = { CF_HDROP, 0, DVASPECT_CONTENT, -1, TYMED_HGLOBAL };
# 	STGMEDIUM stgMedium;
#
#
# 	HRESULT hr=pDataObject->GetData(&fmtetc , &stgMedium);
#
# 	if( FAILED(hr) )
# 	return hr;
#
#
# 	char szFileName[MAX_PATH] = {0,};
# 	DragQueryFile( (HDROP)stgMedium.hGlobal, 0, szFileName, sizeof(szFileName));
# 	*/
# 	return S_OK;
# }
