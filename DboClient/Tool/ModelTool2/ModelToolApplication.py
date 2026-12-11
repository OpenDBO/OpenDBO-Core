# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/ModelToolApplication.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/ModelToolApplication.cpp` (1401 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlText import *  # noqa: F403 (it is fine)

from NtlPLSceneManagerFactory import *  # noqa: F403 (it is fine)
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)
from InputHandler import *  # noqa: F403 (it is fine)
from NtlPLCharacterParser import *  # noqa: F403 (it is fine)
from ModelToolApplication import *  # noqa: F403 (it is fine)
from NtlWorldMaterialPlugin import *  # noqa: F403 (it is fine)

from ClumpPane import *  # noqa: F403 (it is fine)
from MaterialPane import *  # noqa: F403 (it is fine)
from TreePCPane import *  # noqa: F403 (it is fine)
from AnimSetPane import *  # noqa: F403 (it is fine)
from AnimPlayPane import *  # noqa: F403 (it is fine)
from BoneEditPane import *  # noqa: F403 (it is fine)
from BBoxPane import *  # noqa: F403 (it is fine)
from LinkEffectPane import *  # noqa: F403 (it is fine)
from TreeMob import *  # noqa: F403 (it is fine)
from PropertyPane import *  # noqa: F403 (it is fine)
from TreeObjectPane import *  # noqa: F403 (it is fine)
from TreeItemPane import *  # noqa: F403 (it is fine)
from ItemViewPane import *  # noqa: F403 (it is fine)
from TreeNPCPane import *  # noqa: F403 (it is fine)
from TreeVehiclePane import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NaviMeshPane import *  # noqa: F403 (it is fine)
from VehicleViewPane import *  # noqa: F403 (it is fine)

from NtlBugTrap import *  # noqa: F403 (it is fine)

from MTCharacterInfo import *  # noqa: F403 (it is fine)
from NtlDefaultItemData import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlPLResourcePack import *  # noqa: F403 (it is fine)

# the background: where the client shows the avatar of a human in the character select, and the way
# it turns it to the camera (CLobbyStage::SetupDefaultCamerabyRace): the same backdrop as the client
STAGE_POS_X = (-350.37)
STAGE_POS_Z = (328.73)
STAGE_ANGLE_Y = (138.0)


def __init__(self):
    m_pCamera = None
    m_pCharset = None
    m_pVisualManager = None
    m_pLtAmbient = None
    m_pLtDirectional = None
    m_pCharacter = None
    m_lpDD = None
    m_pObject = None
    m_pItem = None
    m_pItemPool = None
    m_pWorldEntity = None
    m_pPLEventHandler = None


    # Obstacle Mesh�� ��� ����� ���Ƽ� �Ⱥ��̴� ��찡 �ִ�.
    # 배경 색상 설정 기능을 넣기 귀찮아서, 걍 랜덤으로 정해버린다. (그래픽팀과 협의 끝)
    srand( time( None ) )
    m_BackgroundColor.red = NtlRandomNumber(0, 255)
    m_BackgroundColor.green = NtlRandomNumber(0, 255)
    m_BackgroundColor.blue = NtlRandomNumber(0, 255)
    m_BackgroundColor.alpha = 255

    m_ForegorundColor.red = 0
    m_ForegorundColor.green = 0
    m_ForegorundColor.blue = 0
    m_ForegorundColor.alpha = 255

    m_dwPrevLMouseDownTime = 0
    m_dwPrevRMouseDownTime = 0

    m_bViewWorld = True
    m_vStagePos.x = STAGE_POS_X
    m_vStagePos.y = 0.0
    m_vStagePos.z = STAGE_POS_Z
    m_fStageAngle = STAGE_ANGLE_Y
    m_fInkThickness = DEFAULT_INK_THICKNESS
    m_clrInk.red = m_clrInk.green = m_clrInk.blue = 0
    m_clrInk.alpha = 255
    m_bInkChanged = False
    m_bViewToon = True
    m_bViewWire = False
    m_bViewHierarchy = False
    m_bViewBBox = False
    m_bHitEffect = True
    m_bFrameFix = False
    m_bEnableCameraDistAlpha = False
    m_bCameraShakeDisable = True

    GetCurrentDirectoryA(256, m_chCurrentPath)

    # the folders the tool saves its lists and scripts in, an install made of pack files has none of them
    aszToolFolder = [ MT_PATH_CHARACTER, MT_PATH_OBJECT, MT_PATH_ITEM, MT_PATH_TOOL ]
    for i in range(0, _countof(aszToolFolder)):
        strFolder = m_chCurrentPath
        strFolder += aszToolFolder[i]
        CreateFolder(strFolder.c_str())

    m_handleMouseMove = CInputHandler.GetInstance().LinkMouseMove(self, CModelToolApplication.MouseMoveHandler)

    m_v2FaceCameraPos.x = 0.0
    m_v2FaceCameraPos.y = 0.0
    m_v2FaceCameraSize.x = 128.0
    m_v2FaceCameraSize.y = 128.0

    m_eAppMode = m_ePrevAppMode = MT_MODE_NONE

def __del__(self):
    CInputHandler.GetInstance().UnLinkMouseMove(m_handleMouseMove)

def SetErrorReport(self) -> None:
    # 占쏙옙占쏙옙트占쏙옙占쏙옙 占쏙옙占쏙옙
    # BugTrap only exists for x86, as in the client
    # #ifndef _WIN64  (preprocessor? i barely know her)
    BT_SetAppName(MT_WINDOW_NAME)
    BT_SetSupportServer(_T("10.0.0.73"), 9999)
    # #endif

