# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/WorldViewDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/WorldViewDlg.cpp` (1810 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)

from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)

from NtlMath import *  # noqa: F403 (it is fine)
from NtlCamera import *  # noqa: F403 (it is fine)

from NtlWorldPlugin import *  # noqa: F403 (it is fine)
from NtlWorldCommon import *  # noqa: F403 (it is fine)
from NtlWorldInterface import *  # noqa: F403 (it is fine)
from NtlWorldMaterialPlugin import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager4RwWorld import *  # noqa: F403 (it is fine)
from NtlWorldBlockManager import *  # noqa: F403 (it is fine)

from NtlPLRenderState import *  # noqa: F403 (it is fine)

from NtlPLRenderGeometry import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLHeatHaze import *  # noqa: F403 (it is fine)

from NtlPostEffectCamera import *  # noqa: F403 (it is fine)

from NtlWeControlUi import *  # noqa: F403 (it is fine)

from ProgressWnd import *  # noqa: F403 (it is fine)

from GamePropVisibleDlg import *  # noqa: F403 (it is fine)

from WorldViewDlg import *  # noqa: F403 (it is fine)

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CWorldViewDlg::IDD, pParent)
        ,m_pRpWorld(None)
,m_pRwCamera(None)
,m_pRpLight(None)
,m_pRwTexCamera(None)
,m_pRwTexWorldMap(None)
,m_pRwTexWorldTile(None)
,m_pRwTexWorldTileSelect(None)
,m_pRwTexWorldLoading(None)
,m_fCameraScale(1.0)
,m_pGamePropVisibleDlg(None)
    m_vCameraPos.x = m_vCameraPos.y = m_vCameraPos.z = 0.0

def __del__(self):
    DestoryWorldViewResource()

def InitializeWorldData(self) -> None:
    CreateWorldViewResource()

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    m_CBBoxSelect.SetCurSel(2)

    UpdateData(False)

    return True

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_CHECK_FIELD, m_BtnField)
    DDX_Control(pDX, IDC_CHECK_SECTOR, m_BtnSector)
    DDX_Control(pDX, IDC_CHECK_BLOCK, m_BtnBlock)
    DDX_Control(pDX, IDC_COMBO_SELECT, m_CBBoxSelect)
    DDX_Control(pDX, IDC_CHECK_ACTIVE, m_BtnActive)
    DDX_Control(pDX, IDC_CHECK_PROP, m_BtnPropVisible)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # prevent keys; escape, return
    if pMsg.message == WM_KEYDOWN:
        match pMsg.wParam:
            case VK_SPACE:
                ResetSelectBlock()
                return True
            case VK_ESCAPE:
                return True
            case VK_RETURN:
                return True
    return CDialog.PreTranslateMessage(pMsg)

def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_CLOSE:
            ResetSelectBlock()

            m_BtnActive.SetCheck(False)

            UpdateData(False)

            break

        case WM_SHOWWINDOW:
            break

    return CDialog.WindowProc(message, wParam, lParam)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedBtnLoadWorldMap):
        def ON_WM_SIZE():
            def ON_WM_LBUTTONDOWN():
                def ON_WM_LBUTTONUP():
                    def ON_WM_MOUSEMOVE():
                        def ON_WM_MOUSEWHEEL():
                            def ON_WM_KILLFOCUS():
                                def ON_WM_ACTIVATE():
                                    def ON_WM_RBUTTONDOWN():
                                        def ON_WM_RBUTTONUP():
                                            def ON_BN_CLICKED(arg0, OnBnClickedBtnSaberCamera):
                                                def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeComboSelect):
                                                    def ON_BN_CLICKED(arg0, OnBnClickedCheckProp):
                                                        def END_MESSAGE_MAP():

                                                            def CreateWorldViewResource(self) -> None:
                                                                if dGET_WORLD_PARAM().WorldSizeHalf == 0 and m_pRpWorld:
                                                                    return

                                                                rtView: "CRect" = None
                                                                GetDlgItem(IDC_VIEW).GetClientRect(rtView)

                                                                BBox: "RwBBox" = None
                                                                BBox.inf.x = BBox.inf.y = BBox.inf.z = -(RwReal(dGET_WORLD_PARAM().WorldSize) * 0.5)
                                                                BBox.sup.x = BBox.sup.y = BBox.sup.z = (RwReal(dGET_WORLD_PARAM().WorldSize) * 0.5)

                                                                m_pRpWorld = RpWorldCreate(BBox)
                                                                DBO_ASSERT(m_pRpWorld, "World create failed.")
                                                                if m_pRpWorld:
                                                                    m_pRwCamera = RwCameraCreate()
                                                                    if m_pRwCamera:
                                                                        RwCameraSetFrame(m_pRwCamera, RwFrameCreate())
                                                                        RwCameraSetRaster(m_pRwCamera, RwRasterCreate(rtView.Width(), rtView.Height(), 0, rwRASTERTYPECAMERA))
                                                                        RwCameraSetZRaster(m_pRwCamera, RwRasterCreate(rtView.Width(), rtView.Height(), 0, rwRASTERTYPEZBUFFER))

                                                                        RwCameraSetProjection(m_pRwCamera, rwPERSPECTIVE)

                                                                        RwCameraSetFarClipPlane(m_pRwCamera, RwReal(dGET_WORLD_PARAM().WorldSize))
                                                                        RwCameraSetNearClipPlane(m_pRwCamera, 0.001)

                                                                        vw: "RwV2d" = None
                                                                        vw.x = 0.5  #static_cast<RwReal>(rtView.Width()) * 0.5f / (static_cast<RwReal>(rtView.Width()) + static_cast<RwReal>(rtView.Height()));
                                                                        vw.y = 0.5  #static_cast<RwReal>(rtView.Height()) * 0.5f / (static_cast<RwReal>(rtView.Width()) + static_cast<RwReal>(rtView.Height()));
                                                                        RwCameraSetViewWindow(m_pRwCamera, vw)

                                                                        RwD3D9CameraAttachWindow(m_pRwCamera, GetDlgItem(IDC_VIEW).GetSafeHwnd())

                                                                        RpWorldAddCamera(m_pRpWorld, m_pRwCamera)
                                                                    m_pRpLight = RpLightCreate(rpLIGHTAMBIENT)
                                                                    RpWorldAddLight(m_pRpWorld, m_pRpLight)

                                                                    # 3+--------------+1
                                                                    #  |			   |
                                                                    #  |			   |
                                                                    #  |			   |
                                                                    #  |			   |
                                                                    #  |              |
                                                                    # 2+--------------+0

                                                                    m_bboxWorld = BBox


                                                                    m_pRwTexCamera = CNtlPLResourceManager.GetInstance().LoadTexture("CameraField", "\\Tool\\SABER\\Texture\\UI\\")
                                                                    DBO_ASSERT(m_pRwTexCamera, "Texture load failed.")

                                                                    RwTextureSetFilterMode(m_pRwTexCamera, rwFILTERLINEARMIPLINEAR)

                                                                    m_pRwTexWorldTile = CNtlPLResourceManager.GetInstance().LoadTexture("CameraField", "\\Tool\\SABER\\Texture\\UI\\")
                                                                    DBO_ASSERT(m_pRwTexWorldTile, "Texture load failed.")

                                                                    RwTextureSetFilterMode(m_pRwTexWorldTile, rwFILTERLINEARMIPLINEAR)

                                                                    m_pRwTexWorldTileSelect = CNtlPLResourceManager.GetInstance().LoadTexture("CameraField", "\\Tool\\SABER\\Texture\\UI\\")
                                                                    DBO_ASSERT(m_pRwTexWorldTileSelect, "Texture load failed.")

                                                                    RwTextureSetFilterMode(m_pRwTexWorldTileSelect, rwFILTERLINEARMIPLINEAR)

                                                                    m_pRwTexWorldLoading = CNtlPLResourceManager.GetInstance().LoadTexture("CameraField", "\\Tool\\SABER\\Texture\\UI\\")
                                                                    DBO_ASSERT(m_pRwTexWorldLoading, "Texture load failed.")

                                                                    RwTextureSetFilterMode(m_pRwTexWorldLoading, rwFILTERLINEARMIPLINEAR)

                                                                    RwMatrixSetIdentity(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera)))
                                                                    RwMatrixGetRight(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).x = 1.0
                                                                    RwMatrixGetRight(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).y = 0.0
                                                                    RwMatrixGetRight(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).z = 0.0
                                                                    RwMatrixGetUp(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).x = 0.0
                                                                    RwMatrixGetUp(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).y = 0.0
                                                                    RwMatrixGetUp(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).z = 1.0
                                                                    RwMatrixGetAt(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).x = 0.0
                                                                    RwMatrixGetAt(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).y = -1.0
                                                                    RwMatrixGetAt(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).z = 0.0
                                                                    RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).x = m_vCameraPos.x
                                                                    RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).y = m_vCameraPos.y = (RwReal(dGET_WORLD_PARAM().WorldSize) - m_fCameraScale)
                                                                    RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).z = m_vCameraPos.z
                                                                    RwMatrixUpdate(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera)))
                                                                    RwFrameUpdateObjects(RwCameraGetFrame(m_pRwCamera))

                                                                if not m_pGamePropVisibleDlg:
                                                                    m_pGamePropVisibleDlg = CGamePropVisibleDlg
                                                                    m_pGamePropVisibleDlg.Create(CGamePropVisibleDlg.IDD, GetDesktopWindow())

                                                                OnSize(0, 512, 512)

