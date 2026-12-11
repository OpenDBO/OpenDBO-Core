# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFramework/NtlApplication.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlFramework/NtlApplication.cpp` (1317 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlframework import *  # noqa: F403 (it is fine)
from NtlApplication import *  # noqa: F403 (it is fine)
from memoryhandler import *  # noqa: F403 (it is fine)
from NtlTimer import *  # noqa: F403 (it is fine)
##include "NtlCoreUtil.h"
from NtlCoreApi import *  # noqa: F403 (it is fine)
from NtlDeviceRestoreHandler import *  # noqa: F403 (it is fine)
from NtlLoadingController import *  # noqa: F403 (it is fine)

# #pragma comment(lib, "winmm.lib")	// timeBeginPeriod for the frame limiter fallback

# #ifndef CREATE_WAITABLE_TIMER_HIGH_RESOLUTION  (preprocessor? i barely know her)
CREATE_WAITABLE_TIMER_HIGH_RESOLUTION = 0x00000002
# #endif


CNtlApplication *CNtlApplication.m_pInstance = None
RwUInt32 CNtlApplication.m_uiFrameRate = 1000


minimized = False

#Resource Arena占쏙옙 Size
rsRESOURCESDEFAULTARENASIZE = (128 << 20) // 128MB for x64
#File System에서 다룰수 있는 동시에 Open할수 있는 File의 최대 갯수
MAX_NB_FILES_PER_FS = (200)

def __init__(self):
    m_hAccel(None),
m_bMinimized(False),
m_iWindowPosX(0),
m_iWindowPosY(0),
m_iScreenWidth(NTL_APP_SCREEN_WIDTH),
m_iScreenHeight(NTL_APP_SCREEN_HEIGHT),
m_iWindowWidth(NTL_APP_SCREEN_WIDTH),
m_iWindowHeight(NTL_APP_SCREEN_HEIGHT),
m_iUserWidth(NTL_APP_SCREEN_WIDTH),
m_iUserHeight(NTL_APP_SCREEN_HEIGHT),
m_iBitDepth(NTL_APP_BIT_DEPTH),
m_bFullScreen(False),
m_bShowFps(False), m_bVSync(False),
m_bQuit(False),
m_fFps(0.),
m_fElapsedTime(0.),
m_fTime(0.),
m_bRenderEnable(True)
    m_pInstance = self

def __del__(self):
    pass  # TODO(snake): port the rest of this


#
# Window占쏙옙占쏙옙 占쏙옙占쏙옙 Message占쏙옙 처占쏙옙占싹댐옙 占쌉쇽옙
# \param hWnd Window Handle
# \param message Window Message
# \param wParam
# \param lParam
# \return message의 처리 결과
def MainWndProc(hWnd, message, wParam, lParam) -> "LRESULT CALLBACK":
    return CNtlApplication.GetInstance().WndProc(hWnd, message, wParam, lParam)

#
# Application占쏙옙占쏙옙 占십깍옙화 占쌔억옙占쏙옙 占쏙옙占쏙옙 占쌉쇽옙
def Init(self) -> None:
    pass  # TODO(snake): port the rest of this


#
#
#
# \return Window Class占쏙옙
def RegisterMainWindowClass(self, processInstance) -> "bool":
    windowClass: "WNDCLASS" = None

    # #ifdef UNDER_CE
    windowClass.style = CS_DBLCLKS
    # #else
    windowClass.style = CS_BYTEALIGNWINDOW | CS_DBLCLKS
    # #endif
    windowClass.lpfnWndProc = MainWndProc
    windowClass.cbClsExtra = 0
    windowClass.cbWndExtra = 0
    windowClass.hInstance = processInstance
    windowClass.hIcon = 0
    windowClass.hCursor = LoadCursor(0, IDC_ARROW)
    windowClass.hbrBackground = 0
    windowClass.lpszMenuName = 0
    # windowClass.
    windowClass.lpszClassName = kMainWindowClassName

    return ( RegisterClass(windowClass) != 0 )

def CreateMainWindow(self, processInstance, posX, posY, sizeX, sizeY, bFullScreen) -> "HWND":
    # If we are in exclusive mode i.e. full screen in windows ensure the window flags
    # are correctly set.
    if bFullScreen:
        m_wndStyle = WS_POPUP
        m_wndFlags = SWP_NOMOVE | SWP_NOSIZE
        m_bFullScreen = True
    else:
        m_wndStyle = WS_OVERLAPPEDWINDOW | WS_THICKFRAME
        m_wndFlags = SWP_NOMOVE | SWP_NOSIZE | SWP_SHOWWINDOW
        m_bFullScreen = False

    rect: "RECT" = None
    rect.left = rect.top = 0
    rect.right = sizeX
    rect.bottom = sizeY

    m_iWindowWidth = m_iScreenWidth = m_iUserWidth = sizeX
    m_iWindowHeight = m_iScreenHeight = m_iUserHeight = sizeY

    # 현재 스타일이 적용된 윈도우의 크기를 계산한다.
    AdjustWindowRect(rect, m_wndStyle, False)

    # 占쏙옙占쏙옙占쏙옙 크占쏙옙占쏙옙 Window占쏙옙 占쏙옙占쏙옙占싼댐옙.
    hwnd = CreateWindow( kMainWindowClassName, kMainWindowName, m_wndStyle, posX, posY, rect.right - rect.left, rect.bottom - rect.top, (HWND)0, (HMENU)0, processInstance, 0)

    # Window �� ���� ũ�� ���
    GetWindowRect( hwnd, rect )
    m_iWindowWidth = rect.right - rect.left
    m_iWindowHeight = rect.bottom - rect.top

    # Screen �� ���� ũ�� ���
    GetClientRect( hwnd, rect )
    m_iScreenWidth = rect.right - rect.left
    m_iScreenHeight = rect.bottom - rect.top

    SetWindowPos(hwnd, 0, 0, 0, 0, 0, m_wndFlags)

    return hwnd

