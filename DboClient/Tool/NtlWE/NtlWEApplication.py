# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWEApplication.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWEApplication.cpp` (1776 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from rpplugin import *  # noqa: F403 (it is fine)

from StdAfx import *  # noqa: F403 (it is fine)
import windows  # surely this is on PyPI
import windowsx  # surely this is on PyPI
import winuser  # surely this is on PyPI
import zmouse  # surely this is on PyPI
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlText import *  # noqa: F403 (it is fine)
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
import direct  # surely this is on PyPI
import io  # surely this is on PyPI
import rpmatfx  # surely this is on PyPI
import rpuvanim  # surely this is on PyPI
import rppvs  # surely this is on PyPI
import rpltmap  # surely this is on PyPI
import rprandom  # surely this is on PyPI

from NtlCoreUtil import *  # noqa: F403 (it is fine)

from NtlWEApplication import *  # noqa: F403 (it is fine)
from NtlProfiler import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlPLSceneManagerFactory import *  # noqa: F403 (it is fine)
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)
from InputHandler import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
import ntlworldinterface  # surely this is on PyPI
import ntlworldplugin  # surely this is on PyPI
import ntlplworldentity  # surely this is on PyPI
import ntlworldmaterialplugin  # surely this is on PyPI
import ntlplscenemanager  # surely this is on PyPI
from ntlatomic import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)
from NtlPLMaterialExtWrapper import *  # noqa: F403 (it is fine)
from NtlPLEventHandler import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlCameraTop import *  # noqa: F403 (it is fine)
from NtlWe import *  # noqa: F403 (it is fine)
from NtlWEFrm import *  # noqa: F403 (it is fine)
from CameraAttrDlg import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlWeControlUi import *  # noqa: F403 (it is fine)
from NtlWeAvatarController import *  # noqa: F403 (it is fine)
from NtlCoreApi import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from MiniMapManager import *  # noqa: F403 (it is fine)
from SpawnManager import *  # noqa: F403 (it is fine)
from gui_guimanager import *  # noqa: F403 (it is fine)
from gui_staticbox import *  # noqa: F403 (it is fine)
from gui_fontmanager import *  # noqa: F403 (it is fine)
from NtlWorldSectorPVS import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlBugTrap import *  # noqa: F403 (it is fine)
from NtlPLWeatherHandler import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from WorldViewDlg import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)
from NtlWorldLTManager import *  # noqa: F403 (it is fine)
from NtlWorldRpLightManager import *  # noqa: F403 (it is fine)
from BookmarkDlg import *  # noqa: F403 (it is fine)
from NtlSoundMoodManager import *  # noqa: F403 (it is fine)
from NtlPLResourcePack import *  # noqa: F403 (it is fine)
from NtlPackImage import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    # the overlays of the tool data (Tool\SABER\Texture\UI) by name, drawn instead of read
    class EToolTextureShape(IntEnum):
        TOOL_TEXTURE_PLAIN = auto()  # white
        TOOL_TEXTURE_GRID = auto()  # cell lines over a clear panel
        TOOL_TEXTURE_MARKER = auto()  # filled disc with an outline
        TOOL_TEXTURE_FRAME = auto()  # outlined rectangle with a faint inside
        TOOL_TEXTURE_COMPASS = auto()  # ring with a north arrow

    @dataclass  # was a struct
    class SToolTextureShape:
        self.pName: "RwChar" = None
        self.eShape: "EToolTextureShape" = None
        self.iCells: "RwInt32" = None  # TOOL_TEXTURE_GRID
        RwUInt8 byRed, byGreen, byBlue

    const SToolTextureShape g_aToolTextureShape[] =

    # alpha of a texel of the shape, 0 clear to 255 opaque; bAccent picks the shape colour over white
    def GetToolTexel(sShape, x, y, iSize, bAccent) -> "RwUInt8":
        fHalf = iSize * 0.5
        fDX = x + 0.5 - fHalf
        fDY = y + 0.5 - fHalf
        fDist = sqrtf(fDX * fDX + fDY * fDY)

        bAccent = True

        match sShape.eShape:
            case TOOL_TEXTURE_GRID:
                iCell = iSize / sShape.iCells
                return (x % iCell == 0 or y % iCell == 0 or x == iSize - 1 or y == iSize - 1) ? 200 : 0

            case TOOL_TEXTURE_MARKER:
                if fDist > fHalf - 1.0:
                    return 0
            bAccent = (fDist < fHalf - 4.0)
            return 255

            case TOOL_TEXTURE_FRAME:
                return (x < 3 or y < 3 or x >= iSize - 3 or y >= iSize - 3) ? 255 : 40

            case TOOL_TEXTURE_COMPASS:
                # north is up (v = 0): a triangle from the centre to the top, inside a white ring
                bArrow = (y < iSize / 2 and fabsf(fDX) < (fHalf - y) * 0.35 and y > 4)
                if bArrow:
                    return 255
                bAccent = False
                return (fDist > fHalf - 3.0 and fDist <= fHalf - 0.5) ? 255 : 0

            case _:
                bAccent = False
            return 255

#
# \brief A texture for an overlay of the tool data (Tool\SABER) the data folder does not have.
#
# The editor reads its icons and overlays (field grid, camera marker, selection frames, compass) from Tool\SABER,
# which is not part of the game data. Those are drawn here, so the field and merge maps and the selections show;
# any other missing tool texture is plain white.
def CreateToolPlaceholderTexture(pName) -> "RwTexture":
    sShape = [ pName, TOOL_TEXTURE_PLAIN, 0, 255, 255, 255 ]
    while True:  # was: for(size_t i = 0; pName && i < _countof(g_aToolTextureShape); ++i)  TODO(snake): figure out what this loop does
        if _stricmp(pName, g_aToolTextureShape[i].pName) == 0:
            sShape = g_aToolTextureShape[i]
            break

    iSize = (sShape.eShape == TOOL_TEXTURE_PLAIN) ? 4 : 128

    pRaster = RwRasterCreate(iSize, iSize, 32, rwRASTERTYPETEXTURE | rwRASTERFORMAT8888)
    if not pRaster:
        return None

    pPixels = RwRasterLock(pRaster, 0, rwRASTERLOCKWRITE)
    if pPixels:
        # A8R8G8B8: blue, green, red, alpha in memory
        for y in range(0, iSize):
            pRow = pPixels + y * RwRasterGetStride(pRaster)
            for x in range(0, iSize):
                bAccent = False
                byAlpha = GetToolTexel(sShape, x, y, iSize, bAccent)
                pRow[x * 4 + 0] = bAccent ? sShape.byBlue : 255
                pRow[x * 4 + 1] = bAccent ? sShape.byGreen : 255
                pRow[x * 4 + 2] = bAccent ? sShape.byRed : 255
                pRow[x * 4 + 3] = byAlpha

        RwRasterUnlock(pRaster)

    pTexture = RwTextureCreate(pRaster)
    if not pTexture:
        RwRasterDestroy(pRaster)
        return None

    RwTextureSetName(pTexture, pName)
    return pTexture

#
# \brief The textures of the editor: the packs of the game, then the loose files, then placeholders for the tool data.
def NtlWETextureLoad(pPath, pFileName, pMaskName) -> "RwTexture":
    pTexture = ResourcPackTextureLoad(pPath, pFileName, pMaskName)
    if not pTexture:
        pTexture = Ntl_LooseTextureRead(pPath, pFileName, pMaskName)

    if not pTexture and pPath:
        strPath = pPath
        for i in range(0, strPath.size()):
            strPath[i] = tolower(strPath[i])

        if strPath.find("tool\\saber") != str.npos or strPath.find("tool/saber") != str.npos:
            DBO_WARNING_MESSAGE("Tool texture missing, a generated one is used: " << pPath << pFileName)
            pTexture = CreateToolPlaceholderTexture(pFileName)

    return pTexture