def DestoryWorldViewResource(self) -> None:
    if m_pGamePropVisibleDlg:
        m_pGamePropVisibleDlg.DestroyWindow()
        del m_pGamePropVisibleDlg
        m_pGamePropVisibleDlg = None
    if m_pRwTexCamera:
        CNtlPLResourceManager.GetInstance().UnLoadTexture(m_pRwTexCamera)
        m_pRwTexCamera = None
    if m_pRwTexWorldMap:
        CNtlPLResourceManager.GetInstance().UnLoadTexture(m_pRwTexWorldMap)
        m_pRwTexWorldMap = None
    if m_pRwTexWorldTile:
        CNtlPLResourceManager.GetInstance().UnLoadTexture(m_pRwTexWorldTile)
        m_pRwTexWorldTile = None
    if m_pRwTexWorldTileSelect:
        CNtlPLResourceManager.GetInstance().UnLoadTexture(m_pRwTexWorldTileSelect)
        m_pRwTexWorldTileSelect = None
    if m_pRwTexWorldLoading:
        CNtlPLResourceManager.GetInstance().UnLoadTexture(m_pRwTexWorldLoading)
        m_pRwTexWorldLoading = None


    if m_pRpWorld:
        if m_pRpLight:
            RpWorldRemoveLight(m_pRpWorld, m_pRpLight)
            RpLightDestroy(m_pRpLight)
            m_pRpLight = None

        if m_pRwCamera:
            RpWorldRemoveCamera(m_pRpWorld, m_pRwCamera)

            pRwRasterZ = RwCameraGetZRaster(m_pRwCamera); RwCameraSetZRaster(m_pRwCamera, None)
            pRwRaster = RwCameraGetRaster(m_pRwCamera); RwCameraSetRaster(m_pRwCamera, None)
            pRwFrame = RwCameraGetFrame(m_pRwCamera); RwCameraSetFrame(m_pRwCamera, None)

            if pRwRasterZ:
                RwRasterDestroy(pRwRasterZ)

            if pRwRaster:
                RwRasterDestroy(pRwRaster)

            if pRwFrame:
                RwFrameDestroy(pRwFrame)

            RwCameraDestroy(m_pRwCamera)
            m_pRwCamera = None

        RpWorldDestroy(m_pRpWorld)
        m_pRpWorld = None

def Render(self) -> None:
    if IsWindowVisible() and m_pRpWorld and m_pRwCamera:
        RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).x = m_vCameraPos.x
        RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).y = m_vCameraPos.y = (RwReal(dGET_WORLD_PARAM().WorldSize) - m_fCameraScale)
        RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(m_pRwCamera))).z = m_vCameraPos.z
        RwMatrixUpdate(RwFrameGetLTM(RwCameraGetFrame(m_pRwCamera)))
        RwFrameUpdateObjects(RwCameraGetFrame(m_pRwCamera))

        rgbaBackGround = [ 150, 150, 150, 255 ]
        if RwCameraClear(m_pRwCamera, rgbaBackGround, rwCAMERACLEARZ | rwCAMERACLEARIMAGE):
            if RwCameraBeginUpdate(m_pRwCamera):
                RwReal fWrapU, fWrapV

                BeginFogState(False)

                RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
                RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

                RenderRwBBox(m_pRwTexWorldMap, m_bboxWorld, 1.0, 1.0, 255, 255, 255, 255)

                iSup = RwInt32MINVAL
                iInf = RwInt32MAXVAL
                for i in range(0, 49):
                    if GetSceneManager().GetWorld().GetWorldFieldMgr().m_Fields7x7[1][i] == -1:
                        continue
                    if GetSceneManager().GetWorld().GetWorldFieldMgr().m_Fields7x7[1][i] > iSup:
                        iSup = GetSceneManager().GetWorld().GetWorldFieldMgr().m_Fields7x7[0][i]
                    if GetSceneManager().GetWorld().GetWorldFieldMgr().m_Fields7x7[1][i] < iInf:
                        iInf = GetSceneManager().GetWorld().GetWorldFieldMgr().m_Fields7x7[0][i]

                bboxLoadedFields: "RwBBox" = None
                bboxLoadedFields.inf.x = RwReal((iInf % dGET_WORLD_PARAM().WorldFieldNum) * dGET_WORLD_PARAM().WorldFieldSize) - dGET_WORLD_PARAM().WorldSizeHalf
                bboxLoadedFields.inf.z = RwReal((iInf / dGET_WORLD_PARAM().WorldFieldNum) * dGET_WORLD_PARAM().WorldFieldSize) - dGET_WORLD_PARAM().WorldSizeHalf
                bboxLoadedFields.sup.x = RwReal((iSup % dGET_WORLD_PARAM().WorldFieldNum + 1) * dGET_WORLD_PARAM().WorldFieldSize) - dGET_WORLD_PARAM().WorldSizeHalf
                bboxLoadedFields.sup.z = RwReal((iSup / dGET_WORLD_PARAM().WorldFieldNum + 1) * dGET_WORLD_PARAM().WorldFieldSize) - dGET_WORLD_PARAM().WorldSizeHalf

                CLAMP(bboxLoadedFields.inf.x, m_bboxWorld.inf.x, m_bboxWorld.sup.x)
                CLAMP(bboxLoadedFields.inf.z, m_bboxWorld.inf.z, m_bboxWorld.sup.z)
                CLAMP(bboxLoadedFields.sup.x, m_bboxWorld.inf.x, m_bboxWorld.sup.x)
                CLAMP(bboxLoadedFields.sup.z, m_bboxWorld.inf.z, m_bboxWorld.sup.z)

                fWrapU = (bboxLoadedFields.sup.x - bboxLoadedFields.inf.x) / RwReal(dGET_WORLD_PARAM().WorldFieldSize)
                fWrapV = (bboxLoadedFields.sup.z - bboxLoadedFields.inf.z) / RwReal(dGET_WORLD_PARAM().WorldFieldSize)
                RenderRwBBox(m_pRwTexWorldLoading, bboxLoadedFields, 1.0/*fWrapU*/, 1.0/*fWrapV*/, 255, 0, 0, 255)

                iBlockSize = GetBlockSize()
                if iBlockSize and not IsSelectEmpty():
                    fWrapU = (m_bboxSelectBlock.sup.x - m_bboxSelectBlock.inf.x) / RwReal(iBlockSize)
                    fWrapV = (m_bboxSelectBlock.sup.z - m_bboxSelectBlock.inf.z) / RwReal(iBlockSize)
                    RenderRwBBox(m_pRwTexWorldTileSelect, m_bboxSelectBlock, fWrapU, fWrapV, 255, 255, 255, 255)

                if m_BtnBlock.GetCheck():
                    fWrapV = fWrapU = RwReal(dGET_WORLD_PARAM().WorldSize) / RwReal(dGET_WORLD_PARAM().WorldBlockSize)
                    RenderRwBBox(m_pRwTexWorldTile, m_bboxWorld, fWrapU, fWrapV, 255, 104, 104, 104)

                if m_BtnSector.GetCheck():
                    fWrapV = fWrapU = RwReal(dGET_WORLD_PARAM().WorldSize) / RwReal(dGET_WORLD_PARAM().WorldSectorSize)
                    RenderRwBBox(m_pRwTexWorldTile, m_bboxWorld, fWrapU, fWrapV, 255, 0, 255, 0)

                if m_BtnField.GetCheck():
                    fWrapV = fWrapU = RwReal(dGET_WORLD_PARAM().WorldSize) / RwReal(dGET_WORLD_PARAM().WorldFieldSize)
                    RenderRwBBox(m_pRwTexWorldTile, m_bboxWorld, fWrapV, fWrapU, 255, 255, 0, 0)

                if m_BtnPropVisible.GetCheck():
                    RenderVisibleProp(m_pGamePropVisibleDlg.GetFlags(), bboxLoadedFields, RwReal(dGET_WORLD_PARAM().WorldBlockSize))

                bboxCamera: "RwBBox" = None
                bboxCamera.sup = bboxCamera.inf = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
                bboxCamera.inf.x -= 32.0
                bboxCamera.inf.y = 0.0
                bboxCamera.inf.z -= 32.0
                bboxCamera.sup.x += 32.0
                bboxCamera.sup.y = 0.0
                bboxCamera.sup.z += 32.0
                RenderRwBBox(m_pRwTexCamera, bboxCamera, 1.0, 1.0, 255, 255, 255, 255)

                RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
                RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

                EndFogState()

                RwCameraEndUpdate(m_pRwCamera)
            RwCameraShowRaster(m_pRwCamera, GetDlgItem(IDC_VIEW).GetSafeHwnd(), None)