g_OldDeviceReleaseCallBack = None
g_OldDeviceRestoreCallBack = None

#
# Ntl占쏙옙 DeviceRelease CallBack 占쌉쇽옙
def NtlDeviceReleaseCallBack() -> None:
    if g_OldDeviceReleaseCallBack:
        g_OldDeviceReleaseCallBack()

    CNtlDeviceRestoreHandler.GetInstance().ReleaseHandler()
    return


#
# Ntl占쏙옙 DeviceRestore CallBack 占쌉쇽옙
def NtlDeviceRestoreCallBack() -> None:
    if g_OldDeviceRestoreCallBack:
        g_OldDeviceRestoreCallBack()

    CNtlDeviceRestoreHandler.GetInstance().RestoreHandler()
    return

#
# Ntl�� DeviceRestore CallBack �Լ��� ����� �ϴ� �Լ�
def NtlSetDxDeviceEventHandler() -> None:
    g_OldDeviceReleaseCallBack = _rwD3D9DeviceGetReleaseCallback()
    _rwD3D9DeviceSetReleaseCallback(NtlDeviceReleaseCallBack)

    g_OldDeviceRestoreCallBack = _rwD3D9DeviceGetRestoreCallback()
    _rwD3D9DeviceSetRestoreCallback(NtlDeviceRestoreCallBack)

#
# Renderware의 Debug 정보를 출력하는 CallBack 함수

#
def NtlRenderwareDebugMessageHandler(__RWUNUSED__, str) -> None:
    OutputDebugString(str)
    OutputDebugString(RWSTRING("\n"))

    return


# Disable Shortcut Keys by HoDong(2007.4.16)
# DirectX SDK Technical Articles (Disabling Shotcut Keys in Games)
g_StartupStickyKeys = [len(STICKYKEYS), 0]
g_StartupToggleKeys = [len(TOGGLEKEYS), 0]
g_StartupFilterKeys = [len(FILTERKEYS), 0]

def AllowAccessibilityShortcutKeys(bAllowKeys) -> None:
    if bAllowKeys:
        # Restore StickyKeys/etc to original state and enable Windows key
        sk = g_StartupStickyKeys
        tk = g_StartupToggleKeys
        fk = g_StartupFilterKeys

        SystemParametersInfo(SPI_SETSTICKYKEYS, len(STICKYKEYS), g_StartupStickyKeys, 0)
        SystemParametersInfo(SPI_SETTOGGLEKEYS, len(TOGGLEKEYS), g_StartupToggleKeys, 0)
        SystemParametersInfo(SPI_SETFILTERKEYS, len(FILTERKEYS), g_StartupFilterKeys, 0)
    else:
        # Disable StickyKeys/etc shortcuts but if the accessibility feature is on,
        # then leave the settings alone as its probably being usefully used

        skOff = g_StartupStickyKeys
        if (skOff.dwFlags & SKF_STICKYKEYSON) == 0:
            # Disable the hotkey and the confirmation
            skOff.dwFlags &= ~SKF_HOTKEYACTIVE
            skOff.dwFlags &= ~SKF_CONFIRMHOTKEY

            SystemParametersInfo(SPI_SETSTICKYKEYS, len(STICKYKEYS), skOff, 0)

        tkOff = g_StartupToggleKeys
        if (tkOff.dwFlags & TKF_TOGGLEKEYSON) == 0:
            # Disable the hotkey and the confirmation
            tkOff.dwFlags &= ~TKF_HOTKEYACTIVE
            tkOff.dwFlags &= ~TKF_CONFIRMHOTKEY

            SystemParametersInfo(SPI_SETTOGGLEKEYS, len(TOGGLEKEYS), tkOff, 0)

        fkOff = g_StartupFilterKeys
        if (fkOff.dwFlags & FKF_FILTERKEYSON) == 0:
            # Disable the hotkey and the confirmation
            fkOff.dwFlags &= ~FKF_HOTKEYACTIVE
            fkOff.dwFlags &= ~FKF_CONFIRMHOTKEY

            SystemParametersInfo(SPI_SETFILTERKEYS, len(FILTERKEYS), fkOff, 0)