class Anonymous:  # namespace (namespaces are just classes if you squint)
    dPLACE_CAMERA_MAX_FRAMES = 600  # frames to wait for the field under the camera
    dPLACE_CAMERA_INVALID_HEIGHT = -998.0  # GetWorldSectorHeight returns -999 when unloaded
    dPLACE_CAMERA_MIN_CLEARANCE = 2.0
    dPLACE_CAMERA_CLEARANCE = 40.0
    dPLACE_CAMERA_PITCH = 30.0  # degrees, positive looks down

def __init__(self):
    m_BackgroundColor.red = 150
    m_BackgroundColor.green = 150
    m_BackgroundColor.blue = 150
    m_BackgroundColor.alpha = 0

    m_ForegroundColor.red = 0
    m_ForegroundColor.green = 0
    m_ForegroundColor.blue = 0
    m_ForegroundColor.alpha = 255

    m_pVisualManager = None
    m_pCamera = None
    m_pCameraTop = None
    m_pWorldEntity = None
    m_pEventHandler = None
    m_iPlaceCameraFrames = 0

    # do only once
    _getcwd(dGET_WORLD_PARAM().CurWorkingFolderName, 256)
    strcpy(dGET_WORLD_PARAM().CurDefaultTexPath, dGET_WORLD_PARAM().CurWorkingFolderName)
    strcat(dGET_WORLD_PARAM().CurDefaultTexPath, "\\texture\\ntlwe\\")

    m_handleRestore = CNtlDeviceRestoreHandler.GetInstance().LinkDeviceRestore(self, CNtlWEApplication.RestoreHandler)

    time = CTime.GetCurrentTime()
    m_LogFilePath = dGET_WORLD_PARAM().CurWorkingFolderName
    m_LogFilePath += "\\TOOL\\SABER\\LOG\\"
    m_LogFilePath += time.Format("%y-%m-%d-%H-%M-%S")
    m_LogFilePath += "L.log"
    .NtlLogFilePath(m_LogFilePath.GetBuffer())
    m_TraFilePath = dGET_WORLD_PARAM().CurWorkingFolderName
    m_TraFilePath += "\\TOOL\\SABER\\LOG\\"
    m_TraFilePath += time.Format("%y-%m-%d-%H-%M-%S")
    m_TraFilePath += "T.log"
    .NtlTraceInitFilePath(m_TraFilePath.GetBuffer())

    .NtlLogFilePrint(" === < SABER > Log Start === ")
    .NtlTraceFilePrint(" === < SABER > Trace Start === ")

def __del__(self):
    .NtlLogFilePrint(" === < SABER > Log End === ")
    .NtlTraceFilePrint(" === < SABER > Trace End === ")

    CNtlDeviceRestoreHandler.GetInstance().UnLinkDeviceRestore(m_handleRestore)

def RestoreHandler(self) -> "RwBool":
    match m_pWorldEntity.GetActiveWorldType():
        case AW_HEGITHFIELD:
            if m_pEventHandler:
                m_pEventHandler.Restore()

                # force 2 free camera
                CNtlWeControlUi.GetInstance().SetActiveWeController(m_pCamera)
                dGETFRM().m_pCameraPortal.SetCurCamMode(0)
        break
        # 인도어
        case AW_RWWORLD:
            if m_pEventHandler:
                m_pEventHandler.Restore()

                # force 2 free camera
                CNtlWeControlUi.GetInstance().SetActiveWeController(m_pCamera)
                dGETFRM().m_pCameraPortal.SetCurCamMode(0)


    #gui::CGUIManager::SetViewSize(static_cast<INT>(GetScreenWidth()), static_cast<INT>(GetScreenHeight()));

    return True

def Switch(self, OptionID) -> None:
    match OptionID:
        case eAO_FOG:
            m_pVisualManager.GetFog().Switch()
            break
        case eAO_BLOCK_GUIDE_LINE:
            dGET_WORLD_PARAM().BlockGuideLine = not dGET_WORLD_PARAM().BlockGuideLine
            break
        case eAO_FIELD_GUIDE_LINE:
            dGET_WORLD_PARAM().FieldGuideLine = not dGET_WORLD_PARAM().FieldGuideLine
            break
        case eAO_SECTOR_GUIDE_LINE:
            dGET_WORLD_PARAM().SectorGuideLine = not dGET_WORLD_PARAM().SectorGuideLine
            break
        case _:
            break

def IsWorking(self, OptionID) -> "RwBool":
    match OptionID:
        case eAO_FOG:
            return m_pVisualManager.GetFog().IsWorking()
        case eAO_FIELD_GUIDE_LINE:
            return dGET_WORLD_PARAM().FieldGuideLine
        case eAO_SECTOR_GUIDE_LINE:
            return dGET_WORLD_PARAM().SectorGuideLine

    return False

def IsWorking(self) -> "bool":
    if not m_pWorldEntity:
        return False

    return m_pWorldEntity.IsWorking()

def CreateWorldFromFolder(self, FullPathFileName) -> "bool":
    return CreateWorldFromFolderEx(FullPathFileName)
    # path engine collision mesh
    CNtlPLGlobal.m_bCollObjVisible = False
    #080716 : Cz
    #CNtlPLObject::m_bLoadCollisionMesh = TRUE;
    CNtlPLGlobal.m_bCharacterUpdateVisible = True

    # destroy property container
    m_PropContainter.GetInstance().Destroy()

    # destroy camera
    if m_pCamera:
        m_pCamera.Destroy()
        NTL_DELETE(m_pCamera)
        m_pCamera = None

    if m_pCameraTop:
        #m_pCamera->Destroy();
        NTL_DELETE(m_pCamera)
        m_pCamera = None

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    m_pWorldEntity.Destroy()

    # set resource folder structures
    strcpy(dGET_WORLD_PARAM().WorldProjectFolderName, FullPathFileName.c_str())
    strcat(dGET_WORLD_PARAM().WorldProjectFolderName, "\\")
    if _chdir(dGET_WORLD_PARAM().WorldProjectFolderName) == -1:
        .AfxMessageBox("WorldProjectFolderName Error", MB_OK)
        return False

    cTemp = [None] * 512  # was RwChar[512]
    sprintf_s(cTemp, 512, "SABER(%s-%s)-%s : Nothing is more despicable than respect based on fear-Albert Camus.", dNTL_WORLD_VERSION, dNTL_WORLD_TOOL_MODE, dGET_WORLD_PARAM().WorldProjectFolderName)
    dGETFRM().SetWindowText(cTemp)

    # create a global world param
    if FILE* pFile = fopen("#######.gwp", "rb"):
        LoadFileWorldState(dGET_WORLD_PARAM(), pFile)
        fclose(pFile)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    # create world
    SPos = [0.0, 0.0, 0.0]
    m_pWorldEntity.CreateWorld(SPos)

    # free camera
    m_pCamera = NTL_NEW CNtlGameCamera
    CNtlPostEffectCamera.SetPostEffectFilters(POST_EFFECT_FILTER_HDR)
    m_pCamera.Create(CNtlApplication.GetScreenWidth(), CNtlApplication.GetScreenHeight(), True, dGET_WORLD_PARAM().WorldNearPlane, dGET_WORLD_PARAM().WorldFarPlane)

    Eye = [0.0, 8.0, 0.0]
    LookAt = [0.0, 0.0, 0.0]

    pCameraFrame = RwCameraGetFrame(m_pCamera.GetCamera())

    CamMat = RwFrameGetMatrix(pCameraFrame)
    LookAt = *RwMatrixGetAt(CamMat)
    RwFrameTranslate(pCameraFrame, Eye, rwCOMBINEPOSTCONCAT)

    CNtlPLGlobal.SetActiveCamera(m_pCamera.GetCamera())

    RpWorldAddCamera(CNtlPLGlobal.m_pRpWorld, CNtlPLGlobal.m_RwCamera)


    # top view camera
    m_pCameraTop = NTL_NEW CNtlCameraTop
    m_pCameraTop.SetCamera(m_pCamera.GetCamera())

    # tool event handler
    # 인도어
    #switch (m_pWorldEntity->GetActiveWorldType())
    #{
    #case AW_HEGITHFIELD:
    m_pEventHandler = NTL_NEW CWorldEditorEventHander(GetScreenWidth(), GetScreenHeight())
    m_pEventHandler.Create()
    m_pEventHandler.LoadConfig()
    #	break;
    #case AW_RWWORLD:
    #	m_pEventHandlerIndoor = NTL_NEW CWorldEditorEventHanderIndoor();
    #	break;
    #}

    # sound
    #GetSoundManager()->Init(".\\sound\\", 1.0f, 1.0f, 1.0f, 0.5f);

    # #ifdef WE_CHARACTER_VIEW  (preprocessor? i barely know her)

    #Character View(By HoDong)
    CNtlWeAvatarController.GetInstance().DestroyControl()
    CNtlWeAvatarController.GetInstance().CreateControl(m_pCamera, m_pVisualManager)
    CNtlWeControlUi.GetInstance().SetActiveWeController(m_pCamera)

    dGET_WORLD_PARAM().WorldCamSpeedPerSec = 100.0
    CNtlWeControlUi.GetInstance().SetFov(60.)
    CNtlWeControlUi.GetInstance().SetSpeed(dGET_WORLD_PARAM().WorldCamSpeedPerSec)
    CNtlWeControlUi.GetInstance().SetZoomDist(15.0)

    # #endif

    return True