def CreateSubSystem(self, iWidth, iHeight, zBuffer) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    CNtlApplication.CreateSubSystem(iWidth, iHeight, zBuffer)

    # BugTrap
    SetErrorReport()


    # Open the event handler module
    RWS.CEventHandler.Open()
    RWS.CEventHandler.RegisterStreamChunkHandlers()

    API_CoreInit()
    API_PLInit()  # API_PLInit;

    GetNtlResourcePackManager().LoadPackHeader()
    GetNtlResourcePackManager().SetActiveTypeFlags(NTL_PACK_TYPE_FLAG_TEXTURE | NTL_PACK_TYPE_FLAG_OBJECT | NTL_PACK_TYPE_FLAG_TERRAIN | NTL_PACK_TYPE_FLAG_GUI | NTL_PACK_TYPE_FLAG_FLASH | NTL_PACK_TYPE_FLAG_LANGUAGE | NTL_PACK_TYPE_FLAG_TABLE | NTL_PACK_TYPE_FLAG_SCRIPT | NTL_PACK_TYPE_FLAG_PROPERTY)

    # a model saved by the tool is a loose file (PackEditor packs it), it is loaded instead of the packed one
    GetNtlResourcePackManager().SetLooseObjectFirst(True)


    m_pPLEventHandler = NTL_NEW CNtlPLEventHandler
    if not m_pPLEventHandler.Create():
        NTL_ASSERTFAIL("CNtlPLEventHandler fail")
        NTL_RETURN(False)

    LinkTextureLoad(ResourcPackTextureLoad)
    #RwBool bLoadPropertyContainer = CNtlPLPropertyContainer::GetInstance()->Load();
    bLoadPropertyContainer = bLoadPropertyContainer = CNtlPLPropertyContainer.GetInstance().LoadSerialize()

    if not bLoadPropertyContainer:
        NTL_ASSERTFAIL("Property container load fail")
        NTL_RETURN(False)


    # Camera 占쏙옙占쏙옙
    m_pCamera = NTL_NEW CNtlGameCamera()

    if not m_pCamera.Create(iWidth, iHeight, zBuffer, 1.0, 500.0):
        NTL_ASSERTFAIL("Create camera fail")
        NTL_RETURN(False)

    # Active Camera占쏙옙 占쏙옙占쏙옙占싼댐옙.
    CNtlPLGlobal.SetActiveCamera(m_pCamera.GetCamera())

    # looking at the models from where the client looks at the avatar
    m_pCamera.SetStage(m_vStagePos, m_fStageAngle)

    colorTextForeGround = [255, 255, 255, 255]
    colorTextBackGround = [0, 0, 0, 0]

    m_pCharset = RtCharsetCreate(colorTextForeGround, colorTextBackGround)
    if not m_pCharset:
        NTL_ASSERTFAIL("RtCharsetCreate fail")
        NTL_RETURN(False)

    # Visual Manager占쏙옙 占쏙옙占쏙옙占싼댐옙.
    m_pVisualManager = NTL_NEW CNtlPLVisualManager()
    if not m_pVisualManager.Create():
        NTL_ASSERTFAIL("CNtlPLVisualManager fail")
        NTL_RETURN(False)

    # Active Scene Manager占쏙옙 setting 占싼댐옙.
    CNtlPLSceneManagerFactory.ActiveSceneManager(m_pVisualManager)

    # Property Container占쏙옙 占쏙옙占쏙옙占싹곤옙, 占쏙옙占쏙옙占싶몌옙 Load 占싼댐옙.
    # if(!m_PropContainer.Load())
    # {
    # NTL_ASSERTFAIL("Property Container Load Fail!");
    # NTL_RETURN(FALSE);
    # }

    # Create a background.
    CreateWorld()

    # dummy world.
    #m_pDummyWorld = (CNtlPLDummyWorld*)m_pVisualManager->CreateEntity(PLENTITY_DUMMY_WORLD, "NULL", NULL);

    # RpWorld占쏙옙 Camea占쏙옙 Add占싼댐옙.
    RpWorldAddCamera(CNtlPLGlobal.m_pRpWorld, CNtlPLGlobal.m_RwCamera)

    # Ambient Light Create
    m_pLtAmbient = RpLightCreate(rpLIGHTAMBIENT)
    color = [0.9, 0.9, 0.9, 1.0]
    RpLightSetColor(m_pLtAmbient, color)
    RpWorldAddLight(CNtlPLGlobal.m_pRpWorld, m_pLtAmbient)

    # Directional Light Create
    m_pLtDirectional = RpLightCreate(rpLIGHTDIRECTIONAL)
    if m_pLtDirectional:
        pFrame = None  # Directional Light占쏙옙 占쏙옙占쏙옙 Frame
        RpLightSetColor(m_pLtDirectional, color)

        pFrame = RwFrameCreate()
        if pFrame:
            RwFrameRotate(pFrame, CNtlPLGlobal.m_vXAxisV3, 135.0, rwCOMBINEREPLACE)
            RwFrameRotate(pFrame, CNtlPLGlobal.m_vYAxisV3, -45.0, rwCOMBINEPOSTCONCAT)

            RpLightSetFrame(m_pLtDirectional, pFrame)
            RpWorldAddLight(CNtlPLGlobal.m_pRpWorld, m_pLtDirectional)

    m_ResoureManager.Crate()

    # �޸� ��볻���� ���ϱ� ���ؼ� DirectX7 ��ü�� �����Ѵ�.
    DirectDrawCreateEx(None, (void**)&m_lpDD, IID_IDirectDraw7, None)

    # Texture Path占쏙옙 占쏙옙占쏙옙占싼댐옙
    SetTexturePath()

    # Toon Data占쏙옙 占쏙옙占쏙옙占싼댐옙
    CMTClump.CreateCartoon()

    # Sound Manager占쏙옙 占쏙옙占쏙옙占싼댐옙.
    GetSoundManager().Init(".\\Sound\\")
    GetSoundManager().SetListenerPosition(0.0, 0.0, 0.0)

    # Face Camera占쏙옙 占쏙옙占쏙옙占싼댐옙.
    m_faceCamera.Create(FACE_CAMERA_SIZE, FACE_CAMERA_SIZE, 128, 128)

    # Item Pool占쏙옙 占쏙옙占쏙옙占싼댐옙.
    m_pItemPool = CMTItemPool()

    # 占쏙옙占쏙옙占쏙옙 占싸듸옙(占쏙옙티 占쏙옙占쏙옙占쏙옙)占쏙옙 占쏙옙占쏙옙占싼댐옙.
    GetNtlResourceManager().SetLoadScheduling(False)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION(__FUNCTION__)

    m_faceCamera.Destroy()

    CMTClump.DestroyCartoon()

    # Sound Manager
    GetSoundManager().Release()

    if m_lpDD:
        m_lpDD.Release()

    NTL_DELETE(m_pItemPool)

    # Camera Destroy
    if m_pCamera:
        m_pCamera.Destroy()
        NTL_DELETE(m_pCamera)

    frame = RpLightGetFrame(m_pLtDirectional)

    RpLightSetFrame(m_pLtDirectional, None)
    RwFrameDestroy(frame)

    RpWorldRemoveLight(CNtlPLGlobal.m_pRpWorld, m_pLtDirectional)
    RpWorldRemoveLight(CNtlPLGlobal.m_pRpWorld, m_pLtAmbient)
    RpLightDestroy(m_pLtDirectional)
    RpLightDestroy(m_pLtAmbient)


    if m_pWorldEntity:
        GetSceneManager().DeleteEntity(m_pWorldEntity)
        m_pWorldEntity = None

    m_ResoureManager.Destroy()


    # visual Manager Destroy
    if m_pVisualManager:
        m_pVisualManager.Destroy()
        NTL_DELETE(m_pVisualManager)

    m_PropContainer.Destroy()


    # Character set Destroy
    if m_pCharset:
        RtCharsetClose()
        RwRasterDestroy(m_pCharset)
        m_pCharset = None

    API_PLTerminate()

    if m_pPLEventHandler:
        m_pPLEventHandler.Destroy()
        NTL_DELETE(m_pPLEventHandler)

    API_CoreTerminate()

    # Close the event System
    RWS.CEventHandler.UnRegisterStreamChunkHandlers()
    RWS.CEventHandler.Close()

    CNtlApplication.Destroy()

    NTL_RETURNVOID()