def UpdateMainView(self) -> None:
    if not m_BtnActive.GetCheck() or GetBlockMode() == EBLOCK_MODE_NONE:
        return

    if dGET_MOUSE().GetLBOnce():
        fDist = RwRealMAXVAL
        bboxSelect: "RwBBox" = None
        bPicked = False

        static RwImVertexIndex indices[36] =
            0, 2, 1, 1, 2, 3, 4, 6, 0, 0, 6, 2, 5, 7, 4, 4, 7, 6,
            1, 3, 5, 5, 3, 7, 4, 0, 5, 5, 0, 1, 2, 6, 3, 3, 6, 7

        ptPickScreen: "RwV2d" = None
        ptPickScreen.x = dGET_MOUSE().GetPosClicked().x
        ptPickScreen.y = dGET_MOUSE().GetPosClicked().y

        rayCamera: "RwLine" = None
        RwCameraCalcPixelRay(CNtlPLGlobal.m_RwCamera, rayCamera, ptPickScreen)

        RwV3d vDirRay, vRayDeltha
        RwV3dSubMacro(vRayDeltha, rayCamera.end, rayCamera.start)
        RwV3dNormalize(vDirRay, vRayDeltha)

        fCheckSize = RwReal(GetBlockSize())
        pFieldMgr = dGETMGR()
        bbox = RpNtlCameraFrustumGetStandardBBox(CNtlPLGlobal.m_RwCamera, RwInt32(fCheckSize))

        while True:  # was: for(RwReal sz = bbox.inf.z; sz < bbox.sup.z; sz += fCheckSize)  TODO(snake): figure out what this loop does
            while True:  # was: for(RwReal sx = bbox.inf.x; sx < bbox.sup.x; sx += fCheckSize)  TODO(snake): figure out what this loop does
                bboxCheck: "RwBBox" = None
                iTemp = 0
                avTemp = [None] * 32  # was RwV3d[32]

                while True:  # was: for(RwReal z = sz; z < sz + fCheckSize; z += static_cast<RwReal>(dGET_WORLD_PARAM()->WorldBlockSize))  TODO(snake): figure out what this loop does
                    while True:  # was: for(RwReal x = sx; x < sx + fCheckSize; x += static_cast<RwReal>(dGET_WORLD_PARAM()->WorldBlockSize))  TODO(snake): figure out what this loop does
                        vPos: "RwV3d" = None
                        vPos.x = x
                        vPos.z = z

                        sNtlBlockProp: "sNTL_BLOCK_PROP" = None
                        if pFieldMgr.GetWorldBlockManager().GetABlockProp(vPos, sNtlBlockProp):
                            if sNtlBlockProp._BBox.sup.y == RwRealMINVAL or sNtlBlockProp._BBox.inf.y == RwRealMAXVAL:
                                continue

                            avTemp[iTemp += 1] = sNtlBlockProp._BBox.inf
                            avTemp[iTemp += 1] = sNtlBlockProp._BBox.sup

                if iTemp != 0:
                    RwBBoxCalculate(bboxCheck, avTemp, iTemp)

                    bboxCheck.inf.x = sx
                    bboxCheck.inf.z = sz
                    bboxCheck.sup.x = sx + fCheckSize
                    bboxCheck.sup.z = sz + fCheckSize

                    avVertices = [None] * 8  # was RwV3d[8]
                    for i in range(0, 8):
                        avVertices[i].x = (i & 1 ? bboxCheck.sup.x : bboxCheck.inf.x)
                        avVertices[i].y = (i & 2 ? bboxCheck.sup.y : bboxCheck.inf.y)
                        avVertices[i].z = (i & 4 ? bboxCheck.sup.z : bboxCheck.inf.z)

                    fTemp = 0.0
                    while True:  # was: for(int i = 0; i < 36; i += 3)  TODO(snake): figure out what this loop does
                        if RtIntersectionLineTriangle(rayCamera.start, vRayDeltha, avVertices[indices[i]], avVertices[indices[i + 1]], avVertices[indices[i + 2]], fTemp):
                            if fTemp < fDist:
                                fDist = fTemp
                                bboxSelect = bboxCheck
                                bPicked = True

        if bPicked:
            m_bboxSelectBlock.inf = bboxSelect.inf
            m_bboxSelectBlock.inf.y = 0.0
            m_bboxSelectBlock.sup = bboxSelect.sup
            m_bboxSelectBlock.sup.y = 0.0

    if dGET_MOUSE().GetBehavior(MB_LBDN) and dGET_MOUSE().GetBehavior(MB_MOVE):
        fDist = RwRealMAXVAL
        bboxSelect: "RwBBox" = None
        bPicked = False

        static RwImVertexIndex indices[36] =
            0, 2, 1, 1, 2, 3, 4, 6, 0, 0, 6, 2, 5, 7, 4, 4, 7, 6,
            1, 3, 5, 5, 3, 7, 4, 0, 5, 5, 0, 1, 2, 6, 3, 3, 6, 7

        ptPickScreen: "RwV2d" = None
        ptPickScreen.x = dGET_MOUSE().GetCusPos().x
        ptPickScreen.y = dGET_MOUSE().GetCusPos().y

        rayCamera: "RwLine" = None
        RwCameraCalcPixelRay(CNtlPLGlobal.m_RwCamera, rayCamera, ptPickScreen)

        RwV3d vDirRay, vRayDeltha
        RwV3dSubMacro(vDirRay, rayCamera.end, rayCamera.start)
        RwV3dSubMacro(vRayDeltha, dGET_COLLISION_INFO().RayIntersectionPt4Terrain, rayCamera.start)

        RwV3dNormalize(vDirRay, vDirRay)

        fCheckSize = RwReal(GetBlockSize())
        pFieldMgr = dGETMGR()
        bbox = RpNtlCameraFrustumGetStandardBBox(CNtlPLGlobal.m_RwCamera, RwInt32(fCheckSize))

        while True:  # was: for(RwReal sz = bbox.inf.z; sz < bbox.sup.z; sz += fCheckSize)  TODO(snake): figure out what this loop does
            while True:  # was: for(RwReal sx = bbox.inf.x; sx < bbox.sup.x; sx += fCheckSize)  TODO(snake): figure out what this loop does
                bboxCheck: "RwBBox" = None
                iTemp = 0
                avTemp = [None] * 32  # was RwV3d[32]

                while True:  # was: for(RwReal z = sz; z < sz + fCheckSize; z += static_cast<RwReal>(dGET_WORLD_PARAM()->WorldBlockSize))  TODO(snake): figure out what this loop does
                    while True:  # was: for(RwReal x = sx; x < sx + fCheckSize; x += static_cast<RwReal>(dGET_WORLD_PARAM()->WorldBlockSize))  TODO(snake): figure out what this loop does
                        vPos: "RwV3d" = None
                        vPos.x = x
                        vPos.z = z

                        sNtlBlockProp: "sNTL_BLOCK_PROP" = None
                        if pFieldMgr.GetWorldBlockManager().GetABlockProp(vPos, sNtlBlockProp):
                            if sNtlBlockProp._BBox.sup.y == RwRealMINVAL or sNtlBlockProp._BBox.inf.y == RwRealMAXVAL:
                                continue

                            avTemp[iTemp += 1] = sNtlBlockProp._BBox.inf
                            avTemp[iTemp += 1] = sNtlBlockProp._BBox.sup

                if iTemp != 0:
                    RwBBoxCalculate(bboxCheck, avTemp, iTemp)

                    bboxCheck.inf.x = sx
                    bboxCheck.inf.z = sz
                    bboxCheck.sup.x = sx + fCheckSize
                    bboxCheck.sup.z = sz + fCheckSize

                    avVertices = [None] * 8  # was RwV3d[8]
                    for i in range(0, 8):
                        avVertices[i].x = (i & 1 ? bboxCheck.sup.x : bboxCheck.inf.x)
                        avVertices[i].y = (i & 2 ? bboxCheck.sup.y : bboxCheck.inf.y)
                        avVertices[i].z = (i & 4 ? bboxCheck.sup.z : bboxCheck.inf.z)

                    fTemp = 0.0
                    while True:  # was: for(int i = 0; i < 36; i += 3)  TODO(snake): figure out what this loop does
                        if RtIntersectionLineTriangle(rayCamera.start, vRayDeltha, avVertices[indices[i]], avVertices[indices[i + 1]], avVertices[indices[i + 2]], fTemp):
                            if fTemp < fDist:
                                fDist = fTemp
                                bboxSelect = bboxCheck
                                bPicked = True

        if bPicked:
            RwBBoxAddPoint(m_bboxSelectBlock, bboxSelect.inf)
            RwBBoxAddPoint(m_bboxSelectBlock, bboxSelect.sup)
            m_bboxSelectBlock.inf.y = 0.0
            m_bboxSelectBlock.sup.y = 0.0

    if dOKEY(DIK_SPACE):
        ResetSelectBlock()

    if m_bboxSelectBlock.inf.x != m_bboxSelectBlock.sup.x and m_bboxSelectBlock.inf.z != m_bboxSelectBlock.sup.z:
        if dOKEY(DIK_LEFT):
            if dKEY(DIK_LALT):
                m_bboxSelectBlock.inf.x += GetBlockSize()
            elif dKEY(DIK_LCONTROL):
                m_bboxSelectBlock.sup.x += GetBlockSize()
            else:
                m_bboxSelectBlock.inf.x += GetBlockSize()
                m_bboxSelectBlock.sup.x += GetBlockSize()
        if dOKEY(DIK_RIGHT):
            if dKEY(DIK_LALT):
                m_bboxSelectBlock.sup.x -= GetBlockSize()
            elif dKEY(DIK_LCONTROL):
                m_bboxSelectBlock.inf.x -= GetBlockSize()
            else:
                m_bboxSelectBlock.inf.x -= GetBlockSize()
                m_bboxSelectBlock.sup.x -= GetBlockSize()
        if dOKEY(DIK_UP):
            if dKEY(DIK_LALT):
                m_bboxSelectBlock.inf.z += GetBlockSize()
            elif dKEY(DIK_LCONTROL):
                m_bboxSelectBlock.sup.z += GetBlockSize()
            else:
                m_bboxSelectBlock.inf.z += GetBlockSize()
                m_bboxSelectBlock.sup.z += GetBlockSize()
        if dOKEY(DIK_DOWN):
            if dKEY(DIK_LALT):
                m_bboxSelectBlock.sup.z -= GetBlockSize()
            elif dKEY(DIK_LCONTROL):
                m_bboxSelectBlock.inf.z -= GetBlockSize()
            else:
                m_bboxSelectBlock.inf.z -= GetBlockSize()
                m_bboxSelectBlock.sup.z -= GetBlockSize()