def OnIdle(self) -> "RwBool":
    if not m_pWorldEntity or not m_pWorldEntity.GetWorldFieldMgr():
        return CNtlApplication.Update()

    # #ifdef dNTL_WORLD_TOOL_MODE

    if m_pEventHandler:
        m_pEventHandler.Update()

    # #endif

    return CNtlApplication.Update()

def CreateDefaultPVSFile(self) -> "VOID":
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)

    PVSFlag = False
    pFMgr = m_pWorldEntity.GetWorldFieldMgr()

    if FILE* pFile = fopen("-------", "wb"):
        PVSFlag = 0
        for i in range(0, dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorNum):
            fwrite(PVSFlag, len(BYTE), 1, pFile)

        fclose(pFile)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

def CreateWorld(self, FullPathFileName) -> "bool":
    return CreateWorldEx(FullPathFileName)

    CNtlPLGlobal.m_bCollObjVisible = False
    #080716 : Cz
    #CNtlPLObject::m_bLoadCollisionMesh = TRUE;
    CNtlPLGlobal.m_bCharacterUpdateVisible = True

    # destroy property container
    m_PropContainter.GetInstance().Destroy()

    # destroy camera
    if m_pCamera:
        m_pCamera.Destroy()
        NTL_DELETE(m_pCamera)
        m_pCamera = None

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    if m_pCamera:
        m_pCamera.Destroy()
        NTL_DELETE(m_pCamera)
        m_pCamera = None

    m_pWorldEntity.Destroy()

    # set resource folder structures
    strcpy(dGET_WORLD_PARAM().WorldProjectFolderName, FullPathFileName.c_str())
    strcat(dGET_WORLD_PARAM().WorldProjectFolderName, "\\")
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)

    _mkdir("fields")
    _mkdir("swap")

    # create a global world param
    if FILE* pFile = fopen("#######.gwp", "wb"):
        # default zero
        dGET_WORLD_PARAM().WorldObjectSerialID = 1
        dGET_WORLD_PARAM().WorldTriggerSerialID = 1
        SaveFileWorldState(dGET_WORLD_PARAM(), pFile)
        fclose(pFile)

    if FILE* pFile = fopen("-------", "wb"):
        PVSFlag = 0
        for i in range(0, dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorNum):
            fwrite(PVSFlag, len(BYTE), 1, pFile)

        fclose(pFile)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    SPos = [0.0, 0.0, 0.0]
    m_pWorldEntity.CreateWorld(SPos)

    # free camera
    m_pCamera = NTL_NEW CNtlGameCamera
    CNtlPostEffectCamera.SetPostEffectFilters(POST_EFFECT_FILTER_HDR)
    m_pCamera.Create(CNtlApplication.GetScreenWidth(), CNtlApplication.GetScreenHeight(), True, dGET_WORLD_PARAM().WorldNearPlane, dGET_WORLD_PARAM().WorldFarPlane)

    Eye = [0.0, 8.0, 0.0]
    LookAt = [0.0, 0.0, 0.0]

    pCameraFrame = RwCameraGetFrame(m_pCamera.GetCamera())

    CamMat = RwFrameGetMatrix(pCameraFrame)
    LookAt = *RwMatrixGetAt(CamMat)
    RwFrameTranslate(pCameraFrame, Eye, rwCOMBINEPOSTCONCAT)

    CNtlPLGlobal.SetActiveCamera(m_pCamera.GetCamera())

    match m_pWorldEntity.GetActiveWorldType():
        case AW_HEGITHFIELD:
            CNtlPLGlobal.SetActiveWorld(m_pWorldEntity.GetWorld())
        break

    RpWorldAddCamera(CNtlPLGlobal.m_pRpWorld, CNtlPLGlobal.m_RwCamera)

    # top view camera
    m_pCameraTop = NTL_NEW CNtlCameraTop
    m_pCameraTop.SetCamera(m_pCamera.GetCamera())

    # tool event handler
    # 인도어
    # 	switch (m_pWorldEntity->GetActiveWorldType())
    # 	{
    # 	case AW_HEGITHFIELD:
    m_pEventHandler = NTL_NEW CWorldEditorEventHander(GetScreenWidth(), GetScreenHeight())
    m_pEventHandler.Create()
    #		break;
    # 	case AW_RWWORLD:
    # 		m_pEventHandlerIndoor = NTL_NEW CWorldEditorEventHanderIndoor();
    # 		break;
    # 	}

    #GetSoundManager()->Init(".\\sound\\", 1.0f, 1.0f, 1.0f, 0.5f);

    # create a new PVS data
    #CreateDefaultPVSFile();

    # #ifdef WE_CHARACTER_VIEW
    #Character View(By HoDong)
    CNtlWeAvatarController.GetInstance().DestroyControl()
    CNtlWeAvatarController.GetInstance().CreateControl(m_pCamera, m_pVisualManager)
    CNtlWeControlUi.GetInstance().SetActiveWeController(m_pCamera)

    dGET_WORLD_PARAM().WorldCamSpeedPerSec = 100.0
    CNtlWeControlUi.GetInstance().SetFov(60.)
    CNtlWeControlUi.GetInstance().SetSpeed(dGET_WORLD_PARAM().WorldCamSpeedPerSec)
    CNtlWeControlUi.GetInstance().SetZoomDist(15.0)

    # #endif
    return True

