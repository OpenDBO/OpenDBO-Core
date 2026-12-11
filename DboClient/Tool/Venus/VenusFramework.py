# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusFramework.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/VenusFramework.cpp` (944 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	VenusFramework.cpp
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by NTL-inc CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from StdAfx import *  # noqa: F403 (it is fine)
from ..venusframework import *  # noqa: F403 (it is fine)

from NtlEffectSystemFreeList import *  # noqa: F403 (it is fine)

from NtlEventQueue import *  # noqa: F403 (it is fine)

from StatusBarDialog import *  # noqa: F403 (it is fine)

from VenusCamera import *  # noqa: F403 (it is fine)
from VenusConfig import *  # noqa: F403 (it is fine)

from ..venuspropertycontainer import *  # noqa: F403 (it is fine)
from ..venusvisualmanager import *  # noqa: F403 (it is fine)
from ..stringmanager import *  # noqa: F403 (it is fine)

from VenusPlayerEventManager import *  # noqa: F403 (it is fine)

from VenusAPI import *  # noqa: F403 (it is fine)
from ..venusgrid import *  # noqa: F403 (it is fine)

import rppvs  # surely this is on PyPI
import rpltmap  # surely this is on PyPI

from VenusFrame import *  # noqa: F403 (it is fine)
from MeshLayer import *  # noqa: F403 (it is fine)
from EventLayer import *  # noqa: F403 (it is fine)
from TextureLayer import *  # noqa: F403 (it is fine)

import direct  # surely this is on PyPI
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlText import *  # noqa: F403 (it is fine)
from VenusDefine import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlPLEntityFreeList import *  # noqa: F403 (it is fine)
from ntlworldplugin import *  # noqa: F403 (it is fine)
from NtlWorldMaterialPlugin import *  # noqa: F403 (it is fine)
from NtlCoreApi import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPlSun import *  # noqa: F403 (it is fine)
from NtlPLResourceScheduling import *  # noqa: F403 (it is fine)
from NtlInstanceMeshSystem import *  # noqa: F403 (it is fine)
from Manipulator import *  # noqa: F403 (it is fine)

from NtlPLResourcePack import *  # noqa: F403 (it is fine)


def __init__(self):
    m_fAutoSaveTime = 0.

    m_BackgroundColor.red =150
    m_BackgroundColor.green =150
    m_BackgroundColor.blue =150
    m_BackgroundColor.alpha =255

    m_ForegroundColor.red = 255
    m_ForegroundColor.green = 255
    m_ForegroundColor.blue = 0
    m_ForegroundColor.alpha = 255

    m_pCharset = None

    m_pWorld = None
    m_pWorldEntity = None
    m_pAmbientLight = None
    m_pMainLight = None

    m_pEffectClump = None
    m_pDecalTestObject = None

    m_bSelectMode = False
    m_bFrameFix = False
    m_fTimeFrameFix = 0.0

    m_pSun = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

#------------------------------------------------------------------
#	FuncName	: Destroy
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetInstance(self) -> "CVenusFramework":
    framework: "CVenusFramework" = None
    return framework