def RenderMainView(self) -> None:
    pCamera = RwCameraGetCurrentCamera()
    if pCamera:
        pFieldMgr = dGETMGR()

        BeginFogState(False)

        RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

        RenderMainViewBBox(RwReal(dGET_WORLD_PARAM().WorldBlockSize), pCamera, m_BtnBlock.GetCheck(), GetBlockMode() == EBLOCK_MODE_BLOCK, CWorldViewDlg.RenderBlockBBox)
        RenderMainViewBBox(RwReal(dGET_WORLD_PARAM().WorldSectorSize), pCamera, m_BtnSector.GetCheck(), GetBlockMode() == EBLOCK_MODE_SECTOR, CWorldViewDlg.RenderSectorBBox)
        RenderMainViewBBox(RwReal(dGET_WORLD_PARAM().WorldFieldSize), pCamera, m_BtnField.GetCheck(), GetBlockMode() == EBLOCK_MODE_FIELD, CWorldViewDlg.RenderFieldBBox)

        RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

        EndFogState()

def RenderBlockBBox(self, bSelected, bboxRender, uiFlags) -> None:
    static RwImVertexIndex indicesLine[24] =
        0, 1, 1, 3, 3, 2, 2, 0, 4, 5, 5, 7,
        7, 6, 6, 4, 0, 4, 1, 5, 2, 6, 3, 7

    static RwImVertexIndex indicesTriangle[36] =
        2, 6, 3,
        3, 6, 7,  # 윗면
        4, 0, 5,
        5, 0, 1,  # 밑면
        5, 7, 4,
        4, 7, 6,
        0, 2, 1,
        1, 2, 3,
        4, 6, 0,
        0, 6, 2,
        1, 3, 5,
        5, 3, 7,

    im3DVertices = [None] * 8  # was RwIm3DVertex[8]
    rgbaColor: "RwRGBA" = None

    pVertex = im3DVertices

    rgbaColor.alpha = 25
    rgbaColor.red = 104
    rgbaColor.green = 104
    rgbaColor.blue = 104

    uiResultFlags = uiFlags & m_pGamePropVisibleDlg.GetFlags()
    rgbaTemp: "RwRGBA" = None
    if m_pGamePropVisibleDlg.GetGamePropColor(uiResultFlags, rgbaTemp):
        rgbaColor.red = rgbaTemp.red
        rgbaColor.green = rgbaTemp.green
        rgbaColor.blue = rgbaTemp.blue

    for i in range(0, 8):
        RwIm3DVertexSetPos(pVertex, i & 1 ? bboxRender.sup.x : bboxRender.inf.x, i & 2 ? bboxRender.sup.y : bboxRender.inf.y, i & 4 ? bboxRender.sup.z : bboxRender.inf.z)

        RwIm3DVertexSetRGBA(pVertex, rgbaColor.red, rgbaColor.green, rgbaColor.blue, rgbaColor.alpha)
        pVertex += 1

    RwD3D9SetTexture(None, 0)

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)
    if RwIm3DTransform(im3DVertices, 8, None, rwIM3D_ALLOPAQUE):
        RwIm3DRenderIndexedPrimitive(rwPRIMTYPELINELIST, indicesLine, 24)

        RwIm3DEnd()
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

    IdxRender = 6
    if bSelected:
        IdxRender = 0
        pVertex = im3DVertices
        rgbaColor.alpha = 85
        for i in range(0, 8):
            RwIm3DVertexSetRGBA(pVertex, rgbaColor.red, rgbaColor.green, rgbaColor.blue, rgbaColor.alpha)
            pVertex += 1
    RwRenderStateSet(rwRENDERSTATECULLMODE,rwCULLMODECULLNONE)
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)
    if RwIm3DTransform(im3DVertices, 8, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA):
        RwIm3DRenderIndexedPrimitive(rwPRIMTYPETRILIST, indicesTriangle[IdxRender], 36 - IdxRender)
        RwIm3DEnd()
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)
    RwRenderStateSet(rwRENDERSTATECULLMODE,rwCULLMODECULLBACK)

def RenderSectorBBox(self, bSelected, bboxRender, uiFlags) -> None:
    static RwImVertexIndex indicesLine[24] =
        0, 1, 1, 3, 3, 2, 2, 0, 4, 5, 5, 7,
        7, 6, 6, 4, 0, 4, 1, 5, 2, 6, 3, 7

    static RwImVertexIndex indicesTriangle[36] =
        4, 0, 5,
        5, 0, 1,  # 밑면
        2, 6, 3,
        3, 6, 7,  # 윗면
        5, 7, 4,
        4, 7, 6,
        0, 2, 1,
        1, 2, 3,
        4, 6, 0,
        0, 6, 2,
        1, 3, 5,
        5, 3, 7,

    im3DVertices = [None] * 8  # was RwIm3DVertex[8]
    rgbaColor: "RwRGBA" = None

    pVertex = im3DVertices

    rgbaColor.alpha = 25
    rgbaColor.red = 0
    rgbaColor.green = 255
    rgbaColor.blue = 0

    pBBoxWorld = RpWorldGetBBox(CNtlPLGlobal.m_pRpWorld)
    for i in range(0, 8):
        RwIm3DVertexSetPos(pVertex, i & 1 ? bboxRender.sup.x : bboxRender.inf.x, i & 2 ? pBBoxWorld.sup.y/*bboxRender.sup.y*/ : pBBoxWorld.inf.y/*bboxRender.inf.y*/, i & 4 ? bboxRender.sup.z : bboxRender.inf.z)

        RwIm3DVertexSetRGBA(pVertex, rgbaColor.red, rgbaColor.green, rgbaColor.blue, rgbaColor.alpha)
        pVertex += 1

    RwD3D9SetTexture(None, 0)

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)
    if RwIm3DTransform(im3DVertices, 8, None, rwIM3D_ALLOPAQUE):
        RwIm3DRenderIndexedPrimitive(rwPRIMTYPELINELIST, indicesLine, 24)

        RwIm3DEnd()
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

    IdxRender = 12
    if bSelected:
        IdxRender = 6
        pVertex = im3DVertices
        rgbaColor.alpha = 85
        for i in range(0, 8):
            RwIm3DVertexSetRGBA(pVertex, rgbaColor.red, rgbaColor.green, rgbaColor.blue, rgbaColor.alpha)
            pVertex += 1
    RwRenderStateSet(rwRENDERSTATECULLMODE,rwCULLMODECULLNONE)
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)
    if RwIm3DTransform(im3DVertices, 8, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA):
        RwIm3DRenderIndexedPrimitive(rwPRIMTYPETRILIST, indicesTriangle[IdxRender], 36 - IdxRender)
        RwIm3DEnd()
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)
    RwRenderStateSet(rwRENDERSTATECULLMODE,rwCULLMODECULLBACK)