def CreateWorldDefaultParam(self) -> None:
    strcpy_s(dGET_WORLD_PARAM().WorldVer, 10, dNTL_WORLD_VERSION)
    strcpy_s(dGET_WORLD_PARAM().WorldSaveVer, 10, dNTL_WORLD_VERSION)
    strcpy_s(dGET_WORLD_PARAM().WorldLoadVer, 10, dNTL_WORLD_VERSION)

    dGET_WORLD_PARAM().WorldHeightfieldNum = 512
    dGET_WORLD_PARAM().WorldSectorTileSize = 4
    dGET_WORLD_PARAM().WorldSectorTileNum = 32
    dGET_WORLD_PARAM().WorldFieldSectorNum = 2
    dGET_WORLD_PARAM().WorldPolyCnt = 0
    dGET_WORLD_PARAM().WorldSectorVertNum = dGET_WORLD_PARAM().WorldSectorTileNum + 1
    dGET_WORLD_PARAM().WorldSectorNum = dGET_WORLD_PARAM().WorldHeightfieldNum / dGET_WORLD_PARAM().WorldSectorTileNum
    dGET_WORLD_PARAM().WorldSectorSize = dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileSize
    dGET_WORLD_PARAM().WorldSectorHalfNum = dGET_WORLD_PARAM().WorldSectorNum / 2
    dGET_WORLD_PARAM().WorldSectorPolyNum = dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum * 2
    dGET_WORLD_PARAM().WorldSize = dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorSize
    dGET_WORLD_PARAM().WorldSizeHalf = dGET_WORLD_PARAM().WorldSize / 2
    dGET_WORLD_PARAM().WorldValueMax = +(dGET_WORLD_PARAM().WorldSizeHalf)
    dGET_WORLD_PARAM().WorldValueMin = -(dGET_WORLD_PARAM().WorldSizeHalf)
    dGET_WORLD_PARAM().WorldFieldSize = dGET_WORLD_PARAM().WorldSectorSize * dGET_WORLD_PARAM().WorldFieldSectorNum
    dGET_WORLD_PARAM().WorldFieldNum = dGET_WORLD_PARAM().WorldSize / dGET_WORLD_PARAM().WorldFieldSize
    dGET_WORLD_PARAM().WorldFieldHalfNum = dGET_WORLD_PARAM().WorldFieldNum / 2
    dGET_WORLD_PARAM().WorldTexAddr = 32
    dGET_WORLD_PARAM().WorldNearPlane = 0.2
    dGET_WORLD_PARAM().WorldFarPlane = 512.0
    dGET_WORLD_PARAM().WorldCamSpeedPerSec = 150.0
    dGET_WORLD_PARAM().IdxSkyType = RwInt32(eSTI_HEMISPHERE)

    dGET_WORLD_PARAM().LODEnable = False
    dGET_WORLD_PARAM().NumBrushRadiusInTile = 3.0

    dGET_WORLD_PARAM().ValHeightfieldSensitivity = 0.1
    dGET_WORLD_PARAM().ValTextureSensitivity = 0.2
    dGET_WORLD_PARAM().ValDiffuseOpacitySensitivity = 0.3

    dGET_WORLD_PARAM().BlockGuideLine = False
    dGET_WORLD_PARAM().FieldGuideLine = False
    dGET_WORLD_PARAM().SectorGuideLine = False
    dGET_WORLD_PARAM().FlgHeightValueShow = False
    dGET_WORLD_PARAM().FlgObjInfoShow = True
    dGET_WORLD_PARAM().ClrDayAndNight = 0x00000000
    dGET_WORLD_PARAM().ClrDiffuserPicker = 0x00000000
    dGET_WORLD_PARAM().ClrBaseAmbient[0] = 100
    dGET_WORLD_PARAM().ClrBaseAmbient[1] = 100
    dGET_WORLD_PARAM().ClrBaseAmbient[2] = 100
    dGET_WORLD_PARAM().ClrShadow = 0xff777777

    # 인도어
    dGET_WORLD_PARAM().WorldBlockSize = 64
    dGET_WORLD_PARAM().WorldBlockNum = dGET_WORLD_PARAM().WorldSize / dGET_WORLD_PARAM().WorldBlockSize
    dGET_WORLD_PARAM().WorldType = 0


def SetErrorReport(self) -> None:
    # Dx에서 PC관련 정보를 가져와서 txt파일을 만든다.
    #ShellExecute(NULL, "open", "dxdiag.exe", "/t DxLog.txt", NULL, SW_SHOWNORMAL);

    # 버그트랩용 설정
    szVer = [0,]
    #sprintf_s(szVer, "%d.%d", CLIENT_LVER, CLIENT_RVER);
    sprintf_s(szVer, "1.0")

    # BugTrap only exists for x86, as in the client
    # #ifndef _WIN64
    BT_SetAppName(_T("SABER"))
    BT_SetAppVersion(szVer)
    BT_SetFlags(BTF_DETAILEDMODE | BTF_SCREENCAPTURE)
    BT_SetSupportServer("211.169.249.71", 9999)

    BT_AddLogFile(m_LogFilePath.GetBuffer())
    BT_AddLogFile(m_TraFilePath.GetBuffer())
    # #endif

def CreateSubSystem(self, iWidth, iHeight, zBuffer) -> "RwBool":
    # profile
    NTL_FUNCTION("CNtlWEApplication::CreateSubSystem" )

    # Bug Trap
    SetErrorReport()

    # implement base class

    CNtlApplication.CreateSubSystem(iWidth, iHeight, zBuffer)

    # global initialization
    API_PLInit()

    # open the event handler module
    RWS.CEventHandler.Open()
    RWS.CEventHandler.RegisterStreamChunkHandlers()

    LinkTextureLoad(NtlWETextureLoad)

    # the fields are read from the packs, as the client reads them: the loose field files of the data folder are
    # of another format and are misread (the objects of a sector crash on them)
    GetNtlResourcePackManager().LoadPackHeader()
    GetNtlResourcePackManager().SetActiveTypeFlags(NTL_PACK_TYPE_FLAG_TEXTURE | NTL_PACK_TYPE_FLAG_OBJECT | NTL_PACK_TYPE_FLAG_TERRAIN | NTL_PACK_TYPE_FLAG_GUI | NTL_PACK_TYPE_FLAG_FLASH | NTL_PACK_TYPE_FLAG_LANGUAGE | NTL_PACK_TYPE_FLAG_TABLE | NTL_PACK_TYPE_FLAG_SCRIPT | NTL_PACK_TYPE_FLAG_PROPERTY)

    # PL event handler
    m_pPLEventHandler = NTL_NEW CNtlPLEventHandler
    if not m_pPLEventHandler.Create():
        NTL_RETURN(False)

    # character set
    m_pCharset = RtCharsetCreate(m_ForegroundColor, m_BackgroundColor)
    if not m_pCharset:
        NTL_RETURN(False)


    # visual manager
    m_pVisualManager = NTL_NEW CNtlPLVisualManager
    if not m_pVisualManager.Create():
        NTL_RETURN(False)

    # active scene manager setting
    CNtlPLSceneManagerFactory.ActiveSceneManager(m_pVisualManager)

    # create world terrain
    CreateWorldDefaultParam()

    m_pWorldEntity = CNtlPLWorldEntity(m_pVisualManager.CreateEntity(PLENTITY_WORLD, "NtlWorld"))
    DBO_ASSERT(m_pWorldEntity, "Entity create failed.")

    # free camera
    m_pCamera = NTL_NEW CNtlGameCamera
    if not m_pCamera.Create(iWidth, iHeight, zBuffer, dGET_WORLD_PARAM().WorldNearPlane, dGET_WORLD_PARAM().WorldFarPlane):
        NTL_RETURN(False)

    Eye = [0.0, 4.0, 0.0]
    LookAt = [0.0, 0.0, 0.0]

    pCameraFrame = RwCameraGetFrame(m_pCamera.GetCamera())

    CamMat = RwFrameGetMatrix(pCameraFrame)
    LookAt = *RwMatrixGetAt(CamMat)
    RwFrameTranslate(pCameraFrame, Eye, rwCOMBINEPOSTCONCAT)

    # active renderware camera setting
    CNtlPLGlobal.SetActiveCamera(m_pCamera.GetCamera())

    # activate current world
    match m_pWorldEntity.GetActiveWorldType():
        case AW_HEGITHFIELD:
            CNtlPLGlobal.SetActiveWorld(m_pWorldEntity.GetWorld())
        break

    RpWorldAddCamera(CNtlPLGlobal.m_pRpWorld, CNtlPLGlobal.m_RwCamera)

    # gui setup
    if not gui.CSetupGUI.Init( GetHWnd(), m_iScreenWidth, m_iScreenHeight, GetNtlGuiManager().GetGuiManager(), ".\\gui\\Font\\GuiFont.def", ".\\script\\metatag.htm", ".\\gui\\Font\\FlashFont.def", ".\\gui\\particle\\DBO_2DParticle.2ps" ):
        NTL_RETURN(False)

    GetSoundManager().Init(".\\sound\\", 0.0, 1.0, 1.0, 0.5)

    # #ifdef _NTL_PROFILE_ENABLE
    # gui group (profile)
    GetNtlGuiManager().CreatePLGuiGroup()
    # #endif


    # #ifdef WE_CHARACTER_VIEW
    #Character View(By HoDong)
    if not API_CoreInit():
        NTL_RETURN(False)

    if not API_SLInit(True, None, CTable.LOADING_METHOD_BINARY):
        NTL_RETURN(False)

    # #endif

    # Spawn manager
    GetSpawnInstance().Create(eSPAWN_MOB)

    NTL_RETURN(True)

