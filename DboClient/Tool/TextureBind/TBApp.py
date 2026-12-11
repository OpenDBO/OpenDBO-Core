# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureBind/TBApp.py

Python module, lovingly hand-ported from `DboClient/Tool/TextureBind/TBApp.cpp` (556 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TBApp import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////

RwBool
psInstallFileSystem(void)
    curDirBuffer = [None] * _MAX_PATH  # was RwChar[_MAX_PATH]
    retValue: "RwUInt32" = None
    RtFileSystem *wfs, *unc

    drivesMask: "RwUInt32" = None
    drive: "RwInt32" = None
    fsName = [None] * 2  # was RwChar[2]

    # get the current directory
    retValue = GetCurrentDirectory(_MAX_PATH, curDirBuffer)
    if 0 == retValue or retValue > _MAX_PATH:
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
                else:
                    return (False)

    return (True)

void
psDebugMessageHandler(RwDebugType type __RWUNUSED__, const RwChar *str)
    OutputDebugString(str)
    OutputDebugString(RWSTRING("\n"))

    return

#////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_pRpWorld = None
    m_pRpLight = None
    m_pRwCamera = None
    m_pRtCharset = None

    m_BackGroundColor.red = 98
    m_BackGroundColor.green = 94
    m_BackGroundColor.blue = 89
    m_BackGroundColor.alpha = 255

    m_ForeGroundColor.red = 0
    m_ForeGroundColor.green = 0
    m_ForeGroundColor.blue = 0
    m_ForeGroundColor.alpha = 255

    m_bRMouseDown = False
    m_nOldX = 0
    m_nOldY = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this


#
# \brief Application 의 Create 및 RenderWare 엔진을 초기화한다.
# \param hWnd		장치가 초기화 될 창의 핸들
# \param nWidth		넓이
# \param nHeight	높이
# \param bZBuffer	Z 버퍼 유무
def Create(self, hWnd, nWidth, nHeight, bZBuffer=True */) -> "RwBool":
    # 변수 저장
    m_hWnd = hWnd
    m_nWidth = nWidth
    m_nHeight = nHeight

    # Renderware Engine init
    if not RwEngineInit( None, rwENGINEINITNOFREELISTS, rsRESOURCESDEFAULTARENASIZE):
        return False

    RwDebugSetHandler(psDebugMessageHandler)
    RwDebugSendMessage(rwDEBUGMESSAGE, "Texture Binding", RWSTRING("Debugging Initialized"))

    # Attach Plugin
    AttachPlugin()

    openParams: "RwEngineOpenParams" = None
    openParams.displayID = hWnd

    # Engine Open
    if not RwEngineOpen(openParams):
        RwEngineTerm()
        return False

    # Engine Start
    if not RwEngineStart():
        return False

    if not RwImageRegisterImageFormat(RWSTRING("bmp"), RtBMPImageRead, RtBMPImageWrite):
        return False

    if not RwImageRegisterImageFormat(RWSTRING("png"), RtPNGImageRead, RtPNGImageWrite):
        return False

    colorTextForeGround = [255, 255, 255, 255]
    colorTextBackGround = [ 64, 64, 64, 0]

    # Char set
    m_pRtCharset = RtCharsetCreate( colorTextForeGround, colorTextBackGround )
    if not m_pRtCharset:
        return False

    CTBTimer.StartTimer()

    BBox: "RwBBox" = None
    BBox.inf.x = BBox.inf.y = BBox.inf.z = -1000.
    BBox.sup.x = BBox.sup.y = BBox.sup.z = 1000.

    # World & Camera & Light Create
    if m_pRpWorld = RpWorldCreate(BBox):
        if m_pRwCamera = CameraCreate( nWidth, nHeight, True ):
            RwCameraSetProjection(m_pRwCamera, rwPERSPECTIVE)

            RwCameraSetFarClipPlane(m_pRwCamera, 100000.)
            RwCameraSetNearClipPlane(m_pRwCamera, 0.001)
            RwCameraSetFogDistance(m_pRwCamera, 100000.)

            fViewWindow = RwTan(TB_DEG2RAD(60. * 0.5))
            vw: "RwV2d" = None
            vw.x = fViewWindow
            vw.y = (nHeight * fViewWindow) / nWidth

            RwCameraSetViewWindow(m_pRwCamera, vw)

            RwD3D9CameraAttachWindow(m_pRwCamera, m_hWnd)

            RpWorldAddCamera(m_pRpWorld, m_pRwCamera)

        m_pRpLight = RpLightCreate(rpLIGHTAMBIENT)
        RpWorldAddLight(m_pRpWorld, m_pRpLight)

        m_pRpLight = RpLightCreate(rpLIGHTDIRECTIONAL)
        if m_pRpLight:
            frame: "RwFrame" = None

            frame = RwFrameCreate()
            if frame:
                RpLightSetFrame(m_pRpLight, frame)

                RpWorldAddLight(m_pRpWorld, m_pRpLight)

    if RtFSManagerOpen(RTFSMAN_UNLIMITED_NUM_FS) != False:
        if not psInstallFileSystem():
            return (False)
    else:
        return (False)

    m_pBindingTexManager.Create()

    return True

def Destroy(self) -> None:
    RtFSManagerClose()

    m_pBindingTexManager.Destroy()

    RpWorldForAllLights(m_pRpWorld, CTBApp.DestroyLight, m_pRpWorld)

    if m_pRwCamera and m_pRpWorld:
        RpWorldRemoveCamera(m_pRpWorld, m_pRwCamera)

        CameraDestroy( m_pRwCamera )

    # World Destroy
    if m_pRpWorld:
        RpWorldDestroy(m_pRpWorld)

    # Character set Destroy
    if m_pRtCharset:
        RtCharsetClose()
        RwRasterDestroy(m_pRtCharset)
        m_pRtCharset = None

    RwEngineStop()
    RwEngineClose()
    RwEngineTerm()

def PreTranslateMessage(self, window, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_MOUSEWHEEL:
            zDelta = GET_WHEEL_DELTA_WPARAM(wParam) * 0.5

            RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).z += zDelta
            RwMatrixUpdate(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera)))
            RwFrameUpdateObjects(RwCameraGetFrame(m_pRwCamera))
        break
        case WM_RBUTTONDOWN:
            m_bRMouseDown = True
            m_nOldX = LOWORD(lParam)
            m_nOldY = HIWORD(lParam)
        break
        case WM_RBUTTONUP:
            m_bRMouseDown = False
        break
        case WM_MOUSEMOVE:
            if not m_bRMouseDown:
                break

            nX = LOWORD(lParam)
            nY = HIWORD(lParam)

            # 새 좌표 - 이전 좌표
            nMovedX = nX - m_nOldX
            nMovedY = nY - m_nOldY

            # 좌표 갱신
            m_nOldX = nX
            m_nOldY = nY

            RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).x += nMovedX
            RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).y += nMovedY
            RwMatrixUpdate(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera)))
            RwFrameUpdateObjects(RwCameraGetFrame(m_pRwCamera))
        break
        case _:
            break

    return True