def RenderFieldBBox(self, bSelected, bboxRender, uiFlags) -> None:
    static RwImVertexIndex indicesLine[24] =
        0, 1, 1, 3, 3, 2, 2, 0, 4, 5, 5, 7,
        7, 6, 6, 4, 0, 4, 1, 5, 2, 6, 3, 7

    static RwImVertexIndex indicesTriangle[36] =
        4, 0, 5,
        5, 0, 1,  # 밑면
        2, 6, 3,
        3, 6, 7,  # 윗면
        5, 7, 4,
        4, 7, 6,
        0, 2, 1,
        1, 2, 3,
        4, 6, 0,
        0, 6, 2,
        1, 3, 5,
        5, 3, 7,

    im3DVertices = [None] * 8  # was RwIm3DVertex[8]
    rgbaColor: "RwRGBA" = None

    pVertex = im3DVertices

    rgbaColor.alpha = 25
    rgbaColor.red = 255
    rgbaColor.green = 0
    rgbaColor.blue = 0

    pBBoxWorld = RpWorldGetBBox(CNtlPLGlobal.m_pRpWorld)
    for i in range(0, 8):
        RwIm3DVertexSetPos(pVertex, i & 1 ? bboxRender.sup.x : bboxRender.inf.x, i & 2 ? pBBoxWorld.sup.y/*bboxRender.sup.y*/ : pBBoxWorld.inf.y/*bboxRender.inf.y*/, i & 4 ? bboxRender.sup.z : bboxRender.inf.z)

        RwIm3DVertexSetRGBA(pVertex, rgbaColor.red, rgbaColor.green, rgbaColor.blue, rgbaColor.alpha)
        pVertex += 1

    RwD3D9SetTexture(None, 0)

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)
    if RwIm3DTransform(im3DVertices, 8, None, rwIM3D_ALLOPAQUE):
        RwIm3DRenderIndexedPrimitive(rwPRIMTYPELINELIST, indicesLine, 24)

        RwIm3DEnd()
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

    IdxRender = 12
    if bSelected:
        IdxRender = 6
        pVertex = im3DVertices
        rgbaColor.alpha = 85
        for i in range(0, 8):
            RwIm3DVertexSetRGBA(pVertex, rgbaColor.red, rgbaColor.green, rgbaColor.blue, rgbaColor.alpha)
            pVertex += 1
    RwRenderStateSet(rwRENDERSTATECULLMODE,rwCULLMODECULLNONE)
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)
    if RwIm3DTransform(im3DVertices, 8, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA):
        RwIm3DRenderIndexedPrimitive(rwPRIMTYPETRILIST, indicesTriangle[IdxRender], 36 - IdxRender)
        RwIm3DEnd()
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)
    RwRenderStateSet(rwRENDERSTATECULLMODE,rwCULLMODECULLBACK)

def RenderMainViewBBox(self, fRenderSize, pCamera, bRender, bRenderSelected, RwUInt32) -> None:
    pFieldMgr = dGETMGR()
    bbox = RpNtlCameraFrustumGetStandardBBox(pCamera, RwInt32(fRenderSize))

    while True:  # was: for(RwReal sz = bbox.inf.z; sz < bbox.sup.z; sz += fRenderSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(RwReal sx = bbox.inf.x; sx < bbox.sup.x; sx += fRenderSize)  TODO(snake): figure out what this loop does
            bboxRender: "RwBBox" = None
            iTemp = 0
            avTemp = [None] * 32  # was RwV3d[32]

            uiFlags = 0x00000000
            while True:  # was: for(RwReal z = sz; z < sz + fRenderSize; z += static_cast<RwReal>(dGET_WORLD_PARAM()->WorldBlockSize))  TODO(snake): figure out what this loop does
                while True:  # was: for(RwReal x = sx; x < sx + fRenderSize; x += static_cast<RwReal>(dGET_WORLD_PARAM()->WorldBlockSize))  TODO(snake): figure out what this loop does
                    vPos: "RwV3d" = None
                    vPos.x = x
                    vPos.z = z

                    sNtlBlockProp: "sNTL_BLOCK_PROP" = None
                    if pFieldMgr.GetWorldBlockManager().GetABlockProp(vPos, sNtlBlockProp):
                        if sNtlBlockProp._BBox.sup.y == RwRealMINVAL or sNtlBlockProp._BBox.inf.y == RwRealMAXVAL:
                            continue

                        uiFlags |= sNtlBlockProp._GameProp

                        avTemp[iTemp += 1] = sNtlBlockProp._BBox.inf
                        avTemp[iTemp += 1] = sNtlBlockProp._BBox.sup

            if iTemp != 0:
                RwBBoxCalculate(bboxRender, avTemp, iTemp)

                bboxRender.inf.x = sx
                bboxRender.inf.z = sz
                bboxRender.sup.x = sx + fRenderSize
                bboxRender.sup.z = sz + fRenderSize

                sphere: "RwSphere" = None
                sphere.center = (bboxRender.sup + bboxRender.inf) * 0.5
                sphere.radius = fRenderSize * 0.5

                if RwCameraFrustumTestSphere(pCamera, sphere):
                    if bRenderSelected and m_bboxSelectBlock.inf.x != m_bboxSelectBlock.sup.x and m_bboxSelectBlock.inf.z != m_bboxSelectBlock.sup.z and (m_bboxSelectBlock.inf.x <= bboxRender.sup.x - 0.01) and (m_bboxSelectBlock.inf.z <= bboxRender.sup.z - 0.01) and (m_bboxSelectBlock.sup.x >= bboxRender.inf.x + 0.01) and (m_bboxSelectBlock.sup.z >= bboxRender.inf.z + 0.01):
                        (self.*CB_RENDER)(True, bboxRender, uiFlags)
                    elif bRender:
                        (self.*CB_RENDER)(False, bboxRender, uiFlags)

def RenderVisibleProp(self, uiVisibleProp, pBBox, fSize) -> None:
    pMgr = (dGETMGR())
    while True:  # was: for(RwReal z = pBBox->inf.z; z < pBBox->sup.z; z += fSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(RwReal x = pBBox->inf.x; x < pBBox->sup.x; x += fSize)  TODO(snake): figure out what this loop does
            vPos: "RwV3d" = None
            vPos.x = x
            vPos.z = z

            sNtlBlockProp: "sNTL_BLOCK_PROP" = None
            if pMgr.GetABlockProp(vPos, sNtlBlockProp):
                uiFlags = sNtlBlockProp._GameProp & uiVisibleProp
                rgba: "RwRGBA" = None
                if m_pGamePropVisibleDlg.GetGamePropColor(uiFlags, rgba):
                    bboxRender: "RwBBox" = None
                    bboxRender.inf.x = x
                    bboxRender.inf.z = z
                    bboxRender.sup.x = x + fSize
                    bboxRender.sup.z = z + fSize
                    RenderRwBBox(m_pRwTexWorldTileSelect, bboxRender, 1.0, 1.0, rgba.alpha, rgba.red, rgba.green, rgba.blue)

def RenderRwBBox(self, pRwTexture, pRwBBoxBlock, fWrapU, fWrapV, a, r, g, b, fHeight) -> None:
    if not pRwTexture or not pRwBBoxBlock:
        return

    if pRwBBoxBlock.sup.x == pRwBBoxBlock.inf.x and pRwBBoxBlock.sup.z == pRwBBoxBlock.inf.z:
        return

    SetRwIm3DVertex(m_aRwIm3DVertex[0], pRwBBoxBlock.inf.x, fHeight, pRwBBoxBlock.inf.z, 1.0, 1.0, a, r, g, b)
    SetRwIm3DVertex(m_aRwIm3DVertex[1], pRwBBoxBlock.inf.x, fHeight, pRwBBoxBlock.sup.z, 1.0, 0.0, a, r, g, b)
    SetRwIm3DVertex(m_aRwIm3DVertex[2], pRwBBoxBlock.sup.x, fHeight, pRwBBoxBlock.inf.z, 0.0, 1.0, a, r, g, b)
    SetRwIm3DVertex(m_aRwIm3DVertex[3], pRwBBoxBlock.sup.x, fHeight, pRwBBoxBlock.sup.z, 0.0, 0.0, a, r, g, b)

    matTemp: "D3DXMATRIXA16" = None
    D3DXMatrixIdentity(matTemp)
    matTemp._11 = fWrapU
    matTemp._22 = fWrapV

    RwD3D9SetTexture(pRwTexture, 0)
    RwD3D9SetTransform(D3DTS_TEXTURE0, matTemp)
    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)

    if RwIm3DTransform(m_aRwIm3DVertex, 4, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXUV | rwIM3D_VERTEXRGBA):
        RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)
        RwIm3DEnd()

    RwD3D9SetTexture(None, 0)
    D3DXMatrixIdentity(matTemp)
    RwD3D9SetTransform(D3DTS_TEXTURE0, matTemp)
    RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

