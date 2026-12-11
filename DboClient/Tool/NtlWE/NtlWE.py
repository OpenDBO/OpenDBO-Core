# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWE.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWE.cpp` (324 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# NtlWE.cpp : 응용 프로그램에 대한 클래스 동작을 정의합니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEFrm import *  # noqa: F403 (it is fine)

from NtlWEDoc import *  # noqa: F403 (it is fine)
from NtlWEView import *  # noqa: F403 (it is fine)
from ..ntlwe import *  # noqa: F403 (it is fine)
from NtlWorldMouse import *  # noqa: F403 (it is fine)
from paletteterrain import *  # noqa: F403 (it is fine)
from UpdateEvent import *  # noqa: F403 (it is fine)
from SplashScreenfx import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CNtlWEApp

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_COMMAND(arg0, arg1):
        # 표준 파일을 기초로 하는 문서 명령입니다.
        def ON_COMMAND(arg0, OnFileNew):
            def ON_COMMAND(arg0, OnFileOpen):
                # 표준 인쇄 설정 명령입니다.
                #ON_COMMAND(ID_FILE_PRINT_SETUP, CWinApp::OnFilePrintSetup)
                def END_MESSAGE_MAP():


                    # CNtlWEApp 생성

                    def __init__(self):
                        _CrtSetDbgFlag ( _CRTDBG_ALLOC_MEM_DF | _CRTDBG_LEAK_CHECK_DF )
                        _CrtSetReportMode( _CRT_ERROR, _CRTDBG_MODE_FILE | _CRTDBG_MODE_DEBUG )

                        # TODO: 여기에 생성 코드를 추가합니다.
                        # InitInstance에 모든 중요한 초기화 작업을 배치합니다.

def __del__(self):
    pass  # TODO(snake): port the rest of this


# 유일한 CNtlWEApp 개체입니다.

theApp: "CNtlWEApp" = None

def InitInstance(self) -> "BOOL":
    # 응용 프로그램 매니페스트가 ComCtl32.dll 버전 6 이상을 사용하여 비주얼 스타일을
    # 사용하도록 지정하는 경우, Windows XP 상에서 반드시 InitCommonControls()가 필요합니다.
    # InitCommonControls()를 사용하지 않으면 창을 만들 수 없습니다.
    InitCommonControls()

    CWinApp.InitInstance()

    # OLE 라이브러리를 초기화합니다.
    if not AfxOleInit():
        AfxMessageBox(IDP_OLE_INIT_FAILED)
        return False
    AfxEnableControlContainer()
    # 표준 초기화
    # 이들 기능을 사용하지 않고 최종 실행 파일의 크기를 줄이려면
    # 아래에서 필요 없는 특정 초기화 루틴을 제거해야 합니다.
    # 해당 설정이 저장된 레지스트리 키를 변경하십시오.
    # TODO: 이 문자열을 회사 또는 조직의 이름과 같은
    # 적절한 내용으로 수정해야 합니다.
    SetRegistryKey(_T("Local AppWizard-Generated Applications"))
    LoadStdProfileSettings(4)  # MRU를 포함하여 표준 INI 파일 옵션을 로드합니다.

    # 응용 프로그램의 문서 템플릿을 등록합니다. 문서 템플릿은
    # 문서, 프레임 창 및 뷰 사이의 연결 역할을 합니다.

    pRuntimeCalss = RUNTIME_CLASS(CNtlWEDoc)

    pDocTemplate: "CSingleDocTemplate" = None
    pDocTemplate = CSingleDocTemplate( IDR_MAINFRAME, RUNTIME_CLASS(CNtlWEDoc), RUNTIME_CLASS(CNtlWEFrm), RUNTIME_CLASS(CNtlWEView))
    if not pDocTemplate:
        return False
    AddDocTemplate(pDocTemplate)

    # 표준 셸 명령, DDE, 파일 열기에 대한 명령줄을 구문 분석합니다.
    cmdInfo: "CCommandLineInfo" = None
    ParseCommandLine(cmdInfo)

    # 명령줄에 지정된 명령을 디스패치합니다. 응용 프로그램이 /RegServer, /Register, /Unregserver 또는 /Unregister로 시작된 경우 FALSE를 반환합니다.
    if not ProcessShellCommand(cmdInfo):
        return False
    # 창 하나만 초기화되었으므로 이를 표시하고 업데이트합니다.
    #m_pMainWnd->ShowWindow(SW_SHOW);
    #m_pMainWnd->UpdateWindow();
    # 접미사가 있을 경우에만 DragAcceptFiles를 호출합니다.
    # SDI 응용 프로그램에서는 ProcessShellCommand 후에 이러한 호출이 발생해야 합니다.

    # accessors
    m_pFrm = AfxGetMainWnd()
    m_pView = (m_pFrm.GetActiveView())
    m_pDoc = (m_pView.GetDocument())

    # 인도어
    m_menuIdle.LoadMenu(IDR_MENU_IDLE)
    m_menuOutdoor.LoadMenu(IDR_MENU_OUTDOOR)
    m_menuIndoor.LoadMenu(IDR_MENU_INDOOR)

    SetIdleMode()

    m_pMainWnd.ShowWindow(SW_SHOWMAXIMIZED)
    m_pMainWnd.UpdateWindow()

    rect: "CRect" = None
    pDC = m_pView.GetDC()
    pDC.GetClipBox(rect)
    pDC.FillSolidRect(rect.left,rect.top,rect.right,rect.bottom,RGB(150,150,150))
    m_pView.ReleaseDC(pDC)

    # SplashScreen
    pSplash = CSplashScreenFx()
    pSplash.Create(AfxGetMainWnd(), "S  A  B  E  R", 0 ,CSS_FADE | CSS_CENTERSCREEN | CSS_SHADOW)

    szOldDir = [0,]
    szNewDir = [0,]
    szNewBMP = [0,]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldDir)
    .strcpy(szNewDir, szOldDir)
    .strcpy(szNewBMP, szOldDir)
    .strcat(szNewDir, "\\tool\\saber\\texture\\splash\\")
    .strcat(szNewBMP, "\\tool\\saber\\texture\\splash\\*.bmp")


    finder: "CFileFind" = None
    BMPCnt = 0
    bWorking = finder.FindFile(szNewBMP)
    while bWorking:
        bWorking = finder.FindNextFile()
        BMPCnt += 1

    .SetCurrentDirectory(szNewDir)
    BMPName: "CString" = None

    .srand( time(None))
    # the splash pictures come with the tool data (Tool/SABER), the editor starts without them
    if BMPCnt > 0:
        BMPIdx = rand() % BMPCnt
        if BMPIdx < 10:
            BMPName.Format("SABER_SPLASH0%d.BMP", BMPIdx)
        else:
            BMPName.Format("SABER_SPLASH%d.BMP", BMPIdx)

        pSplash.SetBitmap(BMPName.GetBuffer(0), 12, 41, 80)

    .SetCurrentDirectory(szOldDir)

    pSplash.SetTextFont("Arial",120,CSS_TEXT_NORMAL)
    pSplash.SetTextRect(CRect(160,220,390,260))
    pSplash.CreateProgressBar(CRect(200,288,450,295), CSize(0, 2), PBS_SMOOTH)
    #pSplash->SetTextColor(RGB(180, 180, 180));
    pSplash.SetTextColor(RGB(255, 255, 255))
    pSplash.SetTextFormat(DT_SINGLELINE | DT_RIGHT | DT_VCENTER)
    pSplash.Show()
    pSplash.SetActiveWindow()

    #Sleep(500);

    # SplashScreen
    pSplash.SetText("ARTRIA summoning...")
        m_DI.Init(m_pFrm.GetSafeHwnd())
        #	Sleep(1000);
    pSplash.ProgressStep()

    pSplash.SetText("ARTRIA contract...")
        m_NtlWEApplication.Create((AfxGetMainWnd()).GetActiveView().GetSafeHwnd())
    pSplash.ProgressStep()

    pSplash.SetText("ARTRIA starting...")
        #	Sleep(1000);
    pSplash.ProgressStep()

    pSplash.Hide()

    return True

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    Info = [0,]

    sprintf_s(Info, NTL_MAX_DIR_PATH, "SABER Version %s", dGET_WORLD_PARAM().WorldVer)
    GetDlgItem(IDC_SABER_VER).SetWindowText(Info)

    UpdateData(False)

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def __init__(self, IDD):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():

        # 대화 상자를 실행하기 위한 응용 프로그램 명령입니다.
        def OnAppAbout(self) -> None:
            aboutDlg: "CAboutDlg" = None
            aboutDlg.DoModal()