#------------------------------------------------------------------
#	FuncName	: Destroy
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Destroy(self) -> None:
    #	m_LightningController.DeleteData();

    # Sound Manager
    GetSoundManager().Release()

    if m_pToonData:
        RpToonPaintDestroy(m_pToonData.pToonPaint)
        RpToonInkDestroy(m_pToonData.pToonInk)
        CNtlPLResourceManager.GetInstance().UnLoadTexture(m_pToonData.pTexture)
        NTL_DELETE(m_pToonData)

    if m_pCharset:
        RtCharsetClose()
        RwRasterDestroy(m_pCharset)
        m_pCharset = None

    if m_pEffectClump != None:
        RpClumpDestroy(m_pEffectClump)
        m_pEffectClump = None

    if m_pAmbientLight != None:
        RpWorldRemoveLight(m_pWorld, m_pAmbientLight)
        RpLightDestroy(m_pAmbientLight)
        m_pAmbientLight = None

    if m_pMainLight != None:
        RpWorldRemoveLight(m_pWorld, m_pMainLight)

        pFrame = RpLightGetFrame(m_pMainLight)
        RpLightSetFrame(m_pMainLight, None)
        RwFrameDestroy(pFrame)

        RpLightDestroy(m_pMainLight)
        m_pMainLight = None

    CVenusGrid.GetInstance().Destroy()
    CVenusCamera.GetInstance().Destroy()


    CStringManager.GetInstance().Delete()

    if m_pWorldEntity:
        GetSceneManager().DeleteEntity(m_pWorldEntity)
        m_pWorldEntity = None

    CVenusVisualManager.GetInstance().Destroy()
    CVenusPropertyContainer.GetInstance().Destroy()

    VENUS_PLTerminate()

    if m_pPLEventHandler:
        m_pPLEventHandler.Destroy()
        NTL_DELETE(m_pPLEventHandler)

    GetSoundManager().Release()

    API_CoreTerminate()

    # Close the event system
    RWS.CEventHandler.UnRegisterStreamChunkHandlers()
    RWS.CEventHandler.Close ()

    CNtlApplication.Destroy()


#------------------------------------------------------------------
#	FuncName	: CreateSubSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def AttachPlugin(self) -> "RwBool":

    if not RpWorldPluginAttach():
        NTL_RETURN(False)

    # the world sectors and the objects of the world use the PVS and lightmap plugins: attached as in the client,
    # or their data is written where no plugin space was registered and corrupts the materials
    if not RpPVSPluginAttach():
        NTL_RETURN(False)

    if not RpCollisionPluginAttach():
        NTL_RETURN(False)

    if not RtAnimInitialize():
        NTL_RETURN(False)

    if not RpLtMapPluginAttach():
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

    # woody1019
    if not RpNtlWorldAttach():
        NTL_RETURN(False)

    if not RpNtlWorldMaterialPluginAttach():
        NTL_RETURN(False)


    return True

def SetErrorReport(self) -> None:
    # 버그트랩용 설정
    # BugTrap only exists for x86, as in the client
    # #ifndef _WIN64  (preprocessor? i barely know her)
    BT_SetAppName(VERSION_VENUS)
    BT_SetSupportServer(_T("211.169.249.71"), 9999)
    BT_SetFlags(BTF_DETAILEDMODE)
    # #endif

