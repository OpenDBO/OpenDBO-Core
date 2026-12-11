# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/WorldEditor.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/WorldEditor.cpp` (682 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# WorldEditor.cpp : 응용 프로그램에 대한 클래스 동작을 정의합니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)

from CInstanceView import *  # noqa: F403 (it is fine)
from UserMsg import *  # noqa: F403 (it is fine)

from WorldEditorDoc import *  # noqa: F403 (it is fine)
from WorldEditorView import *  # noqa: F403 (it is fine)

from CEditorApplication import *  # noqa: F403 (it is fine)
from CSceneManager import *  # noqa: F403 (it is fine)
from CWorldSectorEntity import *  # noqa: F403 (it is fine)

from Resource import *  # noqa: F403 (it is fine)

from CAtomicEntity import *  # noqa: F403 (it is fine)
from WorldEditor import *  # noqa: F403 (it is fine)
from ..worldeditor import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
##define new DEBUG_NEW
# #endif


# CWorldEditorApp

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_COMMAND(arg0, arg1):
        # 표준 파일을 기초로 하는 문서 명령입니다.
        # 표준 인쇄 설정 명령입니다.
        def ON_COMMAND(arg0, OnFilePrintSetup):
            def ON_COMMAND(arg0, OnFileNew):
                def ON_COMMAND(arg0, OnFileOpen):
                    def ON_COMMAND(arg0, OnFileSave):
                        def ON_COMMAND(arg0, OnFileSaveAs):
                            def ON_COMMAND(arg0, arg1):
                                def ON_COMMAND(arg0, arg1):
                                    def ON_COMMAND(arg0, arg1):
                                        def ON_COMMAND(arg0, arg1):
                                            def ON_COMMAND(arg0, arg1):
                                                def ON_COMMAND(arg0, arg1):
                                                    def ON_COMMAND(arg0, arg1):
                                                        def ON_COMMAND(arg0, arg1):
                                                            def ON_COMMAND(arg0, arg1):
                                                                def ON_COMMAND(arg0, arg1):
                                                                    def ON_COMMAND(arg0, arg1):
                                                                        def ON_COMMAND(arg0, arg1):
                                                                            def END_MESSAGE_MAP():


                                                                                # CWorldEditorApp 생성

                                                                                def __init__(self):
                                                                                    super().__init__()  # was a C++ initializer list: m_pDocName(NULL)
                                                                                    CEditorApplication.CreateInstance()

                                                                                    m_pDocName = NTL_NEW( CFixedString )
                                                                                    m_pDocName.Assign( _T( "default" ) )

                                                                                    szFilePath = [None] * 256  # was RwChar[256]
                                                                                    GetCurrentDirectory( 256, szFilePath )
                                                                                    CFixedString FilePath( szFilePath )
                                                                                    CEditorApplication.SetAppPath( FilePath )

                                                                                    FilePath.Append( _T( "\\world\\structure" ) )
                                                                                    CEditorApplication.SetFilePath( FilePath )
                                                                                    CSceneManager.SetFilePath( FilePath )
                                                                                    CWorldSectorEntity.SetFilePath( FilePath )


def __del__(self):
    CEditorApplication.DestroyInstance()

    NTL_DELETE( m_pDocName )
    m_pDocName = None


# 유일한 CWorldEditorApp 개체입니다.

theApp: "CWorldEditorApp" = None

# CWorldEditorApp 초기화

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
    SetRegistryKey(RWSTRING("로컬 응용 프로그램 마법사에서 생성된 응용 프로그램"))
    LoadStdProfileSettings(4)  # MRU를 포함하여 표준 INI 파일 옵션을 로드합니다.
    # 응용 프로그램의 문서 템플릿을 등록합니다. 문서 템플릿은
    # 문서, 프레임 창 및 뷰 사이의 연결 역할을 합니다.
    pDocTemplate: "CSingleDocTemplate" = None
    pDocTemplate = CSingleDocTemplate( IDR_MAINFRAME, RUNTIME_CLASS(CWorldEditorDoc), RUNTIME_CLASS(CMainFrame), RUNTIME_CLASS(CWorldEditorView))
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
    m_pMainWnd.ShowWindow(SW_SHOW)
    m_pMainWnd.UpdateWindow()
    # 접미사가 있을 경우에만 DragAcceptFiles를 호출합니다.
    # SDI 응용 프로그램에서는 ProcessShellCommand 후에 이러한 호출이 발생해야 합니다.

    hWnd = (AfxGetMainWnd()).GetActiveView().GetSafeHwnd()
    g_pEngineApp.Create( hWnd, False )

    .SendMessage(m_pAseetObjectView.GetSafeHwnd(), WM_USER_INIT_CUSTOM_WINDOW, 0, 0)

    CInstanceView.GetInstance().GetInstanceDialog().GetTreeCtrl().InitializeData()

    return True