#
# Application占쏙옙 占쏙옙占쏙옙占싹댐옙 占쌉쇽옙占쏙옙 Window占쏙옙 占쏙옙占쏙옙 占쏙옙 Renderware Engine占쏙옙 占십깍옙화
# 占쏙옙占쏙옙 占싼댐옙.
# \param hInstance Window Instance
# \param posX Window X 占쏙옙占쏙옙占쏙옙치
# \param posY Window Y 占쏙옙占쏙옙占쏙옙치
# \param sizeX Window 占쏙옙占쏙옙 크占쏙옙
# \param sizeY Window 占쏙옙占쏙옙 크占쏙옙
# \param bFullScreen Full 화占쏙옙占쏙옙占쏙옙 Window 화占쏙옙占쏙옙占쏙옙 확占쏙옙
# \return Application占쏙옙 占쏙옙占쏙옙占쌩댐옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙
def Create(self, hInstance, posX, posY, sizeX, sizeY, bFullScreen) -> "RwBool":
    #Window 占쏙옙占쏙옙
    RegisterMainWindowClass(hInstance)
    m_hWnd = CreateMainWindow(hInstance, posX, posY, sizeX, sizeY, bFullScreen)

    # Disable Shortcut Keys by HoDong(2007.4.16)
    # Save the current sticky/toggle/filter key settings so they can be restored them later
    SystemParametersInfo(SPI_GETSTICKYKEYS, len(STICKYKEYS), g_StartupStickyKeys, 0)
    SystemParametersInfo(SPI_GETTOGGLEKEYS, len(TOGGLEKEYS), g_StartupToggleKeys, 0)
    SystemParametersInfo(SPI_GETFILTERKEYS, len(FILTERKEYS), g_StartupFilterKeys, 0)
    AllowAccessibilityShortcutKeys( False )

    #Memory Function 占쏙옙 ArenaSize 占쏙옙占쏙옙
    if not RwEngineInit(None, rwENGINEINITNOFREELISTS, rsRESOURCESDEFAULTARENASIZE):
        DBO_FAIL("Engine initial fail !!!")
        return False

    RwDebugSetHandler(NtlRenderwareDebugMessageHandler)

    #Plugin 등록
    AttachPlugin()

    #Renderware 占쏙옙占쏙옙占쏙옙 Opne占싼댐옙.
    openParams: "RwEngineOpenParams" = None
    openParams.displayID = m_hWnd
    if not RwEngineOpen(openParams):
        DBO_FAIL("Engine open fail !!!")
        RwEngineTerm()
        return False

    #占쏙옙占쏙옙占쏙옙 Graphics占쏙옙 Mode占쏙옙 占쏙옙占쏙옙占싹댐옙占쏙옙占쏙옙 확占쏙옙占싼댐옙.
    if not SelectVideoMode():
        DBO_FAIL("Select video mode fail !!!")
        return False

    #multisampling test by HoDong
    #RwUInt32 uiMaxMultiSampling = RwD3D9EngineGetMaxMultiSamplingLevels();
    #RwBool bSuccess = RwD3D9ChangeMultiSamplingLevels(1);

    #Renderware Engine占쏙옙 占쏙옙占쏙옙占싼댐옙.
    RwD3D9EngineSetMultiThreadSafe( True )
    if not RwEngineStart():
        DBO_FAIL("Select start fail !!!")
        return False

    #File System Manager占쏙옙 占십깍옙화 占싹곤옙 Install占쏙옙 占싼댐옙.
    if RtFSManagerOpen(RTFSMAN_UNLIMITED_NUM_FS) != False:
        if not RsInstallFileSystem():
            return False
    else:
        return False

    #Image Loader(Bmp, Png) Enrollment
    RegisterImageLoader()


    ShowWindow(m_hWnd, 1)
    UpdateWindow(m_hWnd)

    # ShowWindow 한 후에 생성된 윈도우즈의 크기가 변경될 수도 있다. 변경된 크기를 업데이트한다.
    rect: "RECT" = None
    GetClientRect( m_hWnd, rect )
    Resize( rect.right - rect.left, rect.bottom - rect.top, True, False )

    #SubSystem占쏙옙 占쏙옙占쏙옙(Camera, Charset ...)
    if not CreateSubSystem(m_iScreenWidth, m_iScreenHeight, True):
        return False

    #Timer Start
    CNtlTimer.StartTimer()
    g_SetElapsedTime(0.)

    #Device Restore Callback
    NtlSetDxDeviceEventHandler()

    return True


#
# Application占쏙옙 占쏙옙占쏙옙占싹댐옙 占쌉쇽옙占쏙옙 Window占쏙옙 占쏙옙占쏙옙 占쏙옙 Renderware Engine占쏙옙 占십깍옙화
# 占쏙옙占쏙옙 占싼댐옙.(Mfc 占쏙옙)
# \param HWND Window Handle
# \param bFullScreen Full 화占쏙옙占쏙옙占쏙옙 Window 화占쏙옙占쏙옙占쏙옙 확占쏙옙
# \return Application占쏙옙 占쏙옙占쏙옙占쌩댐옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙
def Create(self, hHandle, bFullScreen) -> "RwBool":
    m_hWnd = hHandle
    m_bFullScreen = bFullScreen

    rtRect: "RECT" = None
    GetClientRect(m_hWnd, rtRect)
    m_iScreenWidth = rtRect.right - rtRect.left
    m_iScreenHeight = rtRect.bottom - rtRect.top

    #Memory Function 占쏙옙 ArenaSize 占쏙옙占쏙옙
    if not RwEngineInit(None, rwENGINEINITNOFREELISTS, rsRESOURCESDEFAULTARENASIZE):
        return False

    RwDebugSetHandler(NtlRenderwareDebugMessageHandler)

    AttachPlugin()

    #Renderware 占쏙옙占쏙옙占쏙옙 Opne占싼댐옙.
    openParams: "RwEngineOpenParams" = None
    openParams.displayID = m_hWnd
    if not RwEngineOpen(openParams):
        RwEngineTerm()
        return False

    #占쏙옙占쏙옙占쏙옙 Graphics占쏙옙 Mode占쏙옙 占쏙옙占쏙옙占싹댐옙占쏙옙占쏙옙 확占쏙옙占싼댐옙.
    if not SelectVideoMode():
        return False

    #Renderware Engine占쏙옙 占쏙옙占쏙옙占싼댐옙.
    if not RwEngineStart():
        return False

    #File System Manager占쏙옙 占십깍옙화 占싹곤옙 Install占쏙옙 占싼댐옙.
    if RtFSManagerOpen(RTFSMAN_UNLIMITED_NUM_FS) != False:
        if not RsInstallFileSystem():
            return False
    else:
        return False

    #PlugIn 등록 및 Image Loader(Bmp, Png) 등록

    RegisterImageLoader()

    #SubSystem占쏙옙 占쏙옙占쏙옙(Camera, Charset ...)
    if not CreateSubSystem(m_iScreenWidth, m_iScreenHeight, True):
        return False

    #Timer Start
    CNtlTimer.StartTimer()

    #Device Restore Callback
    NtlSetDxDeviceEventHandler()

    return True