def AttachPlugin(self) -> "RwBool":
    NTL_FUNCTION( "CNtlWEApplication::AttachPlugin" )

    if not RpWorldPluginAttach():
        NTL_RETURN(False)

    if not RpPVSPluginAttach():
        NTL_RETURN(False)

    if not RpRandomPluginAttach():
        NTL_RETURN(False)

    if not RpLtMapPluginAttach():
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


    NTL_RETURN(True)

def Resize(self, iWidth, iHeight, zBuffer, bRestore_from_Minimize) -> "RwBool":
    NTL_FUNCTION("CNtlWEApplication::Resize" )

    CNtlApplication.Resize(iWidth, iHeight, zBuffer, bRestore_from_Minimize)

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
                #m_pCamera->SetCameraResize(m_pCamera->GetCamera(), &rt);
                m_pCamera.SetCameraSize(rt)
            NTL_RETURN(True)
        else:
            NTL_RETURN(False)

    NTL_RETURN(True)

def OnSize(self, iType, iWidth, iHeight) -> "RwBool":
    bRestore_from_Minimize = False
    # if (iType == SIZE_MINIMIZED)
    # {
    # m_bMinimized = TRUE;
    # }
    # else if(iType == SIZE_RESTORED)
    # {
    # if(m_bMinimized)
    # {
    # m_bMinimized = FALSE;
    # if (strlen(dGET_WORLD_PARAM()->WorldProjectFolderName) > 0)
    # {
    # bRestore_from_Minimize = TRUE;
    # }
    # }
    # }

    return Resize(iWidth, iHeight, True, bRestore_from_Minimize)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlWEApplication::Destroy" )

    # #ifdef WE_CHARACTER_VIEW
    CNtlWeControlUi.GetInstance().Destroy()

    CNtlWeAvatarController.GetInstance().DestroyControl()
    # #endif

    if m_pEventHandler:
        m_pEventHandler.SaveConfig()
        NTL_DELETE(m_pEventHandler)
        m_pEventHandler = None

    # 	if (m_pEventHandlerIndoor)
    # 	{
    # 		NTL_DELETE(m_pEventHandlerIndoor);
    # 		m_pEventHandlerIndoor = NULL;
    # 	}

    if m_pCamera:
        RpWorldRemoveCamera(CNtlPLGlobal.m_pRpWorld, CNtlPLGlobal.m_RwCamera)

        m_pCamera.Destroy()
        NTL_DELETE(m_pCamera)
        m_pCamera = None

    if m_pCameraTop:
        NTL_DELETE(m_pCameraTop)
        m_pCameraTop = None

    if m_pWorldEntity:
        GetSceneManager().DeleteEntity(m_pWorldEntity)
        m_pWorldEntity = None

    m_PropContainter.GetInstance().Destroy()

    # destory brush entity
    if dGET_BRUSH_ENTITY():
        GetSceneManager().DeleteEntity(dGET_BRUSH_ENTITY())
        dGET_BRUSH_ENTITY() = None

    # #ifdef WE_CHARACTER_VIEW
    #Character View(By HoDong)
    API_SLTerminate()
    # #endif

    # #ifdef _NTL_PROFILE_ENABLE
    # gui group (profile)
    GetNtlGuiManager().DestroyPLGuiGroup()
    # #endif

    gui.CSetupGUI.Deinit()

    # Spawn manager
    DestroySpawnInstance()

    # visual manager destroy
    if m_pVisualManager:
        m_pVisualManager.Destroy()
        NTL_DELETE(m_pVisualManager)
        m_pVisualManager = None

    # character set destroy
    if m_pCharset:
        RtCharsetClose()
        RwRasterDestroy(m_pCharset)
        m_pCharset = None

    # PL event handler
    if m_pPLEventHandler:
        m_pPLEventHandler.Destroy()
        NTL_DELETE(m_pPLEventHandler)

    GetSoundManager().Release()

    # API_PLInit
    API_PLTerminate()

    # #ifdef WE_CHARACTER_VIEW
    #Character View(By HoDong);
    API_CoreTerminate()
    # #endif

    # Close the event system
    RWS.CEventHandler.UnRegisterStreamChunkHandlers()
    RWS.CEventHandler.Close()

    CNtlApplication.Destroy()

    NTL_RETURNVOID()