def CreateSubSystem(self, iWidth, iHeight, bZBuffer) -> "RwBool":
    # Bug Trap Setting
    SetErrorReport()

    CNtlApplication.CreateSubSystem(iWidth, iHeight, bZBuffer)

    CStringManager.GetInstance().Create("TOOL\\VenusData\\String.txt")

    # Open the event handler module
    RWS.CEventHandler.Open()
    RWS.CEventHandler.RegisterStreamChunkHandlers()

    API_CoreInit()

    VENUS_PLInit()

    GetNtlResourcePackManager().LoadPackHeader()
    GetNtlResourcePackManager().SetActiveTypeFlags(NTL_PACK_TYPE_FLAG_TEXTURE | NTL_PACK_TYPE_FLAG_OBJECT | NTL_PACK_TYPE_FLAG_TERRAIN | NTL_PACK_TYPE_FLAG_GUI | NTL_PACK_TYPE_FLAG_FLASH | NTL_PACK_TYPE_FLAG_LANGUAGE | NTL_PACK_TYPE_FLAG_TABLE | NTL_PACK_TYPE_FLAG_SCRIPT | NTL_PACK_TYPE_FLAG_PROPERTY)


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

    # Active Scene Manager를 Setting한다.
    CNtlPLSceneManagerFactory.ActiveSceneManager(CVenusVisualManager.GetInstance())

    # Property Container를 생성하고, 데이터를 Load 한다.
    if not CVenusPropertyContainer.GetInstance().LoadSerialize():
        NTL_ASSERTFAIL("Property Container Load Fail!")
        NTL_RETURN(False)

    # World를 생성한다.
    # the lights and the camera live in the world: without one there is nothing to edit in
    if not CreateWorld() or m_pWorld == None:
        AfxMessageBox("The world could not be created: check the WORLD path in TOOL\\VenusData\\Config.txt.", MB_ICONERROR)
        NTL_RETURN(False)
    ShowTerrain(CVenusConfig.GetInstance().m_bShowTerrain)

    # Light
    m_pAmbientLight = RpLightCreate(rpLIGHTAMBIENT)
    if m_pAmbientLight:
        UpdateAmbient()
        RpWorldAddLight(m_pWorld, m_pAmbientLight)
    # Light
    CreateMainLight()

    CVenusCamera.GetInstance().Create(iWidth, iHeight, bZBuffer)
    CVenusCamera.GetInstance().InitViewMatrix()
    CVenusGrid.GetInstance().Create()

    m_pCharset = RtCharsetCreate(m_ForegroundColor, m_BackgroundColor)
    if m_pCharset == None:
        return False

    # rectangle vertex setting
    recipCameraZ = 1.0 / RwCameraGetNearClipPlane(CVenusCamera.GetInstance().GetCamera())
    for i in range(0, RECTANGLE_VERTEX_COUNT):
        RwIm2DVertexSetScreenZ(m_RectangleVertex[i], RwIm2DGetNearScreenZ())
        RwIm2DVertexSetRecipCameraZ(m_RectangleVertex[i], recipCameraZ)
        m_RectangleVertex[i].emissiveColor = D3DCOLOR_ARGB(255, 255, 255, 0)

    SetPauseVertex()

    # Sound Manager를 생성한다.
    #std::string strSoundPath = ".\\";
    #strSoundPath += CVenusConfig::GetInstance().m_strSoundPath;
    #strSoundPath += "\\";

    GetSoundManager().Init(".\\Sound\\")  # 강제 세팅
    GetSoundManager().SetListenerPosition(0.0, 0.0, 0.0)

    strTitleName: "CString" = None
    strTitleName.Format( "%s [ %s ]", CVenusConfig.GetInstance().m_strAppName, "Noname")
    AfxGetMainWnd().SetWindowText(strTitleName)

    return True

def CreateMainLight(self) -> "RpLight":
    if m_pMainLight != None:
        RpWorldRemoveLight(m_pWorld, m_pMainLight)

        pFrame = RpLightGetFrame(m_pMainLight)
        RpLightSetFrame(m_pMainLight, None)
        RwFrameDestroy(pFrame)

        RpLightDestroy(m_pMainLight)
        m_pMainLight = None

    m_pMainLight = RpLightCreate(CVenusConfig.GetInstance().m_nLightType)
    UpdateMainLight()

    pFrame = RwFrameCreate()
    NTL_ASSERTE(pFrame)

    RwFrameRotate(pFrame, VEC_X, 90, rwCOMBINEREPLACE)

    pos = [ 0, 20, 0 ]
    RwFrameTranslate(pFrame, pos, rwCOMBINEPOSTCONCAT)

    RpLightSetFrame(m_pMainLight, pFrame)
    RpWorldAddLight(m_pWorld, m_pMainLight)

    return m_pMainLight


def LoadDummyClump(self, strFileName, v, s) -> "RpClump":
    pClump = None
    pStream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, strFileName)
    if pStream:
        RwStreamFindChunk(pStream, rwID_CLUMP, None, None)
        pClump = RpClumpStreamRead(pStream)
        RwStreamClose(pStream, None)

        RwFrameScale(RpClumpGetFrame(pClump), s, rwCOMBINEREPLACE)
        RwFrameTranslate(RpClumpGetFrame(pClump), v, rwCOMBINEPOSTCONCAT)

    CNtlInstanceMeshSystem.CreateToonData(pClump, m_pToonData)
    return pClump

#------------------------------------------------------------------
#	FuncName	: CreateEffectClump
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CreateEffectClump(self, strPathName) -> None:
    if m_pEffectClump != None:
        RpClumpDestroy(m_pEffectClump)
        m_pEffectClump = None
    if strPathName == None:
        return

    v = [0., 0., 0.]
    s = [0.01, 0.01, 0.01]

    RwImageSetPath(CNtlEffectSystemFreeList.m_strClumpTexturePath.c_str())
    m_pEffectClump = LoadDummyClump(strPathName, v, s)