#
# Application의 기능을 종료한다.
def Destroy(self) -> None:
    # Disable Shortcut Keys by HoDong(2007.4.16)
    AllowAccessibilityShortcutKeys( True )

    RtFSManagerClose()

    #Stop RW engine
    RwEngineStop()

    #Close RW engine
    RwEngineClose()

    #Terminate RW engine
    RwEngineTerm()



#
# m_nWindowWidth, m_nWindowHeight, m_nBitDepth占쏙옙 占쏙옙占쏙옙占쏙옙 카占쏙옙
# 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占실댐옙占쏙옙占쏙옙 占싯삼옙占싼댐옙.
# \return Mode占쏙옙 占쏙옙占쏙옙占싹댐옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙
def SelectVideoMode(self) -> "RwBool":
    MAX_SUBSYSTEMS = (16)
    GsubSysInfo = [None] * MAX_SUBSYSTEMS  # was RwSubSystemInfo[MAX_SUBSYSTEMS]

    vm: "RwVideoMode" = None
    nGnumSubSystems = 0
    nGcurSel = 0
    nGcurSelVM = 0
    nDefDeviceNum = 0

    #占쏙옙占쏙옙 System占쏙옙 Rendering占쏙옙 占쌀쇽옙 占쌍댐옙(Graphic Device)占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙.
    nGnumSubSystems = RwEngineGetNumSubSystems()

    # Just to be sure ...
    nGnumSubSystems = (nGnumSubSystems > MAX_SUBSYSTEMS) ? MAX_SUBSYSTEMS : nGnumSubSystems

    #Graphics Device의 모든 이름들을 얻는다.
    for subSysNum in range(0, nGnumSubSystems):
        RwEngineGetSubSystemInfo(GsubSysInfo[subSysNum], subSysNum)

    #현재의 Graphics Device를 얻는다.
    nGcurSel = RwEngineGetCurrentSubSystem()

    #占쏙옙占쏙옙占쏙옙 Graphics Device占쏙옙 Engine Setting 占싼댐옙.
    if not RwEngineSetSubSystem(nGcurSel):
        return False

    # 占쏙옙占쏙옙占쏙옙 占쌔상도몌옙 찾占승댐옙. Mode占쏙옙 占쏙옙占쏙옙占싹댐옙占쏙옙 확占쏙옙占쏙옙 占싼댐옙.
    nGcurSelVM = GetVideoMode( m_bFullScreen, m_iScreenWidth, m_iScreenHeight, m_iBitDepth )
    if nGcurSelVM < 0:
        nGcurSelVM = GetBestVideoMode(m_bFullScreen, m_iScreenWidth, m_iScreenHeight, m_iBitDepth)
        if nGcurSelVM < 0:
            DBO_FAIL("Not failed best video mode !!!")
            return False

    #Set up the video mode and set the apps window
    #dimensions to match
    if not RwEngineSetVideoMode(nGcurSelVM):
        return False

    RwEngineGetVideoModeInfo(vm, RwEngineGetCurrentVideoMode())
    if not (vm.flags & rwVIDEOMODEEXCLUSIVE):
        rect: "RECT" = None
        GetWindowRect(m_hWnd, rect)

        m_iWindowPosX = rect.left
        m_iWindowPosY = rect.top

    # 占쏙옙占쏙옙 占쏙옙占시듸옙 占쌔삼옙占쏙옙 크占썩를 占쏙옙占쏙옙占쏙옙트
    m_iUserWidth = vm.width
    m_iUserHeight = vm.height
    m_iBitDepth = vm.depth

    return True

def ChangeWindowStyle(self, bFullScreen) -> None:
    m_bFullScreen = bFullScreen

    if m_bFullScreen:
        m_wndStyle = WS_POPUP
        m_wndFlags = SWP_SHOWWINDOW
        m_hWndInsertAfter = HWND_TOPMOST
    else:
        m_wndStyle = WS_OVERLAPPEDWINDOW | WS_VISIBLE
        m_wndFlags = SWP_SHOWWINDOW
        m_hWndInsertAfter = HWND_NOTOPMOST

    rect: "RECT" = None
    rect.left = 0
    rect.top = 0
    rect.right = m_iUserWidth
    rect.bottom = m_iUserHeight

    AdjustWindowRect(rect, m_wndStyle, False)

    SetWindowLong(m_hWnd, GWL_STYLE, m_wndStyle)
    SetWindowPos(m_hWnd, m_hWndInsertAfter, 0, 0, rect.right - rect.left, rect.bottom - rect.top, m_wndFlags)

    # Resize �� �Ŀ� GetClientRect�� �ؼ� ���� Size�� ũ�Ⱑ �� �´´ٸ� ���缭 Resize ���ش�.
    rectAfter: "RECT" = None
    GetClientRect( m_hWnd, rectAfter )
    if rect.right - rect.left != rectAfter.right - rectAfter.left or rect.bottom - rect.top != rectAfter.bottom - rectAfter.top:
        Resize( rectAfter.right - rectAfter.left, rectAfter.bottom - rectAfter.top, True, False )

    # Ǯ ��ũ���� �ƴ� ��� �߰� ��ġ�� ����
    if not m_bFullScreen:
        rectWindow: "RECT" = None
        GetWindowRect( m_hWnd, rectWindow )

        nScreenWidth = GetSystemMetrics( SM_CXSCREEN )
        nScreenHeight = GetSystemMetrics( SM_CYSCREEN )
        nWindowWidth = rectWindow.right - rectWindow.left
        nWindowHeight = rectWindow.bottom - rectWindow.top

        m_iWindowPosX = (nScreenWidth / 2 ) - ( nWindowWidth / 2 )
        m_iWindowPosY = (nScreenHeight / 2 ) - ( nWindowHeight / 2 )

        SetWindowPos( m_hWnd, 0, m_iWindowPosX, m_iWindowPosY, 0, 0, SWP_NOZORDER | SWP_NOSIZE )

