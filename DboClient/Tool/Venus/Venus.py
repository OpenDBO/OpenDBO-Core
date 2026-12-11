# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/Venus.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/Venus.cpp` (185 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Venus.cpp : 응용 프로그램에 대한 클래스 동작을 정의합니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from VenusFrame import *  # noqa: F403 (it is fine)

from VenusDoc import *  # noqa: F403 (it is fine)
from VenusView import *  # noqa: F403 (it is fine)

from VenusAPI import *  # noqa: F403 (it is fine)

from StatusBarDialog import *  # noqa: F403 (it is fine)
from LightDialog import *  # noqa: F403 (it is fine)
from OptionDialog import *  # noqa: F403 (it is fine)

from EventLayer import *  # noqa: F403 (it is fine)

from NtlEventQueue import *  # noqa: F403 (it is fine)
from NtlPLEntityFreeList import *  # noqa: F403 (it is fine)
from NtlEffectSystemFreeList import *  # noqa: F403 (it is fine)

from ..venuspropertycontainer import *  # noqa: F403 (it is fine)
from ..venusvisualmanager import *  # noqa: F403 (it is fine)

from VenusPlayerEventManager import *  # noqa: F403 (it is fine)

from VenusFramework.H import *  # noqa: F403 (it is fine)

from ..venusconfig import *  # noqa: F403 (it is fine)

from MeshLayer import *  # noqa: F403 (it is fine)
from TextureLayer import *  # noqa: F403 (it is fine)

from Splash import *  # noqa: F403 (it is fine)


# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CVenusApp

def BEGIN_MESSAGE_MAP(arg0, arg1):
    # 표준 파일을 기초로 하는 문서 명령입니다.
    def ON_COMMAND(arg0, OnFileNew):
        def ON_COMMAND(arg0, OnFileOpen):
            # 표준 인쇄 설정 명령입니다.
            def ON_COMMAND(arg0, OnFilePrintSetup):
                def END_MESSAGE_MAP():


                    # CVenusApp 생성

                    def __init__(self):
                        # TODO: 여기에 생성 코드를 추가합니다.
                        # InitInstance에 모든 중요한 초기화 작업을 배치합니다.
                        m_bInitialize = False


# 유일한 CVenusApp 개체입니다.

theApp: "CVenusApp" = None

# CVenusApp 초기화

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
    pDocTemplate: "CSingleDocTemplate" = None
    pDocTemplate = CSingleDocTemplate( IDR_MAINFRAME, RUNTIME_CLASS(CVenusDoc), RUNTIME_CLASS(CVenusFrame), RUNTIME_CLASS(CVenusView))
    if not pDocTemplate:
        return False
    AddDocTemplate(pDocTemplate)
    # 표준 셸 명령, DDE, 파일 열기에 대한 명령줄을 구문 분석합니다.
    cmdInfo: "CCommandLineInfo" = None
    ParseCommandLine(cmdInfo)

    # splash window
    CSplashWnd.EnableSplashScreen(cmdInfo.m_bShowSplash)

    # 명령줄에 지정된 명령을 디스패치합니다. 응용 프로그램이 /RegServer, /Register, /Unregserver 또는 /Unregister로 시작된 경우 FALSE를 반환합니다.
    if not ProcessShellCommand(cmdInfo):
        return False
    # 창 하나만 초기화되었으므로 이를 표시하고 업데이트합니다.
    m_pMainWnd.ShowWindow(SW_SHOWMAXIMIZED)
    m_pMainWnd.UpdateWindow()
    # 접미사가 있을 경우에만 DragAcceptFiles를 호출합니다.
    # SDI 응용 프로그램에서는 ProcessShellCommand 후에 이러한 호출이 발생해야 합니다.

    strMainPath = [None] * MAX_PATH  # was RwChar[MAX_PATH]
    GetCurrentDirectory(MAX_PATH, strMainPath)
    CVenusConfig.GetInstance().m_strMainPath = strMainPath
    CVenusConfig.GetInstance().Load()

    CStatusBarDialog.GetInstance().BuildData()
    CLightDialog.GetInstance().BuildData()
    COptionDialog.GetInstance().BuildGridWidth()
    COptionDialog.GetInstance().BuildGridCount()

    pEventLayer = gGetEditLayer(EDIT_LAYER_EVENT)
    pEventLayer.BuildData()

    # the editor has nothing to show without its engine (it reports why)
    if not CVenusFramework.GetInstance().Create(gMainView().GetSafeHwnd(), False):
        return False

    #CreateVenus();

    m_bInitialize = True

    CSplashWnd.DestroySplashWnd()

    if CVenusConfig.GetInstance().m_bShowUpdateNews:
        CVenusConfig.GetInstance().ShowUpdateNews()

    return True

def DeleteVenus(self) -> None:
    CVenusPlayerEventManager.GetInstance().Delete()

    CVenusVisualManager.GetInstance().Destroy()

    CNtlEffectSystemFreeList.Destroy()

    CVenusPropertyContainer.GetInstance().Destroy()

    # Close the event system
    RWS.CEventHandler.UnRegisterStreamChunkHandlers()
    RWS.CEventHandler.Close ()

    CNtlEventQueue.GetInstance().Destroy()

def OnIdle(self, lCount) -> "BOOL":
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    if m_pMainWnd.IsIconic():
        return False

    if m_bInitialize:
        CVenusFramework.GetInstance().OnIdle()

    __super.OnIdle(lCount)
    return True
    #	return CWinApp::OnIdle(lCount);