def OnBnClickedBtnLoadWorldMap(self) -> None:
    CFileDialog FileDlg(True, "register detail texture layer", "*.dds; *.bmp; *.tga; *.jpg", OFN_HIDEREADONLY | OFN_NOCHANGEDIR, "Data Files (*.dds;*.bmp;*.tga;*.jpg)|*.dds;*.bmp;*.tga;*.jpg||")

    FileDlg.m_ofn.lpstrInitialDir = "tool\\saber\\texture\\Grid Map"

    if FileDlg.DoModal() == IDCANCEL:
        return

    strImagePath = FileDlg.GetPathName().Mid(0, FileDlg.GetPathName().GetLength() - FileDlg.GetFileName().GetLength())
    pRwTexture = CNtlPLResourceManager.GetInstance().LoadTexture(FileDlg.GetFileName().GetBuffer(), strImagePath.GetBuffer())
    DBO_ASSERT(pRwTexture, "Texture load failed.")

    if pRwTexture:
        if m_pRwTexWorldMap:
            CNtlPLResourceManager.GetInstance().UnLoadTexture(m_pRwTexWorldMap)
        m_pRwTexWorldMap = pRwTexture
        RwTextureSetFilterMode(m_pRwTexWorldMap, rwFILTERLINEARMIPLINEAR)

    else:
        AfxMessageBox("Load Failed...")
def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    rtView: "CRect" = None
    GetClientRect(rtView)

    if .IsWindow(GetDlgItem(IDC_VIEW).GetSafeHwnd()) and m_pRpWorld and m_pRwCamera:
        GetDlgItem(IDC_VIEW).SetWindowPos(None, 0, dWORLD_VIEW_TOP_MARGIN, rtView.Width(), rtView.Height() - dWORLD_VIEW_TOP_MARGIN, None)
        GetDlgItem(IDC_VIEW).GetClientRect(rtView)

        pRwRaster = RwCameraGetRaster(m_pRwCamera)
        pRwRasterZ = RwCameraGetZRaster(m_pRwCamera)
        pRwRasterZ.width = pRwRaster.width = rtView.Width()
        pRwRasterZ.height = pRwRaster.height= rtView.Height()

        vw: "RwV2d" = None
        vw.x = 0.5  #0.5f;//static_cast<RwReal>(rtView.Width()) * 0.5f / (static_cast<RwReal>(rtView.Width()) + static_cast<RwReal>(rtView.Height()));
        vw.y = 0.5  #0.5f;//static_cast<RwReal>(rtView.Height()) * 0.5f / (static_cast<RwReal>(rtView.Width()) + static_cast<RwReal>(rtView.Height()));
        RwCameraSetViewWindow(m_pRwCamera, vw)

g_pWndMouseCapture = None
def OnLButtonDown(self, nFlags, point) -> None:
    SetCapture()
    if not IsMouseOut():
        GetDlgItem(IDC_VIEW).SetFocus()
        if CursorIntersectionPlane(False, m_vMouseMoveStart):
            if nFlags == MK_LBUTTON and CursorIntersectionPlane(True, m_vMouseSelectStart):
                UpdateSelectBlock(m_vMouseSelectStart, m_vMouseSelectStart)
            g_pWndMouseCapture = self

    CDialog.OnLButtonDown(nFlags, point)

def OnLButtonUp(self, nFlags, point) -> None:
    if g_pWndMouseCapture and CursorIntersectionPlane(False, m_vMouseMoveEnd):
        if nFlags == MK_LBUTTON and CursorIntersectionPlane(True, m_vMouseSelectEnd):
            UpdateSelectBlock(m_vMouseSelectStart, m_vMouseSelectEnd)

        # if (nFlags & MK_CONTROL)
        # {
        # m_vCameraPos.x -= (m_vMouseMoveEnd.x - m_vMouseMoveStart.x) * 0.5f;
        # m_vCameraPos.z -= (m_vMouseMoveEnd.z - m_vMouseMoveStart.z) * 0.5f;
        # }
        # else if (IsMouseOut())
        # {
        # m_vCameraPos.x += (m_vMouseMoveEnd.x - m_vMouseMoveStart.x) * 0.5f;
        # m_vCameraPos.z += (m_vMouseMoveEnd.z - m_vMouseMoveStart.z) * 0.5f;
        # }
        m_vMouseMoveStart = m_vMouseMoveEnd
        g_pWndMouseCapture= None

    ReleaseCapture()
    CDialog.OnLButtonUp(nFlags, point)

def OnMouseMove(self, nFlags, point) -> None:
    if nFlags & MK_LBUTTON:
        if g_pWndMouseCapture and CursorIntersectionPlane(False, m_vMouseMoveEnd):
            if nFlags == MK_LBUTTON and CursorIntersectionPlane(True, m_vMouseSelectEnd):
                UpdateSelectBlock(m_vMouseSelectStart, m_vMouseSelectEnd)

            if nFlags & MK_CONTROL:
                m_vCameraPos.x -= (m_vMouseMoveEnd.x - m_vMouseMoveStart.x) * (m_fCameraScale / RwReal(dGET_WORLD_PARAM().WorldSize))
                m_vCameraPos.z -= (m_vMouseMoveEnd.z - m_vMouseMoveStart.z) * (m_fCameraScale / RwReal(dGET_WORLD_PARAM().WorldSize))
            elif IsMouseOut():
                m_vCameraPos.x += (m_vMouseMoveEnd.x - m_vMouseMoveStart.x) * (m_fCameraScale / RwReal(dGET_WORLD_PARAM().WorldSize))
                m_vCameraPos.z += (m_vMouseMoveEnd.z - m_vMouseMoveStart.z) * (m_fCameraScale / RwReal(dGET_WORLD_PARAM().WorldSize))
            m_vMouseMoveStart = m_vMouseMoveEnd

    CDialog.OnMouseMove(nFlags, point)

def IsMouseOut(self) -> "RwBool":
    ptCursor: "CPoint" = None
    GetCursorPos(ptCursor)
    GetDlgItem(IDC_VIEW).ScreenToClient(ptCursor)

    rtView: "CRect" = None
    GetDlgItem(IDC_VIEW).GetClientRect(rtView)

    if ptCursor.x < rtView.left or ptCursor.x > rtView.right or ptCursor.y < rtView.top or ptCursor.y > rtView.bottom:
        return True
    return False

def CursorIntersectionWorld(self, bClipView, pvCollPos, pfDist) -> "RwBool":
    ptCursor: "CPoint" = None
    GetCursorPos(ptCursor)
    GetDlgItem(IDC_VIEW).ScreenToClient(ptCursor)

    if bClipView:
        rtView: "CRect" = None
        GetDlgItem(IDC_VIEW).GetClientRect(rtView)

        CLAMP(ptCursor.x, rtView.left, rtView.right)
        CLAMP(ptCursor.y, rtView.top, rtView.bottom)

    vPixelPos: "RwV2d" = None
    vPixelPos.x = RwReal(ptCursor.x)
    vPixelPos.y = RwReal(ptCursor.y)
    return PixelRayIntersectionWorld(vPixelPos, pvCollPos, pfDist)

def CursorIntersectionPlane(self, bClipView, pvCollPos, pfDist) -> "RwBool":
    ptCursor: "CPoint" = None
    GetCursorPos(ptCursor)
    GetDlgItem(IDC_VIEW).ScreenToClient(ptCursor)

    if bClipView:
        rtView: "CRect" = None
        GetDlgItem(IDC_VIEW).GetClientRect(rtView)

        CLAMP(ptCursor.x, rtView.left, rtView.right)
        CLAMP(ptCursor.y, rtView.top, rtView.bottom)

    vPixelPos: "RwV2d" = None
    vPixelPos.x = RwReal(ptCursor.x)
    vPixelPos.y = RwReal(ptCursor.y)
    return PixelRayIntersectionPlane(vPixelPos, pvCollPos, pfDist)