def ToggleFullMode(self) -> "RwBool":
    bFullScreen = not m_bFullScreen

    ChangeWindowStyle(bFullScreen)

    #Mode占쏙옙 占쏙옙占쏙옙占싹댐옙占쏙옙 확占쏙옙占쏙옙 占싼댐옙.
    nGcurSelVM = GetVideoMode(bFullScreen, m_iUserWidth, m_iUserHeight, m_iBitDepth)
    if nGcurSelVM < 0:
        nGcurSelVM = GetBestVideoMode( bFullScreen, m_iUserWidth, m_iUserHeight, m_iBitDepth )
        if nGcurSelVM < 0:
            DBO_FAIL("failed to change video mode : " << m_iUserWidth << "*" << m_iUserHeight << "," << m_iBitDepth )
            return False

    #Set up the video mode and set the apps window
    #dimensions to match
    if not RwD3D9ChangeVideoMode (nGcurSelVM):
        return False

    vm: "RwVideoMode" = None
    RwEngineGetVideoModeInfo(vm, RwEngineGetCurrentVideoMode())

    # 만약 풀 스크린 Mode인데 vm.flags가 EXCLUSIVE가 아니라면 창 화면 -> 전체 화면 모드 전환 실패로 간주하고
    # �����츦 �ٽ� �����ش�. �ݴ��� ��쵵 �Ȱ��� �������� �����Ѵ�.
    # ȭ�� ��ȯ�� �����ߴ��� ������ �ػ󵵿� ���缭 �ٽ� �ѹ� ������ ��Ÿ���� �����Ѵ�.
    if (vm.flags & rwVIDEOMODEEXCLUSIVE) == 0:
        ChangeWindowStyle( False )
    else:
        ChangeWindowStyle( True )


    API_CoreToggleFullScreenNotify( B2b(bFullScreen) )

    return True


def ChangeVideoMode(self, iWidth, iHeight, iBitDepth) -> None:
    # ChangeVideo Mode will not work unless it is in FullScreen Mode.
    if m_bFullScreen:
        # Check if Mode is supported and apply if supported.
        nGcurSelVM = GetVideoMode(m_bFullScreen, iWidth, iHeight, iBitDepth)
        if nGcurSelVM < 0:
            DBO_WARNING_MESSAGE("Monitor does not support resolution : " << iWidth << "*" << iHeight << "," << iBitDepth )

            iWidth = NTL_APP_SCREEN_WIDTH
            iHeight = NTL_APP_SCREEN_HEIGHT
            iBitDepth = NTL_APP_BIT_DEPTH

            nGcurSelVM = GetVideoMode(m_bFullScreen, iWidth, iHeight, iBitDepth)
            if nGcurSelVM < 0:
                DBO_FAIL("Go to DBOG/user and open SystemEnv.txt and change WINDOW_MODE to true")
                return

        # User占쏙옙 占쏙옙占쏙옙占쏙옙 占쌔삼옙 占쏙옙占쏙옙占쏙옙트
        m_iUserWidth = iWidth
        m_iUserHeight = iHeight
        m_iBitDepth = iBitDepth

        if not RwD3D9ChangeVideoMode(nGcurSelVM):
            return

        # ToggleFullMode() 의 경우 Window의 Resize message를 발생하지만 ChangeVideoMode의 경우 Resize를 강제적으로 발생시킨다.
        rect: "RECT" = None
        GetClientRect( m_hWnd, rect )
        Resize( rect.right - rect.left, rect.bottom - rect.top, True, False )
    # Window Mode
    else:
        # User占쏙옙 占쏙옙占쏙옙占쏙옙 占쌔삼옙 占쏙옙占쏙옙占쏙옙트
        m_iUserWidth = iWidth
        m_iUserHeight = iHeight
        m_iBitDepth = iBitDepth

        # ���� ����ȭ���� ũ�⸦ �����ͼ� ����ȭ�麸�� �� ũ�ٸ� ũ��� ������ �����Ѵ�.
        # 선택된 크기는 그대로 가진다.
        nSystemWidth = GetSystemMetrics(SM_CXSCREEN)
        nSystemHeight = GetSystemMetrics(SM_CYSCREEN)

        if nSystemWidth < iWidth:
            iWidth = nSystemWidth

        if nSystemHeight < iHeight:
            iHeight = nSystemHeight

        nPosX = ( nSystemWidth - iWidth ) ? ((nSystemWidth - iWidth )/2) : 0
        nPosY = ( nSystemHeight - iHeight ) ? ((nSystemHeight - iHeight )/2) : 0

        SetWindowPos( m_hWnd, None, nPosX, nPosY, iWidth, iHeight, SWP_NOZORDER )