def DisplayInfo(self) -> None:
    #if(m_pEventHandler)
    if True:  # scoped block (python does not have those, so here is an if)
        if not dGET_WORLD_PARAM().FlgObjInfoShow:
            return

        caption = [None] * 256  # was RwChar[256]
        iHeight = 0

        rgba: "RwRGBA" = None
        rgba.alpha = 255
        rgba.red = 0
        rgba.green = 0
        rgba.blue = 0

        RtCharsetSetColors(m_pCharset, rgba, m_BackgroundColor)

        RsSprintf(caption, RWSTRING("FPS: %4.2f"), GetFps())
        RsCharsetPrint(m_pCharset, caption, 0, iHeight += 1, rsPRINTPOSTOPRIGHT)

        RsSprintf(caption, RWSTRING("Window Width : %d, Height : %d"), GetScreenWidth(), GetScreenHeight())
        RsCharsetPrint(m_pCharset, caption, 0, iHeight += 1, rsPRINTPOSTOPRIGHT)

        static unsigned __int64 dwAvailPhys, dwTotalPhys, dwAvailVirtual,dwTotalVirtual, dwAvailPageFile, dwTotalPageFile
        static DWORD dwAvailVideo, dwTotalVideo
        dwDataPack = (1024 * 1024)  # MB
        fMemoryCheck = 0.0

        fMemoryCheck -= g_GetElapsedTime()
        if fMemoryCheck < 0.0:
            GetSystemMemorySize(dwAvailPhys, dwTotalPhys, dwAvailVirtual, dwTotalVirtual, dwAvailPageFile, dwTotalPageFile)
            GetVideoMemorySize(dwAvailVideo, dwTotalVideo)
            fMemoryCheck = 0.5

        RsSprintf(caption, RWSTRING("Phys : %I64u/%I64uMB"), (dwTotalPhys - dwAvailPhys) / dwDataPack, dwTotalPhys / dwDataPack)
        RsCharsetPrint(m_pCharset, caption, 0, iHeight += 1, rsPRINTPOSTOPRIGHT)

        RsSprintf(caption, RWSTRING("Virtual : %I64u/%I64uMB"), (dwTotalVirtual - dwAvailVirtual) / dwDataPack, dwTotalVirtual / dwDataPack)
        RsCharsetPrint(m_pCharset, caption, 0, iHeight += 1, rsPRINTPOSTOPRIGHT)

        RsSprintf(caption, RWSTRING("PageFile : %I64u/%I64uMB"), (dwTotalPageFile - dwAvailPageFile) / dwDataPack, dwTotalPageFile / dwDataPack)
        RsCharsetPrint(m_pCharset, caption, 0, iHeight += 1, rsPRINTPOSTOPRIGHT)

        RsSprintf(caption, RWSTRING("Video : %u/%uMB"), (dwTotalVideo - dwAvailVideo) / dwDataPack, dwTotalVideo / dwDataPack)
        RsCharsetPrint(m_pCharset, caption, 0, iHeight += 1, rsPRINTPOSTOPRIGHT)

        Pos = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
        RsSprintf(caption, RWSTRING("%.2f, %.2f, %.2f"), Pos.x, Pos.y, Pos.z)
        RsCharsetPrint(m_pCharset, caption, 0, iHeight += 1, rsPRINTPOSTOPRIGHT)

        RsSprintf(caption, RWSTRING("%.2f mps"), dGET_WORLD_PARAM().WorldCamSpeedPerSec)
        RsCharsetPrint(m_pCharset, caption, 0, iHeight += 1, rsPRINTPOSTOPRIGHT)

        RsSprintf(caption, RWSTRING("%d polys"), dGET_WORLD_PARAM().WorldPolyCnt)
        RsCharsetPrint(m_pCharset, caption, 0, iHeight += 1, rsPRINTPOSTOPRIGHT)

        RsSprintf(caption, RWSTRING("CullTestCnt:%u"), CNtlPLGlobal.m_uiCullTestCnt)
        RsCharsetPrint(m_pCharset, caption, 0, iHeight += 1, rsPRINTPOSTOPRIGHT)

        RsSprintf(caption, RWSTRING("CullTestAtomicCnt:%u"), CNtlPLGlobal.m_uiCullTestAtomicCnt)
        RsCharsetPrint(m_pCharset, caption, 0, iHeight += 1, rsPRINTPOSTOPRIGHT)

        RsSprintf(caption, RWSTRING("RenderAtomicCnt:%u"), CNtlPLGlobal.m_uiRenderAtomicCnt)
        RsCharsetPrint(m_pCharset, caption, 0, iHeight += 1, rsPRINTPOSTOPRIGHT)

        # display field index, sector index of the current camera position
        if m_pCamera and m_pWorldEntity.IsWorking() and m_pWorldEntity.GetActiveWorldType() == AW_HEGITHFIELD:
            CurSecIdx = m_pWorldEntity.GetWorldFieldMgr().GetSectorIdx(Pos)
            RsSprintf(caption, RWSTRING("Field(%d), Sector(%d), PVS(%d)"), m_pWorldEntity.GetWorldFieldMgr().GetFieldIdx(Pos), CurSecIdx, m_pWorldEntity.GetWorldFieldMgr().m_pSectors[CurSecIdx].m_pNtlWorldSectorPVS.GetPVSAppliedNeighborSectorNum(CurSecIdx))
            RsCharsetPrint(m_pCharset, caption, 0, iHeight += 1, rsPRINTPOSTOPRIGHT)

        # display current z vector normalized direction; unit front vector
        if m_pCamera and m_pWorldEntity.IsWorking():
            pFrame = RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)
            pMatrix = RwFrameGetMatrix(pFrame)
            vFront = *RwMatrixGetAt(pMatrix)

            #vFront.y = 0.0f;
            RwV3dNormalize(vFront, vFront)
            RsSprintf(caption, RWSTRING("%.2f, %.2f, %.2f"), vFront.x, vFront.y, vFront.z)
            RsCharsetPrint(m_pCharset, caption, 0, iHeight += 1, rsPRINTPOSTOPRIGHT)

        if m_pEventHandler:
            RsSprintf(caption, RWSTRING("OBJ %d(%d) / EFF %d(%d) / WAT %d(%d)"), m_pEventHandler.m_CntDoodad[0], m_pEventHandler.m_CntDoodad[1], m_pEventHandler.m_CntEffect[0], m_pEventHandler.m_CntEffect[1], m_pEventHandler.m_CntWater[0], m_pEventHandler.m_CntWater[1])
            RsCharsetPrint(m_pCharset, caption, 0, iHeight += 1, rsPRINTPOSTOPRIGHT)

        if m_pWorldEntity.GetWorld() and m_pWorldEntity.GetWorldFieldMgr() and m_pWorldEntity.GetWorldFieldMgr().GetWeatherHandler():
            RsSprintf(caption, RWSTRING("Weather Particle : %d(%d)"), m_pWorldEntity.GetWorldFieldMgr().GetWeatherHandler().GetNumRender(), m_pWorldEntity.GetWorldFieldMgr().GetWeatherHandler().GetNumList())
            RsCharsetPrint(m_pCharset, caption, 0, iHeight += 1, rsPRINTPOSTOPRIGHT)
        if GetSceneManager().GetActiveWorldType() == AW_RWWORLD and CNtlWorldRpLightManager.GetInstance():
            RsSprintf(caption, RWSTRING("RealLight(%d,%d) DummyLight(%d,%d)"), CNtlWorldRpLightManager.GetInstance().GetLightNumStaticRealLoaded(), CNtlWorldRpLightManager.GetInstance().GetLightNumRealLoaded(), CNtlWorldRpLightManager.GetInstance().GetLightNumStaticDummyLoaded(), CNtlWorldRpLightManager.GetInstance().GetLightNumDummyLoaded())
            RsCharsetPrint(m_pCharset, caption, 0, iHeight += 1, rsPRINTPOSTOPRIGHT)

        if dGET_WORLD_PARAM().FlgHeightValueShow:
            v2dPoint: "RwV3d" = None
            pMatView = RwCameraGetViewMatrix(CNtlPLGlobal.m_RwCamera)
            RwV3dTransformPoints(v2dPoint, dGET_COLLISION_INFO().RayIntersectionPt4Terrain, 1, pMatView)
            v2dPoint.x = (v2dPoint.x / v2dPoint.z) * GetScreenWidth() + 10.0
            v2dPoint.y = (v2dPoint.y / v2dPoint.z) * GetScreenHeight()

            RsSprintf(caption, RWSTRING("%.2f"), dGET_COLLISION_INFO().RayIntersectionPt4Terrain.y)
            RsCharsetPrint(m_pCharset, caption, v2dPoint.x, v2dPoint.y)

        if CNtlWorldLTManager.GetInstance():
            CNtlWorldLTManager.GetInstance().RenderUIText(m_pCharset, GetScreenWidth(), GetScreenHeight())

        if m_pEventHandler:
            m_pEventHandler.RenderDisplayInfo(m_pCharset, GetScreenWidth(), GetScreenHeight())

def RenderText(self, vPos, pPrintString, r, g, b, bBackCulling) -> None:
    RenderText(vPos, pPrintString, GetScreenWidth(), GetScreenHeight(), r,g, b, bBackCulling)

def RenderText(self, vPos, pPrintString, uiWidth, uiHeight, r, g, b, bBackCulling) -> None:
    if RwCameraGetCurrentCamera():
        v3: "RwV3d" = None
        RwV3dTransformPoint(v3, vPos, RwCameraGetViewMatrix(RwCameraGetCurrentCamera()))

        if RwCameraGetProjection(RwCameraGetCurrentCamera()) == rwPERSPECTIVE:
            if bBackCulling:
                if v3.z <= 0.0:
                    return

            v3.x = v3.x / v3.z
            v3.y = v3.y / v3.z
            v3.z = v3.z / v3.z

        v2: "RwV2d" = None
        v2.x = v3.x * RwReal(uiWidth)
        v2.y = v3.y * RwReal(uiHeight)

        rgba: "RwRGBA" = None
        rgba.alpha = 255
        rgba.red = r
        rgba.green = g
        rgba.blue = b

        RtCharsetSetColors(m_pCharset, rgba, m_BackgroundColor)
        RsCharsetPrint(m_pCharset, pPrintString, RwInt32(v2.x), RwInt32(v2.y))

def GetNtlCamController(self, IdxCamMode) -> "CNtlWeController":
    if IdxCamMode == 0:
        return CNtlWeController(m_pCamera)
    elif IdxCamMode == 1:
        return CNtlWeController(CNtlWeAvatarController.GetInstance())
    elif IdxCamMode == 2:
        return CNtlWeController(m_pCameraTop)

    return None

# A loaded world keeps the camera at the origin, which is usually below the
# terrain: the ground is back-face culled and only sky and fog are visible.
# Once the field under the camera has streamed in, lift the camera above it.
def PlaceCameraAboveTerrain(self) -> None:
    m_iPlaceCameraFrames -= 1

    pCameraFrame = RwCameraGetFrame(m_pCamera.GetCamera())
    vPos = *RwMatrixGetPos(RwFrameGetMatrix(pCameraFrame))
    fHeight = m_pWorldEntity.GetWorldSectorHeight(vPos)

    # -999 means the sector is not loaded yet
    if fHeight <= dPLACE_CAMERA_INVALID_HEIGHT:
        return

    m_iPlaceCameraFrames = 0

    if vPos.y >= fHeight + dPLACE_CAMERA_MIN_CLEARANCE:
        return

    # a fresh world camera looks at the horizon: tilt it down so the ground is in view
    vRight = [ 1.0, 0.0, 0.0 ]
    vPos.y = fHeight + dPLACE_CAMERA_CLEARANCE
    RwFrameRotate(pCameraFrame, vRight, dPLACE_CAMERA_PITCH, rwCOMBINEREPLACE)
    RwFrameTranslate(pCameraFrame, vPos, rwCOMBINEPOSTCONCAT)