#------------------------------------------------------------------
#	FuncName	: UpdateAmbient
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def UpdateAmbient(self) -> None:
    if m_pAmbientLight != None:
        RpLightSetColor(m_pAmbientLight, CVenusConfig.GetInstance().m_AmbientColor)

#------------------------------------------------------------------
#	FuncName	: UpdateLight
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def UpdateMainLight(self) -> None:
    if m_pMainLight != None:
        RpLightSetColor(m_pMainLight, CVenusConfig.GetInstance().m_LightColor)
        RpLightSetRadius(m_pMainLight, CVenusConfig.GetInstance().m_fLightRadius)
        RpLightSetConeAngle(m_pMainLight, CVenusConfig.GetInstance().m_fLightConeAngle / 180.0 * rwPI)

#------------------------------------------------------------------
#	FuncName	: ShowTerrain
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def ShowTerrain(self, bShow) -> None:
    # 지형과 스카이를 같이 없앤다.
    CNtlPLGlobal.m_bWorldTerrainVisible = bShow
    CNtlPLGlobal.m_bWorldSkyVisible = bShow

def ShowObject(self, bShow) -> None:
    pass  # TODO(snake): port the rest of this
    #if(m_pDecalTestObject)
    #{
    #	m_pDecalTestObject->SetVisible(bShow);
    #}

    # NOTE : 테스트용으로 임시로 LensFlare Refresh 작업을 한다.
    #if(m_pSun)
    #{
    #	m_pSun->ReFreshLensFlareData();
    #}