#
#
# \param bFullScreen
# \param nWidth Window Width
# \param nHeight Window Height
# \return 占쏙옙占쏙옙占쏙옙 Video Mode占쏙옙 占쏙옙占쏙옙占쏙옙 占싹댐옙占쏙옙
def GetVideoMode(self, bFullScreen, nWidth, nHeight, bitDepth) -> "RwInt32":
    numVidModes = RwEngineGetNumVideoModes()

    vidModemInfo: "RwVideoMode" = None
    for vidMode in range(0, numVidModes):
        RwEngineGetVideoModeInfo(vidModemInfo, vidMode)
        if bFullScreen:
            if vidModemInfo.flags & rwVIDEOMODEEXCLUSIVE and vidModemInfo.width == nWidth and vidModemInfo.height == nHeight and vidModemInfo.depth == bitDepth:
                return vidMode
        elif vidModemInfo.flags == 0:
            return vidMode

    return -1


#
# File System占쏙옙 Install占쏙옙 占싼댐옙.
# \return Install占쏙옙 占실억옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙
def RsInstallFileSystem(self) -> "RwBool":
    curDirBuffer = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
    retValue: "RwUInt32" = None
    RtFileSystem *wfs, *unc

    drivesMask: "RwUInt32" = None
    drive: "RwInt32" = None
    fsName = [None] * 2  # was RwChar[2]

    # get the current directory
    retValue = GetCurrentDirectory(NTL_MAX_DIR_PATH, curDirBuffer)
    if 0 == retValue or retValue > NTL_MAX_DIR_PATH:
        return False

    # Register a unc file system

    # tag a \ to the end of the current directory
    # only fails if the buffer size is exhausted
    rwstrcat( curDirBuffer, "\\" )

    # Setup the file system manager
    if (unc = RtWinFSystemInit(MAX_NB_FILES_PER_FS, curDirBuffer, "unc")) != None:
        # Now actually register the file system
        if RtFSManagerRegister(unc) == False:
            return (False)
    else:
        return (False)

    # Now register local file systems

    CharUpper(curDirBuffer)

    #
    # loop through all logical drives and register a file system for each
    # valid one.
    # Start at 2: this removes a:
    drivesMask = GetLogicalDrives()

    while True:  # was: for(drive = 2, drivesMask >>= 1; drivesMask != 0; drive++, drivesMask >>= 1)  TODO(snake): figure out what this loop does
        if drivesMask & 0x01:
            ret: "RwInt32" = None
            deviceName = [None] * 4  # was RwChar[4]

            deviceName[0] = drive + 'A' - 1
            deviceName[1] = ':'
            deviceName[2] = '\\'
            /* Needed for Win98 */
            deviceName[3] = '\0'

            ret = GetDriveType(deviceName)

            if ret != DRIVE_UNKNOWN and ret != DRIVE_NO_ROOT_DIR:
                # Fix device name
                deviceName[2] = '\0'

                fsName[0] = deviceName[0]
                fsName[1] = '\0'

                # Setup the file system manager
                if (wfs = RtWinFSystemInit(MAX_NB_FILES_PER_FS, deviceName, fsName)) != None:
                    # Now actually register the file system
                    if RtFSManagerRegister(wfs) == False:
                        return (False)
                    else:
                        # Set the unc file system as default if we have a unc path
                        if curDirBuffer[1] != ':':
                            RtFSManagerSetDefaultFileSystem(unc)
                        elif deviceName[0] == curDirBuffer[0]:
                            RtFSManagerSetDefaultFileSystem(wfs)
                            #	RtFileSystemDefaultToAsync(wfs, TRUE);
                else:
                    return (False)

    return (True)

#
# Window占쏙옙 Size占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 호占쏙옙占쏙옙 占실댐옙 占쌉쇽옙
# \param nWidth Window占쏙옙占쏙옙 Size
# \param nHeight Window占쏙옙占쏙옙 Size
# \param zBuffer ZBuffer ��� ����
# \return Resize占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 占실억옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙
def Resize(self, iWidth, iHeight, zBuffer, bRestore_from_Minimize) -> "RwBool":
    rect: "RECT" = None

    # Window �� ���� ũ�� ���
    GetWindowRect( m_hWnd, rect )
    m_iWindowWidth = rect.right - rect.left
    m_iWindowHeight = rect.bottom - rect.top

    # Screen �� ���� ũ�� ���
    GetClientRect( m_hWnd, rect )
    m_iScreenWidth = rect.right - rect.left
    m_iScreenHeight = rect.bottom - rect.top

    return True

#
# 占쏙옙占시몌옙占쏙옙占싱쇽옙占쏙옙 占쏙옙치占쏙옙 占쏙옙占쏙옙占쏘가 占쏙옙占쏙옙 占쏙옙
# WM_SIZE �� WM_MOVE �޼��� ���� �켱 ó���ȴ�
def SetApplicationMinMax(self, lpmmi) -> None:
    pass  # TODO(snake): port the rest of this

#
# �߰������� ������ �ؾ��Ұ͵鿡 ���� �Լ�
# \param nWidth 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 Window占쏙옙 Client占쏙옙 占쏙옙占쏙옙크占쏙옙
# \param nHeight 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 Window占쏙옙 Client占쏙옙 占쏙옙占쏙옙크占쏙옙
# \param zBuffer ZBuffer�� �������
# \return
def CreateSubSystem(self, iWidth, iHeight, zBuffer) -> "RwBool":
    return True