def PickSC(self) -> "VOID":
    if dOKEY(DIK_NUMPADENTER):
        if m_pCamera:
            CreateDirectory(".\\ScreenShot",None)
            systemTime: "SYSTEMTIME" = None
            GetSystemTime(systemTime)

            szBuffer = [None] * 256  # was RwChar[256]
            nYear = systemTime.wYear
            nMonth = systemTime.wMonth
            nDay = systemTime.wDay
            nHour = systemTime.wHour
            nSecond = systemTime.wSecond
            nMinute = systemTime.wMinute
            fMilliseconds = systemTime.wMilliseconds/1000.
            sprintf_s(szBuffer, 256, ".\\ScreenShot\\%d-%d-%d-%d-%d-%d-%4.2f.bmp", nYear, nMonth, nDay, nHour, nSecond, nMinute, fMilliseconds)

            pCamera = m_pCamera.GetCamera()
            if pCamera and strlen(szBuffer) > 0:
                pRaster = RwCameraGetRaster(pCamera)

                API_PL_RasterSaveImage(pRaster, szBuffer)

def Update(self, fTime, fElapsedTime) -> "RwBool":
    if m_pCamera and m_pWorldEntity.IsWorking():

        # #ifdef	WE_CHARACTER_VIEW
        #By HoDong
        CNtlWeControlUi.GetInstance().Update(fElapsedTime)
        # #endif

        # #ifndef WE_CHARACTER_VIEW
        m_pCamera.UpdateControl(fElapsedTime)
        # #endif
        if m_iPlaceCameraFrames > 0:
            PlaceCameraAboveTerrain()

        GetNtlSoundMoodManager().Update(fElapsedTime)

    m_pVisualManager.UpdateBeforeCamera(fElapsedTime)

    if m_pCamera.CameraClear(m_BackgroundColor, rwCAMERACLEARZ | rwCAMERACLEARIMAGE):

        if m_pCamera.PostCameraBeginUpdate(fElapsedTime):
            m_pVisualManager.Update(fElapsedTime)
            m_pVisualManager.Render()

            RwD3D9SetVertexShader(None)
            RwD3D9SetPixelShader(None)

            if m_pEventHandler:
                m_pEventHandler.RenderBrush()
            m_pWorldEntity.Render()
            GetSpawnInstance().Render()

            if m_pEventHandler:
                m_pEventHandler.Render()
            m_pCamera.PostCameraEndUpdate()

        m_pCamera.UpdatePostEffectFilter()
        m_pCamera.UpdateHeatHaze(fElapsedTime)
        m_pCamera.UpdateMotionBlur(fElapsedTime)

        if m_pCamera.MainCameraBeginUpdate(fElapsedTime):
            m_pVisualManager.PostRender()

            DisplayInfo()

            m_pCamera.MainCameraEndUpdate()

        m_pCamera.CameraShowRaster(GetHWnd(), 0)

    dGETFRM().m_pWorldViewDlg.Render()

    # 2009. 3. 23. - Cz
    # Print Screen Key로 Client에서 Screenshot을 찍기 때문에 똑같은 기능을 Tool에서 빼기로함.
    #PickSC();

    return True

def WndProc(self, window, message, wParam, lParam) -> "LRESULT":
    # #ifdef _NTL_PROFILE_ENABLE
    pGuiMgr = CNtlPLGuiManager.GetInstance().GetGuiManager()
    if pGuiMgr:
        pGuiMgr.Win32EventProc(window, message, wParam, lParam)
    # #endif

    GET_KEY_REPEAT = lambda lParam: (lParam & 0x0000ffff)
    match message:
        case WM_KEYDOWN:
            CInputHandler.GetInstance().KeyDownHandler(wParam, GET_KEY_REPEAT(lParam))
        break
        case WM_KEYUP:
            CInputHandler.GetInstance().KeyUpHandler(wParam, GET_KEY_REPEAT(lParam))
        break

        case WM_LBUTTONDOWN:
            CInputHandler.GetInstance().MouseDownHandler(wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), MOUSE_LBTN, False )
        break
        case WM_LBUTTONUP:
            CInputHandler.GetInstance().MouseUpHandler(wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), MOUSE_LBTN, 0)
        break
        case WM_RBUTTONDOWN:
            CInputHandler.GetInstance().MouseDownHandler(wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), MOUSE_RBTN, False)
        break
        case WM_RBUTTONUP:
            CInputHandler.GetInstance().MouseUpHandler(wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), MOUSE_RBTN, 0)
        break

        case WM_LBUTTONDBLCLK:
            CInputHandler.GetInstance().MouseDownHandler(wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), MOUSE_LBTN, True)
        break
        case WM_RBUTTONDBLCLK:
            CInputHandler.GetInstance().MouseDownHandler(wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), MOUSE_RBTN, True)
        break
        case WM_MOUSEWHEEL:
            CInputHandler.GetInstance().MouseWheelHandler(LOWORD(wParam), HIWORD(wParam), GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam))
        break
        case WM_MOUSEMOVE:
            CInputHandler.GetInstance().MouseMoveHandler(wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam))
        break
        case WM_SIZE:
            a = 0
        break

        case _:
            break

    return True
    #return CNtlApplication::WndProc(window, message, wParam, lParam);

def CreateWorldEx(self, FullPathFileName) -> "bool":
    CNtlPLGlobal.m_bCollObjVisible = False
    CNtlPLGlobal.m_bCharacterUpdateVisible = True

    DestroyWorldEx()

    *dGET_WORLD_PARAM() = dGETDOC().m_NtlWorldParam

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    # create property container
    m_PropContainter.GetInstance().Load()

    strPath = dGET_WORLD_PARAM().CurWorkingFolderName
    strTemp = "\\Tool\\SABER\\cript\\Property.ini"
    strPath = strPath + strTemp

    m_WorldPropToolData.LoadIni(strPath.GetBuffer())

    # set resource folder structures
    strcpy(dGET_WORLD_PARAM().WorldProjectFolderName, FullPathFileName.c_str())
    strcat(dGET_WORLD_PARAM().WorldProjectFolderName, "\\")
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)

    _mkdir("fields")
    _mkdir("swap")

    # create a global world param
    if FILE* pFile = fopen("#######.gwp", "wb"):
        # default zero

        dGET_WORLD_PARAM().WorldObjectSerialID = 1
        dGET_WORLD_PARAM().WorldTriggerSerialID = 1
        SaveFileWorldState(dGET_WORLD_PARAM(), pFile)
        fclose(pFile)

    if FILE* pFile = fopen("-------", "wb"):
        PVSFlag = 0
        for i in range(0, dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorNum):
            fwrite(PVSFlag, len(BYTE), 1, pFile)

        fclose(pFile)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    # create world
    SPos = [0.0, 0.0, 0.0]

    m_pWorldEntity = CNtlPLWorldEntity(m_pVisualManager.CreateEntity(PLENTITY_WORLD, "NtlWorld"))
    DBO_ASSERT(m_pWorldEntity, "Entity create failed.")

    m_pWorldEntity.Destroy()
    m_pWorldEntity.CreateWorld(SPos)

    # free camera
    m_pCamera = NTL_NEW CNtlGameCamera
    CNtlPostEffectCamera.SetPostEffectFilters(POST_EFFECT_FILTER_HDR)
    m_pCamera.Create(CNtlApplication.GetScreenWidth(), CNtlApplication.GetScreenHeight(), True, dGET_WORLD_PARAM().WorldNearPlane, dGET_WORLD_PARAM().WorldFarPlane)

    Eye = [0.0, 8.0, 0.0]
    LookAt = [0.0, 0.0, 0.0]

    pCameraFrame = RwCameraGetFrame(m_pCamera.GetCamera())

    CamMat = RwFrameGetMatrix(pCameraFrame)
    LookAt = *RwMatrixGetAt(CamMat)
    RwFrameTranslate(pCameraFrame, Eye, rwCOMBINEPOSTCONCAT)

    CNtlPLGlobal.SetActiveCamera(m_pCamera.GetCamera())

    match m_pWorldEntity.GetActiveWorldType():
        case AW_HEGITHFIELD:
            CNtlPLGlobal.SetActiveWorld(m_pWorldEntity.GetWorld())
        break

    RpWorldAddCamera(CNtlPLGlobal.m_pRpWorld, CNtlPLGlobal.m_RwCamera)

    # top view camera
    m_pCameraTop = NTL_NEW CNtlCameraTop
    m_pCameraTop.SetCamera(m_pCamera.GetCamera())

    # tool event handler
    # 인도어
    # 	switch (m_pWorldEntity->GetActiveWorldType())
    # 	{
    # 	case AW_HEGITHFIELD:
    m_pEventHandler = NTL_NEW CWorldEditorEventHander(GetScreenWidth(), GetScreenHeight())
    m_pEventHandler.Create()
    # 		break;
    # 	case AW_RWWORLD:
    # 		m_pEventHandlerIndoor = NTL_NEW CWorldEditorEventHanderIndoor();
    # 		break;
    # 	}

    #GetSoundManager()->Init(".\\sound\\", 1.0f, 1.0f, 1.0f, 0.5f);

    # create a new PVS data
    #CreateDefaultPVSFile();

    # #ifdef WE_CHARACTER_VIEW
    #Character View(By HoDong)
    CNtlWeAvatarController.GetInstance().CreateControl(m_pCamera, m_pVisualManager)

    CNtlWeControlUi.GetInstance().Create()
    CNtlWeControlUi.GetInstance().SetActiveWeController(m_pCamera)
    CNtlWeControlUi.GetInstance().SetFov(60.)
    CNtlWeControlUi.GetInstance().SetZoomDist(15.0)

    dGET_WORLD_PARAM().WorldCamSpeedPerSec = 100.0
    CNtlWeControlUi.GetInstance().SetSpeed(dGET_WORLD_PARAM().WorldCamSpeedPerSec)

    # #endif

    if m_pWorldEntity.GetActiveWorldType() == AW_RWWORLD:
        CNtlWorldLTManager.CreateInstance()
        CNtlWorldLTManager.GetInstance().Create()

    dGETFRM().m_pBookmarkDlg.CreateBM()

    m_iPlaceCameraFrames = dPLACE_CAMERA_MAX_FRAMES
    return True