#------------------------------------------------------------------
#	FuncName	: SetPauseVertex
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetPauseVertex(self) -> None:
    fWidth = GetScreenWidth() - 1
    fHeight = GetScreenHeight() - 1

    RwIm2DVertexSetScreenX(m_PauseVertex[0], 0.)
    RwIm2DVertexSetScreenY(m_PauseVertex[0], 0.)
    RwIm2DVertexSetScreenZ(m_PauseVertex[0], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetIntRGBA(m_PauseVertex[0], 255, 0, 0, 255)

    RwIm2DVertexSetScreenX(m_PauseVertex[1], fWidth)
    RwIm2DVertexSetScreenY(m_PauseVertex[1], 0.)
    RwIm2DVertexSetScreenZ(m_PauseVertex[1], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetIntRGBA(m_PauseVertex[1], 255, 0, 0, 255)


    m_PauseVertex[2] = m_PauseVertex[1]
    RwIm2DVertexSetScreenX(m_PauseVertex[3], fWidth)
    RwIm2DVertexSetScreenY(m_PauseVertex[3], fHeight)
    RwIm2DVertexSetScreenZ(m_PauseVertex[3], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetIntRGBA(m_PauseVertex[3], 255, 0, 0, 255)

    m_PauseVertex[4] = m_PauseVertex[3]
    RwIm2DVertexSetScreenX(m_PauseVertex[5], 0.)
    RwIm2DVertexSetScreenY(m_PauseVertex[5], fHeight)
    RwIm2DVertexSetScreenZ(m_PauseVertex[5], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetIntRGBA(m_PauseVertex[5], 255, 0, 0, 255)

    m_PauseVertex[6] = m_PauseVertex[5]
    m_PauseVertex[7] = m_PauseVertex[0]


    fWidth = GetScreenWidth() - 2
    fHeight = GetScreenHeight() - 2

    RwIm2DVertexSetScreenX(m_PauseVertex[8], 1.)
    RwIm2DVertexSetScreenY(m_PauseVertex[8], 1.)
    RwIm2DVertexSetScreenZ(m_PauseVertex[8], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetIntRGBA(m_PauseVertex[8], 255, 0, 0, 255)

    RwIm2DVertexSetScreenX(m_PauseVertex[9], fWidth)
    RwIm2DVertexSetScreenY(m_PauseVertex[9], 1.)
    RwIm2DVertexSetScreenZ(m_PauseVertex[9], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetIntRGBA(m_PauseVertex[9], 255, 0, 0, 255)


    m_PauseVertex[10] = m_PauseVertex[9]
    RwIm2DVertexSetScreenX(m_PauseVertex[11], fWidth)
    RwIm2DVertexSetScreenY(m_PauseVertex[11], fHeight)
    RwIm2DVertexSetScreenZ(m_PauseVertex[11], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetIntRGBA(m_PauseVertex[11], 255, 0, 0, 255)

    m_PauseVertex[12] = m_PauseVertex[11]
    RwIm2DVertexSetScreenX(m_PauseVertex[13], 1.)
    RwIm2DVertexSetScreenY(m_PauseVertex[13], fHeight)
    RwIm2DVertexSetScreenZ(m_PauseVertex[13], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetIntRGBA(m_PauseVertex[13], 255, 0, 0, 255)

    m_PauseVertex[14] = m_PauseVertex[13]
    m_PauseVertex[15] = m_PauseVertex[8]

#------------------------------------------------------------------
#	FuncName	: Update
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update(self, fTime, fElapsedTime) -> "RwBool":
    # Frame 고정을 적용한다.
    if m_bFrameFix:
        m_fTimeFrameFix += fElapsedTime

        if m_fTimeFrameFix < (1.0 / FRAME_FIX_FPS):
            return False
        else:
            fElapsedTime += m_fTimeFrameFix
            m_fTimeFrameFix = 0.0

    # input process
    API_CoreUpdate(fElapsedTime)

    # World Update
    fHeight = 0.0
    GetSceneManager().GetWorldHeight(ZeroAxis, fHeight, None)
    vPos: "RwV3d" = None
    vPos.x = 0.0
    vPos.y = fHeight
    vPos.z = 0.0

    m_pWorldEntity.SetPlayerPosition(vPos)
    #m_pWorldEntity->Update(fElapsedTime);

    # 자동 저장
    m_fAutoSaveTime += fElapsedTime
    if m_fAutoSaveTime > CVenusConfig.GetInstance().m_fAutoSaveMaxTime:
        AutoTempFileSave()
        m_fAutoSaveTime = 0.

    # Effect Clump
    if m_pEffectClump != None:
        RwMatrix matClump, matScale, matRotate, matWorld, matRender
        CVenusCamera.GetInstance().GetClumpMatrix(matClump)

        RwMatrixRotate(matRotate, VEC_Y, fTime * 100., rwCOMBINEREPLACE)

        sphere: "RwSphere" = None
        API_CalculationShpere(sphere, m_pEffectClump)

        s = [0.05 / sphere.radius, 0.05 / sphere.radius, 0.05 / sphere.radius]
        RwMatrixScale(matScale, s, rwCOMBINEREPLACE)

        RwMatrixMultiply(matWorld, matScale, matRotate)

        RwMatrixMultiply(matRender, matWorld, matClump)

        RwFrameTransform(RpClumpGetFrame(m_pEffectClump), matRender, rwCOMBINEREPLACE)

    if not CVenusConfig.GetInstance().m_bTimePause:
        if CVenusConfig.GetInstance().m_nCurrentLayer != EDIT_LAYER_EVENT:
            CVenusVisualManager.GetInstance().Update(fElapsedTime * CVenusConfig.GetInstance().m_fTimeSpeed)
        else:
            CVenusPlayerEventManager.GetInstance().Update(fElapsedTime * CVenusConfig.GetInstance().m_fTimeSpeed)

    if RwCameraClear(CVenusCamera.GetInstance().GetCamera(), m_BackgroundColor, rwCAMERACLEARZ | rwCAMERACLEARIMAGE):
        if RwCameraBeginUpdate(CVenusCamera.GetInstance().GetCamera()):
            if m_pEffectClump != None:
                RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)
                RpClumpRender(m_pEffectClump)
                RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)

            if CVenusConfig.GetInstance().m_bShowGrid:
                CVenusGrid.GetInstance().Render()

            if CVenusConfig.GetInstance().m_nCurrentLayer != EDIT_LAYER_EVENT:
                CVenusVisualManager.GetInstance().RenderEffect(True)
                CVenusVisualManager.GetInstance().Render()
                CVenusPropertyContainer.GetInstance().Render()
            else:
                # 이벤트 상태일때는 일반 이펙트는 렌더링하지 않는다.
                CVenusVisualManager.GetInstance().RenderEffect(False)
                CVenusVisualManager.GetInstance().Render()
                CVenusPlayerEventManager.GetInstance().Render()


            if m_bSelectMode:
                RenderSelectRectangle()

            if CVenusConfig.GetInstance().m_bTimePause:
                SetPauseVertex()
                RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)
                RwIm2DRenderPrimitive(rwPRIMTYPELINELIST, m_PauseVertex, 16)

            DisplayInfo()

            RwCameraEndUpdate(CVenusCamera.GetInstance().GetCamera())

        # by agebreak
        CVenusCamera.GetInstance().UpdateBlurFilter()
        CVenusCamera.GetInstance().UpdateMotionBlur(fElapsedTime)
        if CVenusCamera.GetInstance().MainCameraBeginUpdate(fElapsedTime):

            # 필터 효과가 먹지 않아야 할것들은 여기서 그려라
            CVenusCamera.GetInstance().MainCameraEndUpdate()

        CVenusCamera.GetInstance().CameraShowRaster(GetHWnd(), 0)

    Sleep(1)

    return False

#------------------------------------------------------------------
#	FuncName	: DisplayInfo
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def DisplayInfo(self) -> None:
    NTL_FUNCTION( "CVenusFramework::DisplayInfo" )

    if m_bFrameFix:
        CStatusBarDialog.GetInstance().UpdateFps(FRAME_FIX_FPS)
    else:
        CStatusBarDialog.GetInstance().UpdateFps(GetFps())

    CStatusBarDialog.GetInstance().UpdateCount(CVenusVisualManager.GetInstance().GetRenderingEffectCount(), CVenusVisualManager.GetInstance().GetRenderingPolygonCount())

    string = [0,]
    GetCurrentDirectory(1024, string)
    RsCharsetPrint(m_pCharset, string, 0, 0, rsPRINTPOSTOPRIGHT)

    RsSprintf(string, RWSTRING( "Intersection Effect : %d" ), CVenusVisualManager.GetInstance().m_svSelectInstanceEffect.size())
    RsCharsetPrint(m_pCharset, string, 0, 1, rsPRINTPOSTOPRIGHT)

    RsSprintf(string, RWSTRING( "Manipulator type: %d" ), CManipulator.GetInstance().m_nArrowType)
    RsCharsetPrint(m_pCharset, string, 0, 2, rsPRINTPOSTOPRIGHT)

    rwsprintf( string, RWSTRING( "Time: %6.2f" ), GetCurrentTime() )
    RsCharsetPrint (m_pCharset, string, 0, 3, rsPRINTPOSTOPRIGHT )

    RsSprintf(string, RWSTRING("Copy Efffect : %s"), CVenusPropertyContainer.GetInstance().m_pCopyResourceEffect ? CVenusPropertyContainer.GetInstance().m_pCopyResourceEffect.GetName(): "NONE")
    RsCharsetPrint(m_pCharset, string, 0, 4, rsPRINTPOSTOPRIGHT)

    RsSprintf(string, RWSTRING("Copy System : %s"), CVenusPropertyContainer.GetInstance().m_pCopyResourceSystem ? CVenusPropertyContainer.GetInstance().m_pCopyResourceSystem.GetSystemName() : "NONE")
    RsCharsetPrint(m_pCharset, string, 0, 5, rsPRINTPOSTOPRIGHT)

    RsSprintf(string, RWSTRING("Copy DataFlag : %d"), CVenusPropertyContainer.GetInstance().m_nCopySystemDataFlag)
    RsCharsetPrint(m_pCharset, string, 0, 6, rsPRINTPOSTOPRIGHT)

    RsSprintf(string, RWSTRING("Used Memory : %dKb"), CVenusVisualManager.GetInstance().GetRenderingEffectUsedMemory() / 1024)
    RsCharsetPrint(m_pCharset, string, 0, 6, rsPRINTPOSTOPRIGHT)


    NTL_RETURNVOID()

def SetSelectRectangle(self, OldPoint, CurPoint) -> None:
    RwIm2DVertexSetScreenX(m_RectangleVertex[0], OldPoint.x); RwIm2DVertexSetScreenY(m_RectangleVertex[0], OldPoint.y)
    RwIm2DVertexSetScreenX(m_RectangleVertex[1], OldPoint.x); RwIm2DVertexSetScreenY(m_RectangleVertex[1], CurPoint.y)
    RwIm2DVertexSetScreenX(m_RectangleVertex[2], CurPoint.x); RwIm2DVertexSetScreenY(m_RectangleVertex[2], CurPoint.y)
    RwIm2DVertexSetScreenX(m_RectangleVertex[3], CurPoint.x); RwIm2DVertexSetScreenY(m_RectangleVertex[3], OldPoint.y)
    RwIm2DVertexSetScreenX(m_RectangleVertex[4], OldPoint.x); RwIm2DVertexSetScreenY(m_RectangleVertex[4], OldPoint.y)

#------------------------------------------------------------------
#	FuncName	: RenderSelectPatch
#	Desc		: 렌더웨어에서 제공하는 버텍스 구조를 그때로 쓰기 때문에 fvf 등을 따로 해주지 않아도 된다.
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def RenderSelectRectangle(self) -> None:
    matWorld: "D3DXMATRIX" = None
    D3DXMatrixIdentity(matWorld)
    RwD3D9SetTransform(D3DTS_WORLD, matWorld)

    RwD3D9SetTexture(None, 0)

    RwIm2DRenderPrimitive(rwPRIMTYPEPOLYLINE, m_RectangleVertex, 5)

#------------------------------------------------------------------
#	FuncName	: AutoTempFileSave
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def AutoTempFileSave(self) -> None:
    if CVenusPropertyContainer.GetInstance().m_bSave:
        SetCurrentDirectory(CVenusConfig.GetInstance().m_strMainPath.c_str())

        strPathName = CVenusConfig.GetInstance().m_strMainPath.c_str()
        strPathName += "\\"
        if CVenusConfig.GetInstance().m_strFileName.IsEmpty():
            strPathName += "Venus.bak"
        else:
            strTitle = [None] * MAX_PATH  # was RwChar[MAX_PATH]
            strcpy(strTitle, CVenusConfig.GetInstance().m_strFileName.GetBuffer(0))

            strTitle[CVenusConfig.GetInstance().m_strFileName.GetLength() - 4] = '\0'

            strPathName += strTitle
            strPathName += ".bak"

        CVenusPropertyContainer.GetInstance().Save(strPathName.c_str())

        # Auto Save 로 Backup 파일을 만든다고 해서 CVenusPropertyContainer::GetInstance().m_bSave 로 해서는 안된다.
        # 이유는 알아서..
        CVenusPropertyContainer.GetInstance().m_bSave = True

def CreateWorld(self) -> "RwBool":
    if CVenusConfig.GetInstance().m_strWorldPath.empty():
        return False

    # set texture folder path
    _getcwd(dGET_WORLD_PARAM().CurWorkingFolderName, 256)
    strcpy(dGET_WORLD_PARAM().CurDefaultTexPath, dGET_WORLD_PARAM().CurWorkingFolderName)
    strcat(dGET_WORLD_PARAM().CurDefaultTexPath, "\\texture\\ntlwe\\")

    # set mesh folder path
    strcpy(dGET_WORLD_PARAM().WorldProjectFolderName, dGET_WORLD_PARAM().CurWorkingFolderName)
    strcat(dGET_WORLD_PARAM().WorldProjectFolderName, CVenusConfig.GetInstance().m_strWorldPath.c_str())
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)


    # create a global world param
    if FILE* pFile = fopen("#######.gwp", "rb"):
        LoadFileWorldState(dGET_WORLD_PARAM(), pFile)
        fclose(pFile)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    m_pWorldEntity = CNtlPLWorldEntity(GetSceneManager().CreateEntity(PLENTITY_WORLD, "NtlWorld"))
    if not m_pWorldEntity:
        return False

    m_pWorldEntity.CreateWorld(ZeroAxis)

    m_pWorld = m_pWorldEntity.GetWorld()

    return True

def VENUS_PLInit(self) -> "RwBool":
    CNtlPLGlobal.Init()
    if not CNtlPLEntityFreeList.AllocFreeList():
        return False

    if not CNtlPLAttach.AllocFreeList():
        return False

    if not CNtlResourceScheduleManager.AllocFreeList():
        return False

    #----- 여기서부터 Venus에 맞게 수정한 내용

    CNtlEffectSystemFreeList.m_strClumpTexturePath = CVenusConfig.GetInstance().m_strClumpTexturePath.c_str()

    CNtlEffectSystemFreeList.m_ClumpFileManager.AddExt(".dff")
    CNtlEffectSystemFreeList.m_ClumpFileManager.LoadPath(CVenusConfig.GetInstance().m_strClumpPath.c_str())

    CNtlEffectSystemFreeList.m_AnimationFileManager.AddExt(".anm")
    CNtlEffectSystemFreeList.m_AnimationFileManager.LoadPath(CVenusConfig.GetInstance().m_strAnimationPath.c_str())

    CNtlEffectSystemFreeList.m_UvAnimationFileManager.AddExt(".uva")
    CNtlEffectSystemFreeList.m_UvAnimationFileManager.LoadPath(CVenusConfig.GetInstance().m_strUvAnimationPath.c_str())

    CNtlEffectSystemFreeList.m_TextureFileManager.AddExt(".bmp")
    CNtlEffectSystemFreeList.m_TextureFileManager.AddExt(".tga")
    CNtlEffectSystemFreeList.m_TextureFileManager.AddExt(".png")
    CNtlEffectSystemFreeList.m_TextureFileManager.AddExt(".dds")
    CNtlEffectSystemFreeList.m_TextureFileManager.LoadPath(CVenusConfig.GetInstance().m_strEffectTexturePath.c_str())

    # Sound
    CNtlEffectSystemFreeList.m_SoundFileManager.AddExt(".mp3")
    CNtlEffectSystemFreeList.m_SoundFileManager.AddExt(".wav")
    CNtlEffectSystemFreeList.m_SoundFileManager.AddExt(".ogg")
    CNtlEffectSystemFreeList.m_SoundFileManager.LoadPath(CVenusConfig.GetInstance().m_strSoundPath.c_str())

    CNtlEffectSystemFreeList.Create()

    CVenusPropertyContainer.GetInstance().Create()
    CVenusVisualManager.GetInstance().Create()
    CVenusPlayerEventManager.GetInstance().Create()
    (gGetEditLayer(EDIT_LAYER_MESH)).InitializeList()

    (gGetEditLayer(EDIT_LAYER_TEXTURE)).BuildTextureList()

    (gGetEditLayer(EDIT_LAYER_EVENT)).ResetPropertiesEnemy()

    # 데이타를 다 읽고 난 다음에는 기본 디렉토리로 되돌려준다
    SetCurrentDirectory(CVenusConfig.GetInstance().m_strMainPath.c_str())

    # 바운딩 스피어 업데이트 True
    CNtlResourceEffect.m_bUpdateBoundingSphere = True

    return True

def VENUS_PLTerminate(self) -> None:
    CVenusPlayerEventManager.GetInstance().Delete()

    CNtlPLResourceManager.GetInstance().Destroy()

    #---- 수정한 내용
    CNtlEffectSystemFreeList.Destroy()
    #////////////////////////////////////////////////////////////////////////

    CNtlPLEntityFreeList.DeAllocFreeList()
    CNtlPLAttach.DeAllocFreeList()
    CNtlPLGlobal.Terminate()
    CNtlResourceScheduleManager.DeAllocFreeList()