def WndProc(self, window, message, wParam, lParam) -> "LRESULT":
    if PreTranslateMessage(window, message, wParam, lParam):
        return 0

    match message:
        case WM_ACTIVATEAPP:
            minimized = not wParam
        return ( 0 )

        case WM_CLOSE:
            DestroyWindow(window)
        return ( 0)

        case WM_DESTROY:
            PostQuitMessage(0)
        return ( 0 )

        case WM_PAINT:
            Paint: "PAINTSTRUCT" = None
        BeginPaint(window, Paint)
        #RWS::MainLoop::Render::Poll();
        EndPaint(window, Paint)
        return ( 0 )

        case WM_SIZE:
            r: "RwRect" = None
        bRestore_from_Minimize: "RwBool" = None

        r.x = 0
        r.y = 0
        r.w = LOWORD(lParam)
        r.h = HIWORD(lParam)

        bRestore_from_Minimize = False

        if wParam == SIZE_MINIMIZED:
            m_bMinimized = True
        elif wParam == SIZE_RESTORED:
            if m_bMinimized:
                m_bMinimized = False
                bRestore_from_Minimize = True

        Resize(r.w, r.h, True, bRestore_from_Minimize)
        return ( 0 )
        case WM_SIZING:
            return FixedWindowSizing( wParam, lParam )
        case WM_GETMINMAXINFO:
            SetApplicationMinMax( lParam )
        return ( 0 )

        case WM_SYSKEYUP:
            case WM_SYSKEYDOWN:
                return ( 0 )
        case _:
            return ( DefWindowProc(window, message, wParam, lParam) )
    return (-1)

def Update(self) -> "RwBool":
    CNtlTimer.UpdateTimer()

    m_fTime = CNtlTimer.GetAppTime()
    m_fElapsedTime = CNtlTimer.GetElapsedTime()
    m_fFps = CNtlTimer.GetFps()

    g_SetElapsedTime(m_fElapsedTime)

    if Update(m_fTime, m_fElapsedTime):
        return False

    return True

def Update(self, fTime, fElapsedTime) -> "RwBool":
    return True

def MessagePump(self) -> "int":
    result = 0
    frequency: "LARGE_INTEGER" = None
    start: "LARGE_INTEGER" = None
    end: "LARGE_INTEGER" = None

    QueryPerformanceFrequency(frequency)

    # The frame limiter sleeps through most of the wait instead of spinning a core at 100%.
    # A high resolution waitable timer wakes within ~0.5 ms; without one (before Windows 10 1803)
    # Sleep is used with a 1 ms timer period. The last part of the wait is spun for an exact frame time.
    hFrameTimer = CreateWaitableTimerExW(None, None, CREATE_WAITABLE_TIMER_HIGH_RESOLUTION, TIMER_ALL_ACCESS)
    bTimerPeriodSet = False
    if hFrameTimer == None:
        bTimerPeriodSet = (timeBeginPeriod(1) == TIMERR_NOERROR)

    llSpinTicks = frequency.QuadPart * (hFrameTimer ? 1 : 2) / 1000

    while not m_bQuit:
        message: "MSG" = None

        if PeekMessage(message, 0, 0, 0, PM_REMOVE | PM_NOYIELD):
            if message.message == WM_QUIT:
                SetQuit()
                result = message.wParam
            else:
                if m_hAccel == None or TranslateAccelerator(m_hWnd, m_hAccel, message) == 0:
                    TranslateMessage(message)
                    DispatchMessage(message)
        else:
            QueryPerformanceCounter(start)

            Update()

            # 0 = unlimited frame rate: skip the throttle entirely.
            if m_uiFrameRate > 0:
                llFrameTicks = frequency.QuadPart / m_uiFrameRate

                while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                    QueryPerformanceCounter(end)

                    llLeft = llFrameTicks - (end.QuadPart - start.QuadPart)
                    if llLeft <= 0:
                        break

                    if llLeft > llSpinTicks:
                        llSleepUs = (llLeft - llSpinTicks) * 1000000 / frequency.QuadPart

                        if hFrameTimer:
                            dueTime: "LARGE_INTEGER" = None
                            dueTime.QuadPart = -llSleepUs * 10  # relative, in 100 ns units

                            if SetWaitableTimer(hFrameTimer, dueTime, 0, None, None, False):
                                WaitForSingleObject(hFrameTimer, INFINITE)
                        else:
                            Sleep(DWORD(llSleepUs / 1000))
                    else:
                        YieldProcessor()

    if hFrameTimer:
        CloseHandle(hFrameTimer)

    if bTimerPeriodSet:
        timeEndPeriod(1)

    if m_hAccel != None:
        DestroyAcceleratorTable(m_hAccel)
        m_hAccel = None

    return (result)


def AttachPlugin(self) -> "RwBool":
    return True


g_fnCallTextureLoad = None
#CallTextureLoadPath g_fnCallTextureLoadPath	= NULL;

def LinkTextureLoad(fn, fnPath) -> None:
    g_fnCallTextureLoad = fn
    #g_fnCallTextureLoadPath	= fnPath;

def UnLinkTextureLoad() -> None:
    g_fnCallTextureLoad = None


OldCB: "RwTextureCallBackRead" = None