def AttachPlugin(self) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not RpWorldPluginAttach():
        NTL_RETURN(False)

    if not RpCollisionPluginAttach():
        NTL_RETURN(False)

    if not RtAnimInitialize():
        NTL_RETURN(False)

    if not RpHAnimPluginAttach():
        NTL_RETURN(False)

    if not RpSkinPluginAttach():
        NTL_RETURN(False)

    if not RpToonPluginAttach():
        NTL_RETURN(False)

    if not RpUserDataPluginAttach():
        NTL_RETURN(False)

    if not RpIdPluginAttach():
        NTL_RETURN(False)

    if not RpMatFXPluginAttach():
        NTL_RETURN(False)

    if not RpUVAnimPluginAttach():
        NTL_RETURN(False)

    if not RpPTankPluginAttach():
        NTL_RETURN(False)

    if not RpPrtStdPluginAttach():
        NTL_RETURN(False)

    if not RpPrtAdvPluginAttach():
        NTL_RETURN(False)

    if not RpNtlAtomicPluginAttach():
        NTL_RETURN(False)

    if not NtlMatExtPluginAttach():
        NTL_RETURN(False)

    if not RpNtlWorldAttach():
        NTL_RETURN(False)

    if not RpNtlWorldMaterialPluginAttach():
        NTL_RETURN(False)

    #
    # Attach Normal Maps plug-in...
    if not RpNormMapPluginAttach():
        return False


    NTL_RETURN(True)

def Resize(self, iWidth, iHeight, zBuffer) -> "RwBool":
    NTL_FUNCTION("CDboCharacterApplication::Resize" )

    CNtlApplication.Resize(iWidth, iHeight, zBuffer,False)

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
            NTL_RETURN(True)
        else:
            NTL_RETURN(False)

    NTL_RETURN(True)