def OnIdle(self) -> "RwBool":
    CTBTimer.UpdateTimer()

    m_fTime = CTBTimer.GetAppTime()
    m_fElapsedTime = CTBTimer.GetElapsedTime()
    m_fFps = CTBTimer.GetFps()

    if Update( m_fTime, m_fElapsedTime ):
        return False

    return True

def Resize(self, nWidth, nHeight, bZBuffer) -> "RwBool":
    return True

def Update(self, fTime, fElapsedTime) -> "RwBool":
    if RwCameraClear(m_pRwCamera, m_BackGroundColor, rwCAMERACLEARZ | rwCAMERACLEARIMAGE):
        if RwCameraBeginUpdate(m_pRwCamera):
            m_pBindingTexManager.RenderPerspective( m_pRwCamera )

            # 화면에 정보 표시
            DisplayInfo()

            RwCameraEndUpdate(m_pRwCamera)

        RwCameraShowRaster( m_pRwCamera, m_hWnd, 0 )

    return True

def LoadTexFromPath(self, type, size, strPath) -> "RwBool":
    # Path 지정
    bLoad = m_pBindingTexManager.LoadTexFromPath( type, size, strPath )

    if bLoad:
        RwMatrixGetRight(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).x = 1.0
        RwMatrixGetRight(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).y = 0.0
        RwMatrixGetRight(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).z = 0.0
        RwMatrixGetUp(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).x = 0.0
        RwMatrixGetUp(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).y = 1.0
        RwMatrixGetUp(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).z = 0.0
        RwMatrixGetAt(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).x = 0.0
        RwMatrixGetAt(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).y = 0.0
        RwMatrixGetAt(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).z = 1.0
        RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).x = m_pBindingTexManager.GetWidth() / 2.
        RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).y = m_pBindingTexManager.GetHeight() / 2.
        RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).z = -1024.0
        RwMatrixUpdate(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera)))
        RwFrameUpdateObjects(RwCameraGetFrame(m_pRwCamera))

    return bLoad