def PixelRayIntersectionWorld(self, pvPixelPos, pvCollPos, pfDist) -> "RwBool":
    rayCamera: "RwLine" = None
    RwCameraCalcPixelRay(m_pRwCamera, rayCamera, pvPixelPos)

    vDir: "RwV3d" = None
    vDir = rayCamera.end - rayCamera.start
    RwV3dNormalize(vDir, vDir)
    rayCamera.end = vDir * ((RwReal(dGET_WORLD_PARAM().WorldSize) - m_fCameraScale) * 2.0)

    fDist: "RwReal" = None
    if RtIntersectionLineTriangle(rayCamera.start, rayCamera.end, m_aRwIm3DVertex[0].objVertex, m_aRwIm3DVertex[1].objVertex, m_aRwIm3DVertex[2].objVertex, fDist) or RtIntersectionLineTriangle(rayCamera.start, rayCamera.end, m_aRwIm3DVertex[2].objVertex, m_aRwIm3DVertex[1].objVertex, m_aRwIm3DVertex[3].objVertex, fDist):
        if pfDist:
            *pfDist = fDist
        if pvCollPos:
            *pvCollPos = rayCamera.start + (rayCamera.end * fDist)
        return True
    return False

def PixelRayIntersectionPlane(self, pvPixelPos, pvCollPos, pfDist) -> "RwBool":
    rayCamera: "RwLine" = None
    RwCameraCalcPixelRay(m_pRwCamera, rayCamera, pvPixelPos)

    vDir: "RwV3d" = None
    vDir = rayCamera.end - rayCamera.start
    RwV3dNormalize(vDir, vDir)
    rayCamera.end = vDir * ((RwReal(dGET_WORLD_PARAM().WorldSize) - m_fCameraScale) * 2.0)

    vPlane: "RwV4dTag" = None
    vPlane.x = 0.0
    vPlane.y = 1.0
    vPlane.z = 0.0
    vPlane.w = 0.0

    fDist: "RwReal" = None
    fDot = (vPlane.x * vDir.x) + (vPlane.y * vDir.y) + (vPlane.z * vDir.z)
    if fDot != 0.0:
        fDist = -((vPlane.x * rayCamera.start.x) + (vPlane.y * rayCamera.start.y) + (vPlane.z * rayCamera.start.z) + fDot) / fDot
        if fDist <= RwV3dLength(rayCamera.end):
            if pfDist:
                *pfDist = fDist
            if pvCollPos:
                *pvCollPos = rayCamera.start + (vDir * fDist)
            return True
    return False

def OnMouseWheel(self, nFlags, zDelta, pt) -> "BOOL":
    m_fCameraScale += zDelta

    CLAMP(m_fCameraScale, 1.0, RwReal(dGET_WORLD_PARAM().WorldSize) - 1.0)

    return CDialog.OnMouseWheel(nFlags, zDelta, pt)

def OnKillFocus(self, pNewWnd) -> None:
    CDialog.OnKillFocus(pNewWnd)

def OnActivate(self, nState, pWndOther, bMinimized) -> None:
    CDialog.OnActivate(nState, pWndOther, bMinimized)

def UpdateSelectBlock(self, pvP1, pvP2) -> None:
    avPos = [None] * 2  # was RwV3d[2]
    avPos[0] = *pvP1
    avPos[1] = *pvP2

    CLAMP(avPos[0].x, m_bboxWorld.inf.x, m_bboxWorld.sup.x)
    CLAMP(avPos[0].z, m_bboxWorld.inf.z, m_bboxWorld.sup.z)
    CLAMP(avPos[1].x, m_bboxWorld.inf.x, m_bboxWorld.sup.x)
    CLAMP(avPos[1].z, m_bboxWorld.inf.z, m_bboxWorld.sup.z)

    RwBBoxCalculate(m_bboxSelectBlock, avPos, 2)

    # 3+--------------+1
    #  |			   |
    #  |			   |
    #  |			   |
    #  |			   |
    #  |              |
    # 2+--------------+0

    CalcSelectBlock(m_bboxSelectBlockBlock, m_bboxSelectBlock, dGET_WORLD_PARAM().WorldBlockSize)
    CalcSelectBlock(m_bboxSelectBlockSector, m_bboxSelectBlock, dGET_WORLD_PARAM().WorldSectorSize)
    CalcSelectBlock(m_bboxSelectBlockField, m_bboxSelectBlock, dGET_WORLD_PARAM().WorldFieldSize)

    match GetBlockMode():
        case EBLOCK_MODE_NONE:
            m_bboxSelectBlock.inf.x = m_bboxSelectBlock.inf.y = m_bboxSelectBlock.inf.z = 0.0
            m_bboxSelectBlock.sup.x = m_bboxSelectBlock.sup.y = m_bboxSelectBlock.sup.z = 0.0
            break
        case EBLOCK_MODE_BLOCK:
            m_bboxSelectBlock = m_bboxSelectBlockBlock
            break
        case EBLOCK_MODE_SECTOR:
            m_bboxSelectBlock = m_bboxSelectBlockSector
            break
        case EBLOCK_MODE_FIELD:
            m_bboxSelectBlock = m_bboxSelectBlockField
            break

def CalcSelectBlock(self, pRwBoxOut, pRwBoxIn, iBlockSize) -> None:
    avPos = [None] * 2  # was RwV3d[2]
    avPos[0].x = RwReal(RwInt32((RwReal(dGET_WORLD_PARAM().WorldSize) * 0.5 + pRwBoxIn.inf.x) / iBlockSize) * iBlockSize - (RwReal(dGET_WORLD_PARAM().WorldSize) * 0.5))
    avPos[0].z = RwReal(RwInt32((RwReal(dGET_WORLD_PARAM().WorldSize) * 0.5 + pRwBoxIn.inf.z) / iBlockSize) * iBlockSize - (RwReal(dGET_WORLD_PARAM().WorldSize) * 0.5))
    avPos[1].x = RwReal(RwInt32((RwReal(dGET_WORLD_PARAM().WorldSize) * 0.5 + pRwBoxIn.sup.x) / iBlockSize) * iBlockSize - (RwReal(dGET_WORLD_PARAM().WorldSize) * 0.5) + iBlockSize)
    avPos[1].z = RwReal(RwInt32((RwReal(dGET_WORLD_PARAM().WorldSize) * 0.5 + pRwBoxIn.sup.z) / iBlockSize) * iBlockSize - (RwReal(dGET_WORLD_PARAM().WorldSize) * 0.5) + iBlockSize)

    CLAMP(avPos[0].x, m_bboxWorld.inf.x, m_bboxWorld.sup.x)
    CLAMP(avPos[0].z, m_bboxWorld.inf.z, m_bboxWorld.sup.z)
    CLAMP(avPos[1].x, m_bboxWorld.inf.x, m_bboxWorld.sup.x)
    CLAMP(avPos[1].z, m_bboxWorld.inf.z, m_bboxWorld.sup.z)

    RwBBoxCalculate(pRwBoxOut, avPos, 2)

def SetRwIm3DVertex(self, pRwIm3DVertex, fX, fY, fZ, fU, fV, a, r, g, b) -> None:
    RwIm3DVertexSetPos(pRwIm3DVertex, fX, fY, fZ)
    RwIm3DVertexSetRGBA(pRwIm3DVertex, r, g, b, a)
    RwIm3DVertexSetU(pRwIm3DVertex, fU)
    RwIm3DVertexSetV(pRwIm3DVertex, fV)
def OnRButtonDown(self, nFlags, point) -> None:
    CDialog.OnRButtonDown(nFlags, point)

def OnRButtonUp(self, nFlags, point) -> None:
    if not IsMouseOut():
        CMenu menu, *pContextMenu = None
        ptCursor: "CPoint" = None

        GetCursorPos(ptCursor)

        menu.LoadMenu(IDR_POPUP_WORLD_VIEW)

        match GetBlockMode():
            case EBLOCK_MODE_NONE:
                break
            case EBLOCK_MODE_BLOCK:
                pContextMenu = menu.GetSubMenu(0)
            break
            case EBLOCK_MODE_SECTOR:
                pContextMenu = menu.GetSubMenu(1)
            break
            case EBLOCK_MODE_FIELD:
                pContextMenu = menu.GetSubMenu(2)
            break

        if pContextMenu:
            dGETDOC().SetFieldPropMode(EFIELDPROP_MODE_INDOOR)
            pContextMenu.TrackPopupMenu(TPM_LEFTALIGN | TPM_RIGHTBUTTON, ptCursor.x ,ptCursor.y, dGETAFX().m_pView)

    CDialog.OnRButtonUp(nFlags, point)

def GetSelectBlockMidPos(self) -> "RwV3d":
    vResult: "RwV3d" = None
    RwV3dAdd(vResult, m_bboxSelectBlock.sup, m_bboxSelectBlock.inf)
    RwV3dScale(vResult, vResult, 0.5)
    vResult.y = 0.0

    return vResult