def DisplayInfo(self) -> None:
    # Clump 占쏙옙占쏙옙 표占쏙옙
    GetSafeInstance(CClumpPane).DisplayInfo(m_pCharset)

    caption = [0,]

    # FPS
    if m_bFrameFix:
        RsSprintf(caption, RWSTRING("FPS : 30.0"))
    else:
        RsSprintf(caption, RWSTRING("FPS : %4.2f"), GetFps())
    RsCharsetPrint(m_pCharset, caption, 0, 0, rsPRINTPOSTOPRIGHT)

    # 占쏙옙占쏙옙 占쌨모리몌옙 占쏙옙占싼댐옙.
    ddsCaps2: "DDSCAPS2" = None
    dwTotal: "DWORD" = None
    dwFree: "DWORD" = None
    hr: "HRESULT" = None

    ZeroMemory(ddsCaps2, len(ddsCaps2))

    ddsCaps2.dwCaps = DDSCAPS_VIDEOMEMORY | DDSCAPS_LOCALVIDMEM
    hr = m_lpDD.GetAvailableVidMem(ddsCaps2, dwTotal, dwFree)
    if FAILED(hr):
        return

    fTotalVideoMem = dwTotal / (1024.0 * 1024.0)
    fUseVideoMem = (dwTotal - dwFree) / (1024.0 * 1024.0)

    # 占시쏙옙占쏙옙 占쌨모리몌옙 占쏙옙占싼댐옙.
    MemStatus: "MEMORYSTATUSEX" = None
    MemStatus.dwLength=len(MemStatus)
    GlobalMemoryStatusEx(MemStatus)

    fTotalLocalMem = (MemStatus.ullTotalPhys / (1024.0 * 1024.0))
    fUseLocalMem = (MemStatus.ullAvailPhys / (1024.0 * 1024.0))

    RsSprintf(caption, RWSTRING("VIDEO MEM : %.2f/%.0f"), fUseVideoMem, fTotalVideoMem)
    RsCharsetPrint(m_pCharset, caption, 0 , 1, rsPRINTPOSTOPRIGHT)
    RsSprintf(caption, RWSTRING("LOCAL MEM : %.2f/%.0f"), fUseLocalMem, fTotalLocalMem)
    RsCharsetPrint(m_pCharset, caption, 0, 2, rsPRINTPOSTOPRIGHT)

    # 카메라와 현재 모델 위치(0,0,0)과의 거리를 표시한다.
    if m_pCamera:
        pFrame = RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)
        vPosCamera = *RwMatrixGetPos(RwFrameGetMatrix(pFrame))
        vDist = vPosCamera - m_vStagePos
        fDist = RwV3dLength(vDist)
        RsSprintf(caption, RWSTRING("Camera Distance : %.2f"), fDist)
        RsCharsetPrint(m_pCharset, caption, 0, 1, rsPRINTPOSBOTTOMLEFT)

def Update(self, fTime, fElapsedTime) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    # Frame 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙.
    fTimeFrameFix = 0.0

    if m_bFrameFix:
        fTimeFrameFix += fElapsedTime

        if fTimeFrameFix < (1.0 / FRAME_FIX_FPS):
            return False
        else:
            fElapsedTime += fTimeFrameFix
            fTimeFrameFix = 0.0

    # input process
    API_CoreUpdate(fElapsedTime)

    # World Update
    if m_pWorldEntity:
        fHeight = 0.0
        vPos = m_vStagePos
        GetSceneManager().GetWorldHeight(vPos, fHeight, None)
        vPos.y = fHeight
        m_pWorldEntity.SetPlayerPosition(vPos)

        # the ground is not at 0 in every world: under it the terrain is not drawn
        UpdateStageHeight(fHeight)


    if RwCameraClear(m_pCamera.GetCamera(), m_BackgroundColor, rwCAMERACLEARZ | rwCAMERACLEARIMAGE):
        if m_pCamera:
            m_pCamera.Update(fElapsedTime)

        #Ready to Render Scene
        if RwCameraBeginUpdate(m_pCamera.GetCamera()):
            if m_pVisualManager:
                m_pVisualManager.Update(fElapsedTime)
                m_pVisualManager.Render()

            if m_eAppMode == MT_MODE_OBJECT:
                if m_pObject:
                    m_pObject.Update(fElapsedTime)

                    m_pObject.UpdateFadeSystem()

                    # Atomic BB
                    GetSafeInstance(CClumpPane).Render()

                    # Render BBox
                    if m_bViewBBox:
                        m_pObject.RenderBBox()

                    if m_bViewWire:
                        m_pObject.RenderWireFrame()

                    GetSafeInstance(CNaviMeshPane).Render()
            elif m_eAppMode == MT_MODE_ITEM:
                # Atomic BB
                GetSafeInstance(CClumpPane).Render()
            elif m_eAppMode == MT_MODE_PC or m_eAppMode == MT_MODE_MOB or m_eAppMode == MT_MODE_NPC or m_eAppMode == MT_MODE_VEHICLE:

                if m_pCharacter:
                    # SlowTime Effect占쏙옙 占쏙옙占쌔쇽옙 Time占쏙옙 占쏙옙占쏙옙占싼댐옙.
                    fWeightElapsed = fElapsedTime

                    if m_pCharacter.GetFlags() & NTL_PLEFLAG_WEIGHT_ELAPSED_TIME:
                        fWeightElapsed = m_pCharacter.GetWeightElapsedTime() * fElapsedTime

                    m_pCharacter.Update(fWeightElapsed)
                    m_pCharacter.Render()

                    # Wireframe 표占쏙옙
                    if m_bViewWire:
                        m_pCharacter.RenderWireFrame()

                    # Hierarchy 표占쏙옙
                    if m_bViewHierarchy:
                        m_pCharacter.RenderHierarchy()

                    # 캐占쏙옙占쏙옙 BBox 표占쏙옙
                    if m_bViewBBox:
                        m_pCharacter.RenderAnimBBox()

                    # Atomic BB
                    GetSafeInstance(CClumpPane).Render()

                    if m_eAppMode == MT_MODE_PC:
                        # Face Camera 占쏙옙占쏙옙占쏙옙
                        m_faceCamera.Render(m_pCamera.GetCamera(), m_v2FaceCameraPos, m_v2FaceCameraSize)

                    m_pCharacter.DisplayInfo(m_pCharset)

            # Render Complete
            RwCameraEndUpdate(m_pCamera.GetCamera())

        # Camera Filter Update
        m_pCamera.UpdateBlurFilter()
        m_pCamera.UpdateMotionBlur(fElapsedTime)

        if m_pCamera.MainCameraBeginUpdate(fElapsedTime):
            # 占쏙옙占쏙옙 효占쏙옙占쏙옙 占싫먹댐옙 占쏙옙占쏙옙 占쏙옙占썩에占쏙옙 占쌓몌옙占쏙옙.

            # ȭ�鿡 ���� ǥ��
            DisplayInfo()

            m_pCamera.MainCameraEndUpdate()

        m_pCamera.CameraShowRaster(GetHWnd(), 0)


    # Face Camera Render
    if m_eAppMode == MT_MODE_PC:
        if m_pCharacter and m_pCharacter.GetProperty():
            # Face Camera Update
            m_faceCamera.RenderTexture(m_pCharacter)

    # 占쌍니몌옙占싱쇽옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙트
    GetSafeInstance(CAnimPlayPane).Update()

    NTL_RETURN(True)