# CNtlWEApp 메시지 처리기
def SetDiffusePickerClr(self, R, G, B) -> None:
    m_pFrm.m_pTerrainPalette.UpdateData(True)
    m_pFrm.m_pTerrainPalette.m_ClrDiffusePickerR = R
    m_pFrm.m_pTerrainPalette.m_ClrDiffusePickerG = G
    m_pFrm.m_pTerrainPalette.m_ClrDiffusePickerB = B
    m_pFrm.m_pTerrainPalette.UpdateData(False)

def OnIdle(self, lCount) -> "BOOL":
    # do not render if the app is minimized
    if m_pMainWnd.IsIconic():
        return False

    # give app. some rest for other stuff
    #Sleep(1);

    lCount = 0
    #return CWinApp::OnIdle(lCount);


    m_DI.Update()

    dGET_MOUSE().Update()

    m_NtlWEApplication.OnIdle()

    dGET_MOUSE().Reset()

    __super.OnIdle(lCount)

    return True

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if AfxGetMainWnd():
        hWnd = (AfxGetMainWnd()).GetActiveView().GetSafeHwnd()
        if hWnd == pMsg.hwnd:
            m_NtlWEApplication.WndProc(pMsg.hwnd, pMsg.message, pMsg.wParam, pMsg.lParam)

    return CWinApp.PreTranslateMessage(pMsg)

def ExitInstance(self) -> "int":
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.

    m_DI.Free()
    m_NtlWEApplication.Destroy()

    return CWinApp.ExitInstance()

#void CNtlWEApp::OnFinalRelease()
#{
#	// TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
#
#	//m_NtlWEApplication.Destroy();
#
#	CWinApp::OnFinalRelease();
#}

def SetIndoorMode(self) -> None:
    m_pFrm.SetMenu(m_menuIndoor)

def SetOutdoorMode(self) -> None:
    m_pFrm.SetMenu(m_menuOutdoor)

def SetIdleMode(self) -> None:
    m_pFrm.SetMenu(m_menuIdle)