def DDSTextureRead(szName, szMaskName) -> "RwTexture":
    CNtlLoadingController.GetInstance().Lock()

    pTexture = None
    #RwBool		bTextureLoadPath	= FALSE;
    pcPath = None
    iPathSize = 0

    # 	if(g_fnCallTextureLoadPath && (bTextureLoadPath = g_fnCallTextureLoadPath(RwImageGetPath(), &pcPath, &iPathSize)))
    # 	{
    # 		_rwImageSwapPath(&pcPath, &iPathSize);
    # 	}

    if g_fnCallTextureLoad:
        pPath = RwImageGetPath()
        pTexture = (*g_fnCallTextureLoad)(pPath, szName, szMaskName)
        if pTexture:
            CNtlLoadingController.GetInstance().Unlock()

            # 			if(bTextureLoadPath)
            # 			{
            # 				_rwImageSwapPath(&pcPath, &iPathSize);
            # 			}

            return pTexture

    extender = rwstrrchr(szName, '.')
    if extender != None:
        if _stricmp(extender, ".png") == 0 or _stricmp(extender, ".bmp") == 0:
            pTexture = OldCB(szName, szMaskName)

    #There are times when png comes in without extension.
    #(Eg skydummy) by HoDong (7/8/2006)
    if not pTexture:
        pTexture = RwD3D9DDSTextureRead(szName, szMaskName)
        if pTexture == None:
            pTexture = OldCB(szName, szMaskName)

    CNtlLoadingController.GetInstance().Unlock()

    # 	if(bTextureLoadPath)
    # 	{
    # 		_rwImageSwapPath(&pcPath, &iPathSize);
    # 	}

    return pTexture

def HookDDSTextureRead() -> None:
    OldCB = RwTextureGetReadCallBack()
    RwTextureSetReadCallBack(DDSTextureRead)

def RegisterImageLoader(self) -> "RwBool":
    if not RwImageRegisterImageFormat(RWSTRING("bmp"), RtBMPImageRead, RtBMPImageWrite):
        return False

    if not RwImageRegisterImageFormat(RWSTRING("png"), RtPNGImageRead, RtPNGImageWrite):
        return False

    HookDDSTextureRead()

    return True

# Gamma
def SetGammaRamp(self, fGamma) -> None:
    pass  # TODO(snake): port the rest of this
    # 상속 받아서 구현한다.

#
# \brief ���� ������ ������带 �����Ѵ�.
def GetBestVideoMode(self, bFullScreen, iWidth, iHeight, iBitDepth) -> "RwInt32":
    numVidModes = RwEngineGetNumVideoModes()

    nBestVideoMode = -1

    nMinWidthMargin = 99999
    nMinHeightMargin = 99999
    nMinBitDepthMargin = 99999
    nMinSummary = 99999
    nCompare = 0

    sModeInfo: "RwVideoMode" = None

    for nModeIndex in range(0, numVidModes):
        RwEngineGetVideoModeInfo(sModeInfo, nModeIndex)

        if sModeInfo.width <= 800 and sModeInfo.height <= 600:
            continue

        # 전체 화면의 경우 넓이, 높이, 깊이 오차의 합이 가장 낮은 Video Mode를 리턴하고
        # 창 모드의 경우 Flags가 창 모드로 체크되어 있으면 무조건 리턴한다.
        if bFullScreen:
            if sModeInfo.flags & rwVIDEOMODEEXCLUSIVE:
                # 占쏙옙占쏙옙 占쏙옙占쏙옙
                nCompare = iWidth - sModeInfo.width
                if nCompare >= 0:
                    nMinWidthMargin = nCompare

                # 占쏙옙占쏙옙 占쏙옙占쏙옙
                nCompare = iHeight - sModeInfo.height
                if nCompare >= 0:
                    nMinHeightMargin = nCompare

                # 占쏙옙占쏙옙 占쏙옙占쏙옙
                nCompare = iBitDepth - sModeInfo.depth
                if nCompare >= 0:
                    nMinBitDepthMargin = nCompare

                # 占쏙옙占쏙옙占쏙옙 占쏙옙
                nCompare = nMinWidthMargin + nMinHeightMargin + nMinBitDepthMargin
                if nCompare >= 0 and nCompare < nMinSummary:
                    nMinSummary = nCompare
                    nBestVideoMode = nModeIndex

                # 占쏙옙확占싹곤옙 占쏙옙치占쏙옙
                if nMinSummary == 0:
                    return nModeIndex
        elif sModeInfo.flags == 0:
            nBestVideoMode = nModeIndex

    return nBestVideoMode

#
# \brief 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 Resizing占쏙옙 占싹댐옙 占쌉쇽옙
def FixedWindowSizing(self, wParam, lParam) -> "RwBool":
    pRect = RECT(lParam)
    nCurrentWindowWidth = pRect.right - pRect.left
    nCurrentWindowHeight = pRect.bottom - pRect.top

    fWidthAdjust = m_iWindowWidth / m_iWindowHeight
    fHeightAdjust = m_iWindowHeight / m_iWindowWidth

    match wParam:
        # 占쏙옙占싱곤옙 占시어난占쏙옙.
        case WMSZ_BOTTOMLEFT:
            case WMSZ_BOTTOMRIGHT:
                case WMSZ_LEFT:
                    case WMSZ_RIGHT:
                        nFixHeight = (nCurrentWindowWidth * fHeightAdjust)

                        pRect.bottom = pRect.top + nFixHeight
        break
        case WMSZ_TOP:
            nFixWidth = (nCurrentWindowHeight * fWidthAdjust)

            pRect.left = pRect.right - nFixWidth
        break
        case WMSZ_BOTTOM:
            nFixWidth = (nCurrentWindowHeight * fWidthAdjust)

            pRect.right = pRect.left + nFixWidth
        break
        case WMSZ_TOPLEFT:
            case WMSZ_TOPRIGHT:
                nFixHeight = (nCurrentWindowWidth * fHeightAdjust)

                pRect.top = pRect.bottom - nFixHeight
        break
        case _:
            break

    return True