def WndProc(self, window, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_KEYDOWN:
            if wParam == VK_SPACE:
                GetSafeInstance(CAnimPlayPane).ChangeAnimPlay()
                #m_pMovie->Restart();
        CInputHandler.GetInstance().KeyDownHandler(wParam, GET_KEY_REPEAT(lParam))
        break
        case WM_KEYUP:
            CInputHandler.GetInstance().KeyUpHandler(wParam, GET_KEY_REPEAT(lParam))
        break
        case WM_LBUTTONDOWN:
            SetCapture(window)
        CInputHandler.GetInstance().MouseDownHandler(wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), MOUSE_LBTN, False )
        m_dwPrevLMouseDownTime = timeGetTime()
        break
        case WM_LBUTTONUP:
            CInputHandler.GetInstance().MouseUpHandler(wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), MOUSE_LBTN, timeGetTime() - m_dwPrevLMouseDownTime)
        ReleaseCapture()
        break
        case WM_RBUTTONDOWN:
            SetCapture(window)
        CInputHandler.GetInstance().MouseDownHandler(wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), MOUSE_RBTN, False)
        m_dwPrevRMouseDownTime = timeGetTime()
        break
        case WM_RBUTTONUP:
            CInputHandler.GetInstance().MouseUpHandler(wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), MOUSE_RBTN, timeGetTime() - m_dwPrevRMouseDownTime)
        ReleaseCapture()
        break
        case WM_LBUTTONDBLCLK:
            CInputHandler.GetInstance().MouseDownHandler(wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), MOUSE_LBTN, True)
        break
        case WM_RBUTTONDBLCLK:
            CInputHandler.GetInstance().MouseDownHandler(wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), MOUSE_RBTN, True)
        break
        case WM_MBUTTONDOWN:
            SetCapture(window)
        CInputHandler.GetInstance().MouseDownHandler(wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), MOUSE_MBTN, False)
        m_dwPrevRMouseDownTime = timeGetTime()
        break
        case WM_MBUTTONUP:
            CInputHandler.GetInstance().MouseUpHandler(wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), MOUSE_MBTN, timeGetTime() - m_dwPrevRMouseDownTime)
        ReleaseCapture()
        break
        case WM_MOUSEWHEEL:
            CInputHandler.GetInstance().MouseWheelHandler(LOWORD(wParam), HIWORD(wParam), GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam))
        break
        case WM_MOUSEMOVE:
            CInputHandler.GetInstance().MouseMoveHandler(wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam))
        break

        case _:
            break

    # Bone Edit占쏙옙 占쏙옙占쏙옙 占싸븝옙
    msg: "MSG" = None
    msg.hwnd = window
    msg.message = message
    msg.lParam = lParam
    msg.wParam = wParam

    GetSafeInstance(CBoneEditPane).PreTranslateMessage(msg)

    return True

def ToStage(self, vPos) -> "RwV3d":
    # turned the way the models face, from their foot
    matRotate: "RwMatrix" = None
    RwMatrixRotate(matRotate, CNtlPLGlobal.m_vYAxisV3, m_fStageAngle, rwCOMBINEREPLACE)

    vStage: "RwV3d" = None
    RwV3dTransformVector(vStage, vPos, matRotate)
    vStage.x += m_vStagePos.x
    vStage.y += m_vStagePos.y
    vStage.z += m_vStagePos.z
    return vStage

def SetToonInk(self, fThickness, color) -> None:
    m_fInkThickness = fThickness
    m_clrInk = color
    m_bInkChanged = True

    # the clumps opened in the clump pane share one ink, every character has its own
    CMTClump.SetToonThickness(fThickness)
    CMTClump.SetToonInkColor(color)

    if m_pCharacter:
        m_pCharacter.SetInkThickness(fThickness)
        m_pCharacter.SetInkColor(color.red, color.green, color.blue)

def GetStageMatrix(self, vOffset) -> "RwMatrix":
    mat: "RwMatrix" = None
    RwMatrixRotate(mat, CNtlPLGlobal.m_vYAxisV3, m_fStageAngle, rwCOMBINEREPLACE)

    vPos = ToStage(vOffset)
    RwMatrixTranslate(mat, vPos, rwCOMBINEPOSTCONCAT)
    return mat