def OnBnClickedBtnSaberCamera(self) -> None:
    m_vCameraPos.x = RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))).x
    m_vCameraPos.z = RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))).z

def ResetSelectBlock(self) -> None:
    m_bboxSelectBlock.inf = m_bboxSelectBlock.sup

def GetBlockMode(self) -> "RwInt32":
    if m_CBBoxSelect.GetCurSel() == 0:
        return EBLOCK_MODE_FIELD
    elif m_CBBoxSelect.GetCurSel() == 1:
        return EBLOCK_MODE_SECTOR
    elif m_CBBoxSelect.GetCurSel() == 2:
        return EBLOCK_MODE_BLOCK
    return EBLOCK_MODE_NONE

def GetBlockSize(self) -> "RwInt32":
    match GetBlockMode():
        case EBLOCK_MODE_BLOCK:
            return dGET_WORLD_PARAM().WorldBlockSize
        case EBLOCK_MODE_SECTOR:
            return dGET_WORLD_PARAM().WorldSectorSize
        case EBLOCK_MODE_FIELD:
            return dGET_WORLD_PARAM().WorldFieldSize
    return 0

def IsSelectEmpty(self) -> "RwBool":
    if m_bboxSelectBlock.inf == m_bboxSelectBlock.sup:
        return True
    return False

def GetSelectBlockNum(self, piNumX, piNumY) -> "RwBool":
    if IsSelectEmpty():
        return False

    iSize = GetBlockSize()
    if iSize == 0:
        return False

    vSize = m_bboxSelectBlock.sup - m_bboxSelectBlock.inf

    *piNumX = RwInt32(vSize.x) / iSize
    *piNumY = RwInt32(vSize.z) / iSize

    return True

def GetSelectBlockPos(self, pvSup, pvInf) -> "RwBool":
    if IsSelectEmpty():
        return False

    *pvSup = m_bboxSelectBlock.sup
    *pvInf = m_bboxSelectBlock.inf

    return True
def OnCbnSelchangeComboSelect(self) -> None:
    ResetSelectBlock()

def ApplyFieldProp(self, pNtlFieldProp, eNtlFieldPropID) -> None:
    if IsSelectEmpty():
        AfxMessageBox("can't get a prop. select blocks.")
        return

    pFieldMgr = dGETMGR()

    RwV3d vSup, vInf
    GetSelectBlockPos(vSup, vInf)
    vInf.x += RwReal(dGET_WORLD_PARAM().WorldBlockSize / 2)
    vInf.z += RwReal(dGET_WORLD_PARAM().WorldBlockSize / 2)
    vSup.x -= RwReal(dGET_WORLD_PARAM().WorldBlockSize / 2)
    vSup.z -= RwReal(dGET_WORLD_PARAM().WorldBlockSize / 2)

    while True:  # was: for(RwReal z = vInf.z; z <= vSup.z; z += static_cast<RwReal>(dGET_WORLD_PARAM()->WorldBlockSize))  TODO(snake): figure out what this loop does
        while True:  # was: for(RwReal x = vInf.x; x <= vSup.x; x += static_cast<RwReal>(dGET_WORLD_PARAM()->WorldBlockSize))  TODO(snake): figure out what this loop does
            vPos: "RwV3d" = None
            vPos.x = x
            vPos.z = z

            pFieldMgr.SetAFieldProp(vPos, *pNtlFieldProp, eNtlFieldPropID)

    AfxMessageBox("Set.")

def ApplyBlockProp(self, pNtlBlockProp, eNtlBlockPropID) -> None:
    if IsSelectEmpty():
        AfxMessageBox("can't get a prop. select blocks.")
        return

    if GetBlockMode() != EBLOCK_MODE_BLOCK:
        AfxMessageBox("select block mode.")
        return

    pFieldMgr = dGETMGR()

    RwV3d vSup, vInf
    GetSelectBlockPos(vSup, vInf)
    vInf.x += RwReal(dGET_WORLD_PARAM().WorldBlockSize / 2)
    vInf.z += RwReal(dGET_WORLD_PARAM().WorldBlockSize / 2)
    vSup.x -= RwReal(dGET_WORLD_PARAM().WorldBlockSize / 2)
    vSup.z -= RwReal(dGET_WORLD_PARAM().WorldBlockSize / 2)

    while True:  # was: for(RwReal z = vInf.z; z <= vSup.z; z += static_cast<RwReal>(dGET_WORLD_PARAM()->WorldBlockSize))  TODO(snake): figure out what this loop does
        while True:  # was: for(RwReal x = vInf.x; x <= vSup.x; x += static_cast<RwReal>(dGET_WORLD_PARAM()->WorldBlockSize))  TODO(snake): figure out what this loop does
            vPos: "RwV3d" = None
            vPos.x = x
            vPos.z = z

            pFieldMgr.SetABlockProp(vPos, *pNtlBlockProp, eNtlBlockPropID)

    AfxMessageBox("Set.")

def RenderBlockTightBBox(self, fRenderSize, pCamera, bRender, a, r, g, b, bWire, bSelectedRender, aS, rS, gS, bS, bWireS) -> None:
    pFieldMgr = dGETMGR()
    bbox = RpNtlCameraFrustumGetStandardBBox(pCamera, RwInt32(fRenderSize))

    while True:  # was: for(RwReal sz = bbox.inf.z; sz < bbox.sup.z; sz += fRenderSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(RwReal sx = bbox.inf.x; sx < bbox.sup.x; sx += fRenderSize)  TODO(snake): figure out what this loop does
            iBufferSize = (RwInt32(fRenderSize) / dGET_WORLD_PARAM().WorldBlockSize) *
            (RwInt32(fRenderSize) / dGET_WORLD_PARAM().WorldBlockSize) * 2

            if iBufferSize == 0:
                continue

            bboxRender: "RwBBox" = None
            iTemp = 0
            avTemp = [None] * 32  # was RwV3d[32]

            while True:  # was: for(RwReal z = sz; z < sz + fRenderSize; z += static_cast<RwReal>(dGET_WORLD_PARAM()->WorldBlockSize))  TODO(snake): figure out what this loop does
                while True:  # was: for(RwReal x = sx; x < sx + fRenderSize; x += static_cast<RwReal>(dGET_WORLD_PARAM()->WorldBlockSize))  TODO(snake): figure out what this loop does
                    vPos: "RwV3d" = None
                    vPos.x = x
                    vPos.z = z

                    sNtlBlockProp: "sNTL_BLOCK_PROP" = None
                    if pFieldMgr.GetWorldBlockManager().GetABlockProp(vPos, sNtlBlockProp):
                        if sNtlBlockProp._BBox.sup.y == RwRealMINVAL or sNtlBlockProp._BBox.inf.y == RwRealMAXVAL:
                            continue

                        avTemp[iTemp += 1] = sNtlBlockProp._BBox.inf
                        avTemp[iTemp += 1] = sNtlBlockProp._BBox.sup

            if iTemp != 0:
                rgba: "RwRGBA" = None
                RwBBoxCalculate(bboxRender, avTemp, iTemp)

                bboxRender.inf.x = sx
                bboxRender.inf.z = sz
                bboxRender.sup.x = sx + fRenderSize
                bboxRender.sup.z = sz + fRenderSize

                if bSelectedRender and m_bboxSelectBlock.inf.x != m_bboxSelectBlock.sup.x and m_bboxSelectBlock.inf.z != m_bboxSelectBlock.sup.z and (m_bboxSelectBlock.inf.x <= bboxRender.sup.x - 0.01) and (m_bboxSelectBlock.inf.z <= bboxRender.sup.z - 0.01) and (m_bboxSelectBlock.sup.x >= bboxRender.inf.x + 0.01) and (m_bboxSelectBlock.sup.z >= bboxRender.inf.z + 0.01):
                    rgba.alpha = aS
                    rgba.red = rS
                    rgba.green = gS
                    rgba.blue = bS
                    RenderGeometryBox(None, bboxRender, rgba, rgba, 0.0, bWireS)
                elif bRender:
                    rgba.alpha = a
                    rgba.red = r
                    rgba.green = g
                    rgba.blue = b
                    RenderGeometryBox(None, bboxRender, rgba, rgba, 0.0, bWire)
def OnBnClickedCheckProp(self) -> None:
    UpdateData(True)

    if m_BtnPropVisible.GetCheck():
        m_pGamePropVisibleDlg.ShowWindow(SW_SHOW)
    else:
        m_pGamePropVisibleDlg.ShowWindow(SW_HIDE)

def SetGamePropVisible(self, bVisible) -> None:
    m_BtnPropVisible.SetCheck(bVisible)

    UpdateData(False)