# 응용 프로그램 정보에 사용되는 CAboutDlg 대화 상자입니다.

class CAboutDlg(CDialog):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # 대화 상자 데이터
    class AnonymousEnum922(IntEnum):
        IDD = IDD_ABOUTBOX

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원

    # 구현
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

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


def OnIdle(self, nCount) -> "BOOL":
    bMore = CWinApp.OnIdle( nCount )

    g_pEngineApp.OnIdle()

    return True

def ExitInstance(self) -> "int":
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.

    g_pEngineApp.Destroy()

    return CWinApp.ExitInstance()

def OnFileOpen(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.

    CFileDialog OpenFileDialog( True, _T( "prj" ), None, OFN_HIDEREADONLY | OFN_OVERWRITEPROMPT, _T( "Project Files (*.prj)|*.prj|All Files (*.*)|*.*||" ), None )

    if OpenFileDialog.DoModal() == IDCANCEL:
        return

    if g_pEngineApp.OnFileLoad( OpenFileDialog.GetPathName().GetBuffer() ) == False:
        AfxMessageBox( _T( "The project could not be read." ), MB_OK | MB_ICONWARNING )
        g_pEngineApp.OnFileNew()
        return

    m_pDocName.Assign( OpenFileDialog.GetFileTitle().GetBuffer() )

    return


def OnFileSave(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.

    if m_pDocName.IsEquivalent( _T( "default" ) ) != False:
        OnFileSaveAs()
    else:
        g_pEngineApp.OnFileSave( RwChar(m_pDocName.GetBuffer()) )

        m_pDocName.Assign( m_pDocName.GetBuffer() )

    pFrame = CMainFrame(CMainFrame.GetActiveWnd())
    pFrame.SetWindowText( m_pDocName.GetBuffer() )

    return


def OnFileSaveAs(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.

    CFileDialog OpenFileDialog( False, _T( "prj" ), None, OFN_HIDEREADONLY | OFN_OVERWRITEPROMPT, _T( "Project Files (*.prj)|*.prj|All Files (*.*)|*.*||" ), None )

    if OpenFileDialog.DoModal() == IDCANCEL:
        return

    g_pEngineApp.OnFileSave( OpenFileDialog.GetFileTitle().GetBuffer() )

    m_pDocName.Assign( OpenFileDialog.GetFileTitle().GetBuffer() )

    pFrame = CMainFrame(CMainFrame.GetActiveWnd())
    pFrame.SetWindowText( m_pDocName.GetBuffer() )

    return


def OnFileNew(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.

    bFirst = True

    if bFirst == True:
        CWinApp.OnFileNew()

        bFirst = False
    else:
        g_pEngineApp.OnFileNew()

        m_pDocName.Assign( _T( "default" ) )

    pFrame = CMainFrame(CMainFrame.GetActiveWnd())
    pFrame.SetWindowText( m_pDocName.GetBuffer() )

    return


def OnModeObjectMove(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.

    g_pEngineApp.SetEditMode( E_EDIT_MODE_OBJECT_MOVE_XZ )

    pFrame = CMainFrame(CMainFrame.GetActiveWnd())

    # Menu

    pMenu = pFrame.GetMenu()

    Info: "MENUITEMINFO" = None

    pMenu = pMenu.GetSubMenu( 3 )

    Info.cbSize = len( MENUITEMINFO )
    Info.fMask = MIIM_STATE

    pMenu.GetMenuItemInfo( ID_MODE_OBJECT_MOVE, Info, False )
    Info.fState = MFS_CHECKED
    pMenu.SetMenuItemInfo( ID_MODE_OBJECT_MOVE, Info, False )

    pMenu.GetMenuItemInfo( ID_MODE_OBJECT_ROTATE, Info, False )
    Info.fState = MFS_UNCHECKED
    pMenu.SetMenuItemInfo( ID_MODE_OBJECT_ROTATE, Info, False )

    pMenu.GetMenuItemInfo( ID_MODE_OBJECT_SCALE, Info, False )
    Info.fState = MFS_UNCHECKED
    pMenu.SetMenuItemInfo( ID_MODE_OBJECT_SCALE, Info, False )

    return


def OnModeObjectRotate(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.

    g_pEngineApp.SetEditMode( E_EDIT_MODE_OBJECT_ROTATE_Y )

    pFrame = CMainFrame(CMainFrame.GetActiveWnd())

    # Menu

    pMenu = pFrame.GetMenu()

    Info: "MENUITEMINFO" = None

    pMenu = pMenu.GetSubMenu( 3 )

    Info.cbSize = len( MENUITEMINFO )
    Info.fMask = MIIM_STATE

    pMenu.GetMenuItemInfo( ID_MODE_OBJECT_MOVE, Info, False )
    Info.fState = MFS_UNCHECKED
    pMenu.SetMenuItemInfo( ID_MODE_OBJECT_MOVE, Info, False )

    pMenu.GetMenuItemInfo( ID_MODE_OBJECT_ROTATE, Info, False )
    Info.fState = MFS_CHECKED
    pMenu.SetMenuItemInfo( ID_MODE_OBJECT_ROTATE, Info, False )

    pMenu.GetMenuItemInfo( ID_MODE_OBJECT_SCALE, Info, False )
    Info.fState = MFS_UNCHECKED
    pMenu.SetMenuItemInfo( ID_MODE_OBJECT_SCALE, Info, False )

    return


def OnModeObjectScale(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.

    g_pEngineApp.SetEditMode( E_EDIT_MODE_OBJECT_SCALE_Y )

    pFrame = CMainFrame(CMainFrame.GetActiveWnd())

    # Menu

    pMenu = pFrame.GetMenu()

    Info: "MENUITEMINFO" = None

    pMenu = pMenu.GetSubMenu( 3 )

    Info.cbSize = len( MENUITEMINFO )
    Info.fMask = MIIM_STATE

    pMenu.GetMenuItemInfo( ID_MODE_OBJECT_MOVE, Info, False )
    Info.fState = MFS_UNCHECKED
    pMenu.SetMenuItemInfo( ID_MODE_OBJECT_MOVE, Info, False )

    pMenu.GetMenuItemInfo( ID_MODE_OBJECT_ROTATE, Info, False )
    Info.fState = MFS_UNCHECKED
    pMenu.SetMenuItemInfo( ID_MODE_OBJECT_ROTATE, Info, False )

    pMenu.GetMenuItemInfo( ID_MODE_OBJECT_SCALE, Info, False )
    Info.fState = MFS_CHECKED
    pMenu.SetMenuItemInfo( ID_MODE_OBJECT_SCALE, Info, False )

    return


def OnModeCameraViewFree(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.

    g_pEngineApp.SetCameraMovementMode( E_CAMERA_MOVEMENT_MODE_FREE )

    pFrame = CMainFrame(CMainFrame.GetActiveWnd())
    pMenu = pFrame.GetMenu()

    Info: "MENUITEMINFO" = None

    pMenu = pMenu.GetSubMenu( 3 )

    Info.cbSize = len( MENUITEMINFO )
    Info.fMask = MIIM_STATE

    pMenu.GetMenuItemInfo( ID_MODE_CAMERA_VIEW_FREE, Info, False )
    Info.fState = MFS_CHECKED
    pMenu.SetMenuItemInfo( ID_MODE_CAMERA_VIEW_FREE, Info, False )

    pMenu.GetMenuItemInfo( ID_MODE_CAMERA_VIEW_TOP, Info, False )
    Info.fState = MFS_UNCHECKED
    pMenu.SetMenuItemInfo( ID_MODE_CAMERA_VIEW_TOP, Info, False )

    return


def OnModeCameraViewTop(self) -> None:
    g_pEngineApp.SetCameraMovementMode( E_CAMERA_MOVEMENT_MODE_TOP )

    pFrame = CMainFrame(CMainFrame.GetActiveWnd())

    # Menu

    pMenu = pFrame.GetMenu()

    Info: "MENUITEMINFO" = None

    pMenu = pMenu.GetSubMenu( 3 )

    Info.cbSize = len( MENUITEMINFO )
    Info.fMask = MIIM_STATE

    pMenu.GetMenuItemInfo( ID_MODE_CAMERA_VIEW_FREE, Info, False )
    Info.fState = MFS_UNCHECKED
    pMenu.SetMenuItemInfo( ID_MODE_CAMERA_VIEW_FREE, Info, False )

    pMenu.GetMenuItemInfo( ID_MODE_CAMERA_VIEW_TOP, Info, False )
    Info.fState = MFS_CHECKED
    pMenu.SetMenuItemInfo( ID_MODE_CAMERA_VIEW_TOP, Info, False )

    return

def OnViewPropertydialogbar(self) -> None:
    pFrame = CMainFrame(CMainFrame.GetActiveWnd())
    pMenu = pFrame.GetMenu()
    Info: "MENUITEMINFO" = None

    pMenu = pMenu.GetSubMenu( 2 )

    Info.cbSize = len( MENUITEMINFO )
    Info.fMask = MIIM_STATE

    pMenu.GetMenuItemInfo( ID_VIEW_PROPERTYDIALOGBAR, Info, False )

    if Info.fState == MFS_UNCHECKED:
        Info.fState = MFS_CHECKED

        pFrame.ShowPropertyDialogBarWindow( True )
    else:
        Info.fState = MFS_UNCHECKED

        pFrame.ShowPropertyDialogBarWindow( False )

    pMenu.SetMenuItemInfo( ID_VIEW_PROPERTYDIALOGBAR, Info, False )


def OnViewSolidForObject(self) -> None:
    pFrame = CMainFrame(CMainFrame.GetActiveWnd())
    pMenu = pFrame.GetMenu()
    Info: "MENUITEMINFO" = None

    pMenu = pMenu.GetSubMenu( 2 )

    Info.cbSize = len( MENUITEMINFO )
    Info.fMask = MIIM_STATE

    pMenu.GetMenuItemInfo( ID_VIEW_SOLID_FOR_OBJECT, Info, False )

    if Info.fState == MFS_UNCHECKED:
        Info.fState = MFS_CHECKED

        CAtomicEntity.SetRenderSolidForObject( True )
        CAtomicEntity.SetRenderSolidForSelectedObject( True )
    else:
        Info.fState = MFS_UNCHECKED

        CAtomicEntity.SetRenderSolidForObject( False )
        CAtomicEntity.SetRenderSolidForSelectedObject( False )

    pMenu.SetMenuItemInfo( ID_VIEW_SOLID_FOR_OBJECT, Info, False )

def OnViewSolidForTerrain(self) -> None:
    pFrame = CMainFrame(CMainFrame.GetActiveWnd())
    pMenu = pFrame.GetMenu()
    Info: "MENUITEMINFO" = None

    pMenu = pMenu.GetSubMenu( 2 )

    Info.cbSize = len( MENUITEMINFO )
    Info.fMask = MIIM_STATE

    pMenu.GetMenuItemInfo( ID_VIEW_SOLID_FOR_TERRAIN, Info, False )

    if Info.fState == MFS_UNCHECKED:
        Info.fState = MFS_CHECKED

        CAtomicEntity.SetRenderSolidForTerrain( True )
        CAtomicEntity.SetRenderSolidForSelectedTerrain( True )
    else:
        Info.fState = MFS_UNCHECKED

        CAtomicEntity.SetRenderSolidForTerrain( False )
        CAtomicEntity.SetRenderSolidForSelectedTerrain( False )

    pMenu.SetMenuItemInfo( ID_VIEW_SOLID_FOR_TERRAIN, Info, False )


def OnViewWireframeForObject(self) -> None:
    pFrame = CMainFrame(CMainFrame.GetActiveWnd())
    pMenu = pFrame.GetMenu()
    Info: "MENUITEMINFO" = None

    pMenu = pMenu.GetSubMenu( 2 )

    Info.cbSize = len( MENUITEMINFO )
    Info.fMask = MIIM_STATE

    pMenu.GetMenuItemInfo( ID_VIEW_WIREFRAME_FOR_OBJECT, Info, False )

    if Info.fState == MFS_UNCHECKED:
        Info.fState = MFS_CHECKED

        CAtomicEntity.SetRenderWireFrameForObject( True )
        CAtomicEntity.SetRenderWireFrameForSelectedObject( True )
    else:
        Info.fState = MFS_UNCHECKED

        CAtomicEntity.SetRenderWireFrameForObject( False )
        CAtomicEntity.SetRenderWireFrameForSelectedObject( False )

    pMenu.SetMenuItemInfo( ID_VIEW_WIREFRAME_FOR_OBJECT, Info, False )


def OnViewWireframeForTerrain(self) -> None:
    pFrame = CMainFrame(CMainFrame.GetActiveWnd())
    pMenu = pFrame.GetMenu()
    Info: "MENUITEMINFO" = None

    pMenu = pMenu.GetSubMenu( 2 )

    Info.cbSize = len( MENUITEMINFO )
    Info.fMask = MIIM_STATE

    pMenu.GetMenuItemInfo( ID_VIEW_WIREFRAME_FOR_TERRAIN, Info, False )

    if Info.fState == MFS_UNCHECKED:
        Info.fState = MFS_CHECKED

        CAtomicEntity.SetRenderWireFrameForTerrain( True )
        CAtomicEntity.SetRenderWireFrameForSelectedTerrain( True )
    else:
        Info.fState = MFS_UNCHECKED

        CAtomicEntity.SetRenderWireFrameForTerrain( False )
        CAtomicEntity.SetRenderWireFrameForSelectedTerrain( False )

    pMenu.SetMenuItemInfo( ID_VIEW_WIREFRAME_FOR_TERRAIN, Info, False )

def OnViewBoundingForObject(self) -> None:
    pFrame = CMainFrame(CMainFrame.GetActiveWnd())
    pMenu = pFrame.GetMenu()
    Info: "MENUITEMINFO" = None

    pMenu = pMenu.GetSubMenu( 2 )

    Info.cbSize = len( MENUITEMINFO )
    Info.fMask = MIIM_STATE

    pMenu.GetMenuItemInfo( ID_VIEW_BOUNDING_FOR_OBJECT, Info, False )

    if Info.fState == MFS_UNCHECKED:
        Info.fState = MFS_CHECKED

        CAtomicEntity.SetRenderBoundingForObject( True )
        CAtomicEntity.SetRenderBoundingForSelectedObject( True )
    else:
        Info.fState = MFS_UNCHECKED

        CAtomicEntity.SetRenderBoundingForObject( False )
        CAtomicEntity.SetRenderBoundingForSelectedObject( True )

    pMenu.SetMenuItemInfo( ID_VIEW_BOUNDING_FOR_OBJECT, Info, False )


def OnViewBoundingForTerrain(self) -> None:
    pFrame = CMainFrame(CMainFrame.GetActiveWnd())
    pMenu = pFrame.GetMenu()
    Info: "MENUITEMINFO" = None

    pMenu = pMenu.GetSubMenu( 2 )

    Info.cbSize = len( MENUITEMINFO )
    Info.fMask = MIIM_STATE

    pMenu.GetMenuItemInfo( ID_VIEW_BOUNDING_FOR_TERRAIN, Info, False )

    if Info.fState == MFS_UNCHECKED:
        Info.fState = MFS_CHECKED

        CAtomicEntity.SetRenderBoundingForTerrain( True )
        CAtomicEntity.SetRenderBoundingForSelectedTerrain( True )
    else:
        Info.fState = MFS_UNCHECKED

        CAtomicEntity.SetRenderBoundingForTerrain( False )
        CAtomicEntity.SetRenderBoundingForSelectedTerrain( False )

    pMenu.SetMenuItemInfo( ID_VIEW_BOUNDING_FOR_TERRAIN, Info, False )