def UpdateStageHeight(self, fHeight) -> None:
    # the fields come in over the first frames: the height settles then
    if fabs(fHeight - m_vStagePos.y) < 0.01:
        return

    fDelta = fHeight - m_vStagePos.y
    m_vStagePos.y = fHeight

    # the models on screen go up or down with the ground
    if m_pCharacter:
        vPos = m_pCharacter.GetPosition()
        vPos.y += fDelta
        m_pCharacter.SetPosition(vPos)

    if m_pObject:
        vPos = m_pObject.GetPosition()
        vPos.y += fDelta
        m_pObject.SetPosition(vPos)

    if m_pItem and m_eAppMode == MT_MODE_ITEM:
        mat = GetStageMatrix(m_pItem.GetSubWeaponOffset())
        m_pItem.SetMatrix(mat)

    if m_pCamera:
        m_pCamera.SetStage(m_vStagePos, m_fStageAngle)

def CreateWorld(self) -> "RwBool":
    # set texture folder path
    _getcwd(dGET_WORLD_PARAM().CurWorkingFolderName, 256)
    strcpy(dGET_WORLD_PARAM().CurDefaultTexPath, dGET_WORLD_PARAM().CurWorkingFolderName)
    strcat(dGET_WORLD_PARAM().CurDefaultTexPath, "\\texture\\ntlwe\\")

    # set mesh folder path
    strcpy(dGET_WORLD_PARAM().WorldProjectFolderName, dGET_WORLD_PARAM().CurWorkingFolderName)
    strcat(dGET_WORLD_PARAM().WorldProjectFolderName, "\\world\\dbo_select_character\\")
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)


    # create a global world param
    if FILE* pFile = fopen("#######.gwp", "rb"):
        LoadFileWorldState(dGET_WORLD_PARAM(), pFile)
        fclose(pFile)

        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
            pass  # TODO(snake): port the rest of this
        else:
            acTemp = [None] * 256  # was char[256]
            sprintf_s(acTemp, 256, "unsupported version : world(%s), tool(%s)", dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION)
            .AfxMessageBox(acTemp, MB_OK)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    m_pWorldEntity = CNtlPLWorldEntity(GetSceneManager().CreateEntity(PLENTITY_WORLD, "NtlWorld"))
    if not m_pWorldEntity:
        return False

    vWorldPos = m_vStagePos
    m_pWorldEntity.CreateWorld(vWorldPos)

    #m_pWorld = m_pWorldEntity->GetWorld();
    GetSceneManager().GetFog().Switch()

    return True

def SetEditChar(self, pCharacter) -> None:
    if m_pCharacter and m_pCharacter != pCharacter:
        m_pCharacter.SetVisible(False)

    if pCharacter:
        pCharacter.SetVisible(True)
        if m_pObject:
            m_pObject.SetVisible(False)

        if m_pItem:
            m_pItem.SetVisible(False)

    m_pCharacter = pCharacter

    # where the client shows the avatar, facing the camera the same way
    if pCharacter:
        pCharacter.SetPosition(m_vStagePos)
        pCharacter.SetAngleY(m_fStageAngle)

        if m_bInkChanged:
            pCharacter.SetInkThickness(m_fInkThickness)
            pCharacter.SetInkColor(m_clrInk.red, m_clrInk.green, m_clrInk.blue)

    match m_eAppMode:
        case MT_MODE_CLUMP:
            if pCharacter:
                GetSafeInstance(CMaterialPane).SetClump(pCharacter.GetClumpInfo())
        else:
            GetSafeInstance(CMaterialPane).SetClump(None)

        GetSafeInstance(CTreePCPane).SetModel(None)
        GetSafeInstance(CTreeMobPane).SetModel(None)
        GetSafeInstance(CTreeNPCPane).SetModel(None)
        GetSafeInstance(CAnimSetPane).SetModel(None)
        GetSafeInstance(CBoneEditPane).SetModel(None)
        GetSafeInstance(CBBoxPane).SetModel(None)
        GetSafeInstance(CAnimPlayPane).SetAnimData(None, None)
        GetSafeInstance(CPropertyPane).SetEvent(None, None)
        GetSafeInstance(CTreeObjectPane).SetObject(None)
        GetSafeInstance(CTreeItemPane).SetItem(None)
        GetSafeInstance(CLinkEffectPane).SetCharacter(None)
        GetSafeInstance(CItemViewPane).SetCharacter(None)
        GetSafeInstance(CNaviMeshPane).SetObject(None)
        break
        case MT_MODE_VEHICLE:
            GetSafeInstance(CVehicleViewPane).SetVehicle(pCharacter)
        case MT_MODE_PC:
            case MT_MODE_MOB:
                case MT_MODE_NPC:
                    if pCharacter:
                        GetSafeInstance(CClumpPane).SetClump(pCharacter.GetClumpInfo())
                        GetSafeInstance(CMaterialPane).SetClump(pCharacter.GetClumpInfo())
        else:
            GetSafeInstance(CClumpPane).SetClump(None)
            GetSafeInstance(CMaterialPane).SetClump(None)
        GetSafeInstance(CAnimSetPane).SetModel(pCharacter)
        GetSafeInstance(CBoneEditPane).SetModel(pCharacter)
        GetSafeInstance(CBBoxPane).SetModel(pCharacter)
        GetSafeInstance(CPropertyPane).SetEvent(None)
        GetSafeInstance(CPropertyPane).SetCharacter(pCharacter)
        GetSafeInstance(CTreeObjectPane).SetObject(None)
        GetSafeInstance(CTreeItemPane).SetItem(None)
        GetSafeInstance(CLinkEffectPane).SetCharacter(pCharacter)
        GetSafeInstance(CItemViewPane).SetCharacter(pCharacter)
        GetSafeInstance(CNaviMeshPane).SetObject(None)
        break

    # Camera Distance
    if pCharacter:
        UpdateCameraDistance(pCharacter.GetClumpInfo())


        # Face Camera Update
        if pCharacter.GetProperty():
            UpdateFaceCamera(pCharacter.GetProperty().GetFaceCameraPos(), pCharacter.GetProperty().GetFaceCameraLookAt())