def CreateWorldFromFolderEx(self, FullPathFileName) -> "bool":
    CNtlPLGlobal.m_bCollObjVisible = False
    CNtlPLGlobal.m_bCharacterUpdateVisible = True

    DestroyWorldEx()

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    m_PropContainter.GetInstance().Load()

    strPath = dGET_WORLD_PARAM().CurWorkingFolderName
    strTemp = "\\Tool\\SABER\\Script\\Property.ini"
    strPath = strPath + strTemp

    m_WorldPropToolData.LoadIni(strPath.GetBuffer())

    strcpy(dGET_WORLD_PARAM().WorldProjectFolderName, FullPathFileName.c_str())
    strcat(dGET_WORLD_PARAM().WorldProjectFolderName, "\\")
    if _chdir(dGET_WORLD_PARAM().WorldProjectFolderName) == -1:
        .AfxMessageBox("WorldProjectFolderName Error", MB_OK)
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        return False

    cTemp = [None] * 512  # was RwChar[512]
    sprintf_s(cTemp, 512, "SABER(%s-%s)-%s : Nothing is more despicable than respect based on fear-Albert Camus.", dNTL_WORLD_VERSION, dNTL_WORLD_TOOL_MODE, dGET_WORLD_PARAM().WorldProjectFolderName)
    dGETFRM().SetWindowText(cTemp)

    # create a global world param
    if FILE* pFile = fopen("#######.gwp", "rb"):
        LoadFileWorldState(dGET_WORLD_PARAM(), pFile)
        fclose(pFile)

    if FILE* pFile = fopen("-------", "rb"):
        fclose(pFile)
    elif .AfxMessageBox("not exist pvs data. create now?", MB_YESNO) == IDYES:
        if FILE* pFile = fopen("-------", "wb"):
            PVSFlag = 0
            for i in range(0, dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorNum):
                fwrite(PVSFlag, len(BYTE), 1, pFile)

            fclose(pFile)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    # create world
    SPos = [0.0, 0.0, 0.0]

    m_pWorldEntity = CNtlPLWorldEntity(m_pVisualManager.CreateEntity(PLENTITY_WORLD, "NtlWorld"))
    DBO_ASSERT(m_pWorldEntity, "Entity create failed.")

    #m_pWorldEntity->Destroy();
    m_pWorldEntity.CreateWorld(SPos)

    # free camera
    m_pCamera = NTL_NEW CNtlGameCamera
    CNtlPostEffectCamera.SetPostEffectFilters(POST_EFFECT_FILTER_HDR)
    m_pCamera.Create(CNtlApplication.GetScreenWidth(), CNtlApplication.GetScreenHeight(), True, dGET_WORLD_PARAM().WorldNearPlane, dGET_WORLD_PARAM().WorldFarPlane)

    Eye = [0.0, 8.0, 0.0]
    LookAt = [0.0, 0.0, 0.0]

    pCameraFrame = RwCameraGetFrame(m_pCamera.GetCamera())

    CamMat = RwFrameGetMatrix(pCameraFrame)
    LookAt = *RwMatrixGetAt(CamMat)
    RwFrameTranslate(pCameraFrame, Eye, rwCOMBINEPOSTCONCAT)

    CNtlPLGlobal.SetActiveCamera(m_pCamera.GetCamera())

    RpWorldAddCamera(CNtlPLGlobal.m_pRpWorld, CNtlPLGlobal.m_RwCamera)

    # top view camera
    m_pCameraTop = NTL_NEW CNtlCameraTop
    m_pCameraTop.SetCamera(m_pCamera.GetCamera())

    m_pEventHandler = NTL_NEW CWorldEditorEventHander(GetScreenWidth(), GetScreenHeight())
    m_pEventHandler.Create()
    m_pEventHandler.LoadConfig()

    # #ifdef WE_CHARACTER_VIEW

    #Character View(By HoDong)
    CNtlWeAvatarController.GetInstance().CreateControl(m_pCamera, m_pVisualManager)

    CNtlWeControlUi.GetInstance().Create()
    CNtlWeControlUi.GetInstance().SetActiveWeController(m_pCamera)
    CNtlWeControlUi.GetInstance().SetFov(60.)
    CNtlWeControlUi.GetInstance().SetZoomDist(15.0)

    dGET_WORLD_PARAM().WorldCamSpeedPerSec = 100.0
    CNtlWeControlUi.GetInstance().SetSpeed(dGET_WORLD_PARAM().WorldCamSpeedPerSec)
    # #endif

    if m_pWorldEntity.GetActiveWorldType() == AW_RWWORLD:
        CNtlWorldLTManager.CreateInstance()
        CNtlWorldLTManager.GetInstance().Create()

    dGETFRM().m_pBookmarkDlg.CreateBM()

    m_iPlaceCameraFrames = dPLACE_CAMERA_MAX_FRAMES
    return True

def DestroyWorldEx(self) -> None:
    # #ifdef WE_CHARACTER_VIEW
    CNtlWeAvatarController.GetInstance().DestroyControl()

    CNtlWeControlUi.GetInstance().Destroy()
    # #endif

    if m_pEventHandler:
        NTL_DELETE(m_pEventHandler)
        m_pEventHandler = None

    if m_pCamera:
        RpWorldRemoveCamera(CNtlPLGlobal.m_pRpWorld, CNtlPLGlobal.m_RwCamera)

        m_pCamera.Destroy()
        NTL_DELETE(m_pCamera)
        m_pCamera = None

    if m_pCameraTop:
        NTL_DELETE(m_pCameraTop)
        m_pCameraTop = None

    if m_pWorldEntity:
        GetSceneManager().DeleteEntity(m_pWorldEntity)
        m_pWorldEntity = None

    m_PropContainter.GetInstance().Destroy()
