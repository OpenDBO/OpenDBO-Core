# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/_2DParticleApp.py

Python module, lovingly hand-ported from `DboClient/Tool/2DParticleEditor/2DParticleApp.cpp` (430 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Precompile
from stdafx import *  # noqa: F403 (it is fine)
from 2DParticleApp import *  # noqa: F403 (it is fine)

# Core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlCharsetPrint import *  # noqa: F403 (it is fine)
from NtlText import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)
from NtlPackImage import *  # noqa: F403 (it is fine)


# Gui
from gui_surface import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)

# Editor
from 2DParticleGlobal import *  # noqa: F403 (it is fine)
from 2DParticleEditorDoc import *  # noqa: F403 (it is fine)
from 2DParticleEditorView import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)
from InfomationPane import *  # noqa: F403 (it is fine)

# Application
from GuideManager import *  # noqa: F403 (it is fine)
from BackManager import *  # noqa: F403 (it is fine)

g_pGuiMgr: "gui.CGUIManager" = None  #/< Gui Manager


C2DParticleApplication* C2DParticleApplication.m_pInstance = None

#
# \brief NTL Application을 상속받아 Particle Editor의 알맞은 Application을 구성한다.
def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pCharset(NULL)
    m_pInstance = self

    # 배경 색깔
    m_BackgroundColor.red = 90
    m_BackgroundColor.green = 90
    m_BackgroundColor.blue = 90
    m_BackgroundColor.alpha = 0

    m_ForegroundColor.red = 255
    m_ForegroundColor.green = 255
    m_ForegroundColor.blue = 255
    m_ForegroundColor.alpha = 255

    m_pCamera = None

    m_pResMgr = None
    m_pSurMgr = None
    g_pGuiMgr = None

    m_pPbComp = None

    m_bRMouseDown = False

def __del__(self):
    m_pInstance = None

#
# \brief 하위 시스템 생성
def CreateSubSystem(self, iWidth, iHeight, zBuffer) -> "RwBool":
    NTL_FUNCTION("C2DParticleApplication::CreateSubSystem" )

    CNtlApplication.CreateSubSystem(iWidth, iHeight, zBuffer)

    # the textures of the gui and the background come from their loose files
    LinkTextureLoad( Ntl_LooseTextureRead )

    # Camera
    m_pCamera = NTL_NEW CNtlCamera
    if not m_pCamera.Create(iWidth, iHeight, zBuffer, 1., 500.):
        NTL_RETURN(False)

    # Character set
    m_pCharset = RtCharsetCreate(m_ForegroundColor, m_BackgroundColor)
    if m_pCharset == None:
        NTL_RETURN(False)

    m_pResMgr = NTL_NEW gui.CResourceManager()
    m_pSurMgr = NTL_NEW gui.CSurfaceManager( m_pResMgr )
    g_pGuiMgr = NTL_NEW gui.CGUIManager(CRectangle(0, 0, iWidth, iHeight))

    # Gui setup
    gui.CSetupGUI.Init(GetHWnd(), m_iScreenWidth, m_iScreenHeight, g_pGuiMgr, ".\\gui\\Font\\GuiFont.def", ".\\script\\metatag.htm", ".\\gui\\Font\\FlashFont.def" )

    strResFile = "gui\\"
    strResFile += PARTICLE_RESOURCE_FILE
    strSurFile = "gui\\particle\\"
    strSurFile += PARTICLE_SURFACE_FILE
    m_pResMgr.AddPage( strResFile )
    m_pSurMgr.AddPage( strSurFile )

    # Particle Box 생성
    m_pPbComp = NTL_NEW gui.CParticleBox( CRectangle( 0, 0, 0, 0 ), g_pGuiMgr, m_pSurMgr )

    # 초기화 및 Infomation에 정보 날려주기
    GetInfomationPane().SetResolution( m_iScreenWidth, m_iWindowHeight )
    GetInfomationPane().UpdateData( False )

    # Guide Line 중앙에 그리기
    GetEditorView().SetViewCenterPbOffset()

    NTL_RETURN(True)

def AttachPlugin(self) -> "RwBool":
    NTL_FUNCTION( "C2DParticleApplication::AttachPlugin" )

    NTL_RETURN(True)

def Resize(self, iWidth, iHeight, zBuffer, bRestore_from_Minimize) -> "RwBool":
    NTL_FUNCTION("C2DParticleApplication::Resize" )

    CNtlApplication.Resize(iWidth, iHeight, zBuffer, bRestore_from_Minimize)

    # 초기화 및 Infomation에 정보 날려주기
    GetInfomationPane().SetResolution( iWidth, iHeight )

    if m_pCamera != None:
        if m_pCamera.GetCamera():
            if iWidth == 0 or iHeight == 0:
                pass  # TODO(snake): port the rest of this
            else:
                rt: "RwRect" = None
                rt.x = 0
                rt.y = 0
                rt.w = iWidth
                rt.h = iHeight
                m_pCamera.SetCameraSize(rt)

                gui.CSetupGUI.Resize(iWidth, iHeight)
            NTL_RETURN(True)
        else:
            NTL_RETURN(False)

    NTL_RETURN(True)