def SetEditObject(self, pObject) -> None:

    if m_pObject and m_pObject != pObject:
        m_pObject.SetVisible(False)

    if pObject:
        pObject.SetVisible(True)

        if m_pCharacter:
            m_pCharacter.SetVisible(False)

        if m_pItem:
            m_pItem.SetVisible(False)

    m_pObject = pObject

    if pObject:
        pObject.SetPosition(m_vStagePos)
        pObject.SetRotate(0.0, m_fStageAngle, 0.0)

    match m_eAppMode:
        case MT_MODE_OBJECT:
            if pObject:
                GetSafeInstance(CClumpPane).SetClump(pObject.GetClumpInfo())
                GetSafeInstance(CMaterialPane).SetClump(pObject.GetClumpInfo())
        else:
            GetSafeInstance(CClumpPane).SetClump(None)
            GetSafeInstance(CMaterialPane).SetClump(None)

        GetSafeInstance(CTreePCPane).SetModel(None)
        GetSafeInstance(CTreeMobPane).SetModel(None)
        GetSafeInstance(CTreeItemPane).SetItem(None)
        GetSafeInstance(CAnimSetPane).SetModel(pObject)
        GetSafeInstance(CBoneEditPane).SetModel(None)
        GetSafeInstance(CBBoxPane).SetModel(None)
        GetSafeInstance(CAnimPlayPane).SetAnimData(None, None)
        GetSafeInstance(CPropertyPane).SetEvent(None)
        GetSafeInstance(CPropertyPane).SetObject(pObject)
        GetSafeInstance(CLinkEffectPane).SetObject(pObject)
        GetSafeInstance(CItemViewPane).SetCharacter(None)
        GetSafeInstance(CNaviMeshPane).SetObject(pObject)

        break

    # Camera Distance
    if pObject:
        UpdateCameraDistance(pObject.GetClumpInfo())

def SetEditItem(self, pItem) -> None:
    if m_pItem and m_pItem != pItem:
        m_pItem.SetVisible(False)

    m_pItem = pItem

    match m_eAppMode:
        case MT_MODE_ITEM:
            if pItem:
                # an item shown alone stands at its attach offset from the stage
                mat = GetStageMatrix(pItem.GetSubWeaponOffset())
                pItem.SetMatrix(mat)

                GetSafeInstance(CClumpPane).SetClump(pItem.GetClumpInfo())
                GetSafeInstance(CMaterialPane).SetClump(pItem.GetClumpInfo())
        else:
            GetSafeInstance(CClumpPane).SetClump(None)
            GetSafeInstance(CMaterialPane).SetClump(None)

        GetSafeInstance(CTreePCPane).SetModel(None)
        GetSafeInstance(CTreeMobPane).SetModel(None)
        GetSafeInstance(CTreeObjectPane).SetObject(None)
        GetSafeInstance(CAnimSetPane).SetModel(pItem)
        GetSafeInstance(CBoneEditPane).SetModel(None)
        GetSafeInstance(CBBoxPane).SetModel(None)
        GetSafeInstance(CAnimPlayPane).SetAnimData(None, None)
        GetSafeInstance(CPropertyPane).SetEvent(None)
        GetSafeInstance(CPropertyPane).SetItem(pItem)
        GetSafeInstance(CLinkEffectPane).SetItem(pItem)
        GetSafeInstance(CItemViewPane).SetCharacter(None)
        GetSafeInstance(CNaviMeshPane).SetObject(None)
        break

    if pItem:
        if m_pCharacter:
            m_pCharacter.SetVisible(False)
            m_pCharacter = None

        if m_pObject:
            m_pObject.SetVisible(False)
            m_pObject = None

        pItem.SetVisible(True)


    # Camera Distance
    if pItem:
        UpdateCameraDistance(pItem.GetClumpInfo())

def SetDataChanged(self) -> None:
    match m_eAppMode:
        case MT_MODE_PC:
            if not m_pCharacter:
                return
        GetSafeInstance(CTreePCPane).OnDataChanged()
        break
        case MT_MODE_NPC:
            if not m_pCharacter:
                return
        GetSafeInstance(CTreeNPCPane).OnDataChanged()
        break
        case MT_MODE_MOB:
            if not m_pCharacter:
                return
        GetSafeInstance(CTreeMobPane).OnDataChanged()
        break
        case MT_MODE_ITEM:
            if not m_pItem:
                return
        GetSafeInstance(CTreeItemPane).OnDataChanged()
        break
        case MT_MODE_OBJECT:
            if not m_pObject:
                return
        GetSafeInstance(CTreeObjectPane).OnDataChanged()
        break
        case MT_MODE_VEHICLE:
            if not m_pCharacter:
                return
        GetSafeInstance(CTreeVehiclePane).OnDataChanged()
        break