def SaveTexCurrentData(self, size, strPath) -> "RwBool":
    bSave = m_pBindingTexManager.SaveTexCurrentData( size, m_pRwCamera, strPath )

    return bSave

def AttachPlugin(self) -> "RwBool":
    if not RpWorldPluginAttach():
        return False

    return True

def DisplayInfo(self) -> None:
    caption = [0,]

    sprintf_s( caption, 256, "FPS : %.2f", CTBTimer.GetFps())
    RsCharsetPrint(m_pRtCharset, caption, 0, 0, rsPRINTPOSTOPRIGHT)

    camPos: "RwV3d" = None

    cameraFrame = RwCameraGetFrame(m_pRwCamera)
    cameraMatrix = RwFrameGetMatrix(cameraFrame)

    camPos = *RwMatrixGetPos(cameraMatrix)
    sprintf_s( caption, 256, "CAMERA POS : %.2f, %.2f, %.2f", camPos.x, camPos.y, camPos.z )

    RsCharsetPrint(m_pRtCharset, caption, 0, 0, rsPRINTPOSBOTTOMLEFT )

def CameraCreate(self, nWidth, nHeight, bZBuffer) -> "RwCamera":
    camera: "RwCamera" = None

    camera = RwCameraCreate()
    if camera:
        RwCameraSetFrame(camera, RwFrameCreate())

        RwCameraSetRaster(camera, RwRasterCreate(nWidth, nHeight, 0, rwRASTERTYPECAMERA))

        if bZBuffer:
            RwCameraSetZRaster(camera, RwRasterCreate(nWidth, nHeight, 0, rwRASTERTYPEZBUFFER))

        #
        # Check everything is valid...
        if RwCameraGetFrame(camera) and RwCameraGetRaster(camera) and (not bZBuffer or RwCameraGetZRaster(camera)):
            #
            # Everything OK...
            return camera

    #
    # Error - so clean up...
    CameraDestroy(camera)

    return None

def CameraDestroy(self, pRwCamera) -> "VOID":
    if pRwCamera:
        raster: "RwRaster" = None
        frame: "RwFrame" = None

        frame = RwCameraGetFrame(pRwCamera)
        if frame:
            RwCameraSetFrame(pRwCamera, None)

            RwFrameDestroy(frame)

        raster = RwCameraGetRaster(pRwCamera)
        if raster:
            RwRasterDestroy(raster)

            RwCameraSetRaster(pRwCamera, None)

        raster = RwCameraGetZRaster(pRwCamera)
        if raster:
            RwRasterDestroy(raster)

            RwCameraSetZRaster(pRwCamera, None)

        RwCameraDestroy(pRwCamera)

    return

def DestroyLight(self, light, data) -> "RpLight":
    frame: "RwFrame" = None

    RpWorldRemoveLight(data, light)

    frame = RpLightGetFrame(light)
    if frame:
        RpLightSetFrame(light, None)

        RwFrameDestroy(frame)

    RpLightDestroy(light)

    return light