def PreTranslateMessage(self, window, message, wParam, lParam) -> "LRESULT":
    if window != (AfxGetMainWnd()).GetActiveView().GetSafeHwnd():
        return 0

    if g_pGuiMgr:
        match message:
            case WM_RBUTTONDOWN:
                m_bRMouseDown = True
                m_nOldX = LOWORD(lParam)
                m_nOldY = HIWORD(lParam)
            break
            case WM_RBUTTONUP:
                m_bRMouseDown = False
            break
            case WM_MOUSEMOVE:
                nX = LOWORD(lParam)
                nY = HIWORD(lParam)

                # 새 좌표 - 이전 좌표
                nMovedX = nX - m_nOldX
                nMovedY = nY - m_nOldY

                # 좌표 갱신
                m_nOldX = nX
                m_nOldY = nY

                if m_bRMouseDown:
                    SetParticleBoxMoveXY( nMovedX, nMovedY )

                # 마우스 좌표 업데이트
                GetInfomationPane().SetClientMouse( nX, nY )
                GetInfomationPane().SetParticleMouse( nX - GetPBOffsetX(), nY - GetPBOffsetY() )
            break
            case _:
                break

        return g_pGuiMgr.Win32EventProc(window, message, wParam, lParam)
    else:
        return 0

def OnIdle(self) -> None:
    CNtlApplication.Update()

def OnResize(self, uiWidth, uiHeight, zBuffer) -> None:
    Resize(uiWidth, uiHeight, zBuffer, False)

def Load(self, groupname) -> None:
    if m_pPbComp:
        m_pPbComp.Load( groupname )

def Play(self, bRepeat) -> None:
    if m_pPbComp:
        m_pPbComp.Play( bRepeat )

def Update(self, fTime, fElapsedTime) -> "RwBool":
    NTL_FUNCTION("C2DParticleApplication::Update" )

    CEventTimer.KeepAlive()

    # 파티클 박스 업데이트
    m_pPbComp.Update( fElapsedTime )

    # Render
    if RwCameraClear(m_pCamera.GetCamera(), m_BackgroundColor, rwCAMERACLEARZ|rwCAMERACLEARIMAGE):
        #Ready to render scene.
        if RwCameraBeginUpdate(m_pCamera.GetCamera()):
            # 렌더링 전에 호출해줘야 한다.
            PreRender()

            # Gui
            g_GuiRenderer.ResetRender()

            # 배경 렌더링
            GetBackManager().Render()

            # Guide Line
            GetGuideManager().Render()
            GetPathManager().Render()

            # Buffer안에 있는 것들을 렌더링 한다.
            g_GuiRenderer.Render()

            if g_pGuiMgr:
                g_pGuiMgr.Show()

            # 렌더링 후에 호출
            AfterRender()

            DisplayInfo()

            RwCameraEndUpdate(RwCameraGetCurrentCamera())
        RwCameraShowRaster(m_pCamera.GetCamera(), GetHWnd(), 0)

    NTL_RETURN(True)


def Destroy(self) -> None:
    NTL_FUNCTION("CDboApplication::Destroy" )

    # 패스 매니저 리소스 제거
    CPathManager.GetInstance().Destroy()

    # 파티클 박스 해제
    NTL_DELETE(m_pPbComp)

    # Gui Managers destroy
    m_pResMgr.RemovePage( PARTICLE_RESOURCE_FILE )
    m_pSurMgr.RemovePage( PARTICLE_SURFACE_FILE )

    NTL_DELETE(m_pResMgr)
    NTL_DELETE(m_pSurMgr)
    NTL_DELETE(g_pGuiMgr)

    gui.CSetupGUI.Deinit()

    # Character set destroy
    if m_pCharset:
        RtCharsetClose()
        RwRasterDestroy(m_pCharset)
        m_pCharset = None

    # Camera destroy
    if m_pCamera:
        m_pCamera.Destroy()
        NTL_DELETE(m_pCamera)
        m_pCamera = None

    CEventListener_Win32.RemoveAll()

    UnLinkTextureLoad()

    # Application Destroy
    CNtlApplication.Destroy()

    NTL_RETURNVOID()

def DisplayInfo(self) -> None:
    caption = [None] * 256  # was RwChar[256]
    iIdx = 0

    #fps
    RsSprintf(caption, RWSTRING("FPS: %4.2f"), GetFps())
    RsCharsetPrint(m_pCharset, caption, 0, iIdx += 1, rsPRINTPOSTOPRIGHT)

def SetParticleBoxOffsetXY(self, nOffsetX, nOffsetY) -> None:
    if m_pPbComp:
        m_pPbComp.SetPosition( nOffsetX, nOffsetY )

        # GuideLine과 PathManager의 Offset 또한 수정한다.
        GetGuideManager().SetCenter( nOffsetX, nOffsetY )
        GetPathManager().RefreshOffsetData()

def SetParticleBoxMoveXY(self, nMovedX, nMovedY) -> None:
    if m_pPbComp:
        rtScreen = m_pPbComp.GetScreenRect()
        nNewX = rtScreen.left + nMovedX
        nNewY = rtScreen.top + nMovedY
        m_pPbComp.SetPosition( nNewX, nNewY )

        GetGuideManager().SetCenter( nNewX, nNewY )
        GetPathManager().RefreshOffsetData()

def GetPBOffsetX(self) -> "int":
    rect = m_pPbComp.GetPosition()

    return rect.left

def GetPBOffsetY(self) -> "int":
    rect = m_pPbComp.GetPosition()

    return rect.top

#
# \brief Rendering 전에 호출
def PreRender(self) -> None:
    RwD3D9SetTexture(None, 0)
    RwD3D9SetTexture(None, 1)

    RwD3D9SetTextureStageState (0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState (0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState (0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

    # stage 0 alpha : nada
    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

    RwRenderStateSet(rwRENDERSTATESHADEMODE, rwSHADEMODEGOURAUD)
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)
    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
    RwRenderStateGet(rwRENDERSTATESRCBLEND, (void *)&m_eSrcBlend)
    RwRenderStateGet(rwRENDERSTATEDESTBLEND, (void *)&m_eDestBlend)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

#
# \brief Rendering 후에 호출
def AfterRender(self) -> None:
    RwD3D9SetTexture(None, 0)

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)
    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, m_eSrcBlend)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, m_eDestBlend)