def MouseMoveHandler(self, uiMouseData) -> "int":
    pData = uiMouseData
    if pData.uiFlags & MK_RBUTTON:
        if m_eAppMode == MT_MODE_PC or m_eAppMode == MT_MODE_NPC or m_eAppMode == MT_MODE_MOB or m_eAppMode == MT_MODE_VEHICLE:
            if not m_pCharacter:
                return True

            fOffset = 5.0
            if pData.iPosX > m_vOldMousePos.x:
                fAngleY = m_pCharacter.GetAngleY()
                fAngleY += fOffset
                m_pCharacter.SetAngleY(fAngleY)
            elif pData.iPosX < m_vOldMousePos.x:
                fAngleY = m_pCharacter.GetAngleY()
                fAngleY -= fOffset
                m_pCharacter.SetAngleY(fAngleY)


            m_vOldMousePos.x = pData.iPosX
            m_vOldMousePos.y = pData.iPosY
        elif m_eAppMode == MT_MODE_OBJECT:
            if not m_pObject:
                return True

            vRot = *m_pObject.GetRotate()
            if pData.iPosX > m_vOldMousePos.x:
                vRot.y += 8.0
                m_pObject.SetRotate(vRot.x, vRot.y, vRot.z)
            elif pData.iPosX < m_vOldMousePos.x:
                vRot.y -= 8.0
                m_pObject.SetRotate(vRot.x, vRot.y, vRot.z)
            m_vOldMousePos.x = pData.iPosX
            m_vOldMousePos.y = pData.iPosY
    return True

def MouseDownHandler(self, uiMouseData) -> "int":
    return True

def MouseUpHandler(self, uiMouseData) -> "int":
    return True

def SilhouetteOnAtomicCallBack(atomic, __RWUNUSED__) -> "RpAtomic":
    toonGeo = RpToonGeometryGetToonGeo(RpAtomicGetGeometry(atomic))
    if toonGeo:
        RpToonAtomicEnable(atomic)

    return atomic

def SilhouetteAtomicSetRenderCallBack(atomic, data) -> "RpAtomic":
    renderCallback = data

    RpAtomicSetRenderCallBack(atomic, renderCallback)

    return atomic

def SilhouetteOnClumpCallBack(clump, __RWUNUSED__) -> "RpClump":
    RpClumpForAllAtomics(clump, SilhouetteOnAtomicCallBack, None)

    return clump

def SilhouetteClumpSetRenderCallBack(clump, data) -> "RpClump":
    RpClumpForAllAtomics(clump, SilhouetteAtomicSetRenderCallBack, data)

    return clump

def SetToonView(self, bView) -> None:
    if m_bViewToon == bView or not CNtlPLGlobal.m_pRpWorld:
        return

    m_bViewToon = bView

    match m_eAppMode:
        case MT_MODE_PC:
            case MT_MODE_MOB:
                case MT_MODE_NPC:
                    case MT_MODE_VEHICLE:
                        if m_pCharacter:
                            m_pCharacter.GetClumpInfo().SetViewEdge(bView)
        break
        case MT_MODE_OBJECT:
            break
        case MT_MODE_CLUMP:
            break

def SetTexturePath(self) -> None:
    ZeroMemory(m_strTexturePath, len(m_strTexturePath))

    strcat_s(m_strTexturePath, ".\\Texture\\Character\\;")
    strcat_s(m_strTexturePath, ".\\Texture\\Object\\;")
    strcat_s(m_strTexturePath, ".\\Texture\\Item\\;")
    strcat_s(m_strTexturePath, ".\\tool\\ToolShareData\\NaviTexture\\;")


def GetTexturePath(self) -> "char":
    .SetCurrentDirectoryA(m_chCurrentPath)

    return m_strTexturePath

def UpdateCameraDistance(self, pMTClump) -> None:
    if not pMTClump or not m_pCamera:
        return

    fDistance = __max(pMTClump.GetMaxWidthHeight() * 2.0, 2.5)
    m_pCamera.SetDistance(fDistance)

def UpdateFaceCamera(self, vPos, vLookAt) -> None:
    m_faceCamera.SetCameraPosition(vPos, vLookAt)


# File loader callback.
#GFile* GFxLoader_FileOpenCallback(const char* ppathOrUrl)
#{
#    return new GSysFile(ppathOrUrl);
#}




def SetItemGrade(self, eGrade) -> None:
    if m_eAppMode == MT_MODE_ITEM:
        if m_pItem:
            m_pItem.SetUpgradeEffect(eGrade)
    elif m_eAppMode == MT_MODE_PC:
        if m_pCharacter:
            m_pCharacter.SetItemGradeEffect(eGrade)
def SetEnableGlowFilter(self, bEnable) -> None:
    if not m_pCamera:
        return

    if bEnable:
        m_pCamera.SetPostEffectFilters(POST_EFFECT_FILTER_HDR)
    else:
        m_pCamera.SetPostEffectFilters(POST_EFFECT_FILTER_NONE)


def GetEnableGlowFilter(self) -> "RwBool":
    if not m_pCamera:
        return False

    byCameraFilter = m_pCamera.GetPostEffectFilters()
    if byCameraFilter == POST_EFFECT_FILTER_HDR:
        return True
    else:
        return False

def SetEnableBlurFilter(self, bEnable) -> None:
    if not m_pCamera:
        return

    m_pCamera.SetEnableBlur(bEnable)

def GetEnableBlurFilter(self) -> "RwBool":
    if not m_pCamera:
        return False

    return m_pCamera.GetEnableBlur()

def SetEnableFrameFix(self, bEnable) -> None:
    m_bFrameFix = bEnable

def GetEnableFrameFix(self) -> "RwBool":
    return m_bFrameFix

def SetWorldView(self, bView) -> None:
    m_bViewWorld = bView

    # 占쏙옙占쏙옙占쏙옙 占쏙옙카占싱몌옙 占쏙옙占쏙옙 占쏙옙占쌔댐옙.
    CNtlPLGlobal.m_bWorldTerrainVisible = bView
    CNtlPLGlobal.m_bWorldSkyVisible = bView
