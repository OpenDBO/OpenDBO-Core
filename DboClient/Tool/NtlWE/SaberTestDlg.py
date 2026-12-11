# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/SaberTestDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/SaberTestDlg.cpp` (398 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)

from NtlWE import *  # noqa: F403 (it is fine)

from NtlWorldPlugin import *  # noqa: F403 (it is fine)
from NtlWorldCommon import *  # noqa: F403 (it is fine)
from NtlWorldInterface import *  # noqa: F403 (it is fine)
from NtlWorldMaterialPlugin import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)

from NtlPLRenderState import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLHeatHaze import *  # noqa: F403 (it is fine)

from NtlPostEffectCamera import *  # noqa: F403 (it is fine)

from NtlWeControlUi import *  # noqa: F403 (it is fine)

from ProgressWnd import *  # noqa: F403 (it is fine)

from SaberTestDlg import *  # noqa: F403 (it is fine)

void: "static" = None
def CombineRenderCallback(repEntry, object, type, flags):
    pResEntryHeader: "RxD3D9ResEntryHeader" = None
    pInstancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None

    # get d3d devices
    pD3DDev = LPDIRECT3DDEVICE9(RwD3D9GetCurrentD3DDevice())

    # Set the Default Pixel shader
    RwD3D9SetPixelShader(None)

    # Set clipping
    _rwD3D9EnableClippingIfNeeded(object, type)

    # Get header
    pResEntryHeader = (repEntry + 1)

    # Vertex Declaration
    RwD3D9SetVertexDeclaration(pResEntryHeader.vertexDeclaration)

    # Get the instanced data
    pInstancedData = (pResEntryHeader + 1)

    # Get the number of meshes
    numMeshes = pResEntryHeader.numMeshes
    if numMeshes:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            pMaterial: "RpMaterial" = None
            pMatcolor: "RwRGBA" = None

            pMaterial = pInstancedData.material
            pMatcolor = &(pMaterial.color)

            # Vertex shader
            RwD3D9SetVertexShader(pInstancedData.vertexShader)

            pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
            pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector

            BeginLightState(False)

            if pNtlWorldSector.m_IsTileTransparency:
                RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)

            RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
            RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)

            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)

            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)

            if pNtlWorldSector.m_IsTileTransparency:
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
            else:
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)


            RwD3D9SetTexture(pNtlWorldSector.m_pTextureBase, 0)

            RwD3D9SetTransform(D3DTS_TEXTURE0, pNtlWorldSector.m_TextureMatBase[1])

            _RpNtlWorldSectorDrawPrimitive(pInstancedData, pResEntryHeader)

            RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
            RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
            RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)

            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)

            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_SELECTARG1)

            if pNtlWorldSector.m_IsTileTransparency:
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
            else:
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)

            for i in range(0, dNTL_SPLAT_LAYER_NUM):
                if pNtlWorldSector.m_pTextureSplat[i] and pNtlWorldSector.m_pTextureAlpha[i]:
                    RwD3D9SetTexture(pNtlWorldSector.m_pTextureAlpha[i], 0)
                    RwD3D9SetTexture(pNtlWorldSector.m_pTextureSplat[i], 1)
                    RwD3D9SetTransform(D3DTS_TEXTURE0, pNtlWorldSector.m_TextureMat[i][0])
                    RwD3D9SetTransform(D3DTS_TEXTURE1, pNtlWorldSector.m_TextureMat[i][1])

                    _RpNtlWorldSectorDrawPrimitive(pInstancedData, pResEntryHeader)



            EndLightState()

            RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xFFFFFFFF)

            RwD3D9SetTexture(None, 0)
            RwD3D9SetTexture(None, 1)

            mIdentity: "D3DXMATRIXA16" = None
            D3DXMatrixIdentity(mIdentity)
            RwD3D9SetTransform(D3DTS_TEXTURE0, mIdentity)
            RwD3D9SetTransform(D3DTS_TEXTURE1, mIdentity)

            RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
            RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 1)
            RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
            RwD3D9SetTextureStageState(1, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

            RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
            RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
            RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

            RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

            RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
        if not (pInstancedData += 1, numMeshes -= 1): break  # end of do-while
        # Move onto the next pInstancedData

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CSaberTestDlg::IDD, pParent)
        def m_strTest1(_T) -> ",":
            def m_strTest2(_T) -> ",":
                pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def InitializeWorldData(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    UpdateData(False)

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_EDIT7, m_strTest1)
    DDX_Text(pDX, IDC_EDIT8, m_strTest2)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # prevent keys; escape, return
    if pMsg.message == WM_KEYDOWN:
        match pMsg.wParam:
            case VK_ESCAPE:
                return True
            case VK_RETURN:
                return True
    return CDialog.PreTranslateMessage(pMsg)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedButton6):
        def ON_BN_CLICKED(arg0, OnBnClickedButton7):
            def ON_BN_CLICKED(arg0, OnBnClickedButton8):
                def END_MESSAGE_MAP():


                    # CSaberTestDlg 메시지 처리기입니다.

                    # void CSaberTestDlg::OnBnClickedTest1()
                    # {
                    # 	CProgressWnd	WndProgress((CNtlWEFrm*)AfxGetMainWnd(), "Progress");
                    # 	RwChar			StrProgress[128];
                    # 	RwInt32			NumAll = dGET_WORLD_PARAM()->WorldSectorNum * dGET_WORLD_PARAM()->WorldSectorNum;
                    #
                    # 	WndProgress.GoModal();
                    # 	WndProgress.SetRange(0, NumAll);
                    #
                    # 	for(RwInt32 i = 0; i < NumAll; ++i)
                    # 	{
                    # 		::sprintf_s(StrProgress, 128, "%d / %d", i, NumAll);
                    # 		WndProgress.SetText(StrProgress);
                    # 		WndProgress.StepIt();
                    # 		WndProgress.PeekAndPump();
                    #
                    # 		TerrainTextrueCombine(i);
                    # 	}
                    #
                    # 	dGETMGR()->RefreshFieldAll();
                    #
                    # 	WndProgress.SetText("Done.");
                    # 	OnOK();
                    # }
                    #
                    # void CSaberTestDlg::TerrainTextrueCombine(RwUInt32 iSectorIdx)
                    # {
                    # 	CNtlWorldSector*	pSector		= &dGETMGR()->m_pSectors[iSectorIdx];
                    # 	RwV3d				vSectorMid;	vSectorMid.x = pSector->DatumPoint.x; vSectorMid.y = pSector->DatumPoint.y; vSectorMid.z = pSector->DatumPoint.z;
                    #
                    # 	RwCamera*			pCamera		= RwCameraCreate();
                    # 	RwFrame*			pFrame		= RwFrameCreate();
                    #
                    # 	RwRaster*			pRaster		= RwRasterCreate(512, 512, 0, rwRASTERFORMAT8888 | rwRASTERTYPECAMERATEXTURE);
                    # 	RwRaster*			pRasterZ	= RwRasterCreate(512, 512, 0, rwRASTERTYPEZBUFFER);
                    #
                    # 	RwCameraSetFrame(pCamera, pFrame);
                    # 	RwCameraSetRaster(pCamera, pRaster);
                    # 	RwCameraSetZRaster(pCamera, pRasterZ);
                    #
                    # 	RwCameraSetProjection(pCamera, rwPARALLEL);
                    # 	RwCameraSetNearClipPlane(pCamera, 0.001f);
                    # 	RwCameraSetFarClipPlane(pCamera, 2048.0f);
                    #
                    # 	RwV2d vw; vw.x = vw.y = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldSectorSize / 2);
                    # 	RwCameraSetViewWindow(pCamera, &vw);
                    #
                    # 	dGETMGR()->SetAnotherField(TRUE);
                    # 	((CNtlWEApp*)(AfxGetApp()))->m_NtlWEApplication.GetNtlPLWorldEntity()->SetPortalPosition(vSectorMid);
                    # 	CNtlWeControlUi::GetInstance().Update();
                    # 	((CNtlWEApp*)(AfxGetApp()))->m_NtlWEApplication.OnIdle();
                    #
                    # 	RwChar acFilename[512];
                    # 	sprintf_s(acFilename, 512, "%scmap\\%.8d.png", dGET_WORLD_PARAM()->WorldProjectFolderName, iSectorIdx);
                    #
                    # 	RwMatrix*	pMatrix	= RwFrameGetLTM(pFrame);
                    #
                    # 	CNtlMath::MathRwV3dAssign(RwMatrixGetAt(pMatrix), 0.0f, -1.0f, 0.0f);
                    # 	CNtlMath::MathRwV3dAssign(RwMatrixGetRight(pMatrix), 1.0f, 0.0f, 0.0f);
                    # 	CNtlMath::MathRwV3dAssign(RwMatrixGetUp(pMatrix), 0.0f, 0.0f, 1.0f);
                    #
                    # 	*RwMatrixGetPos(pMatrix)	= vSectorMid;
                    # 	RwV3dIncrementScaled(RwMatrixGetPos(pMatrix), RwMatrixGetAt(pMatrix), -0.5f * RwCameraGetFarClipPlane(pCamera));
                    #
                    # 	RwMatrixUpdate(pMatrix);
                    # 	//RwFrameUpdateObjects(pFrame);
                    #
                    # 	RwCameraClear(pCamera, &((CNtlWEApp*)(AfxGetApp()))->m_NtlWEApplication.m_BackgroundColor, rwCAMERACLEARZ | rwCAMERACLEARIMAGE);
                    # 	if(RwCameraBeginUpdate(pCamera))
                    # 	{
                    # 		//RxD3D9AllInOneSetLightingCallBack(g_pNodeWorld, NULL);
                    # 		RxD3D9AllInOneSetRenderCallBack(g_pNodeWorld, CombineRenderCallback);
                    # 		RpAtomicRender(pSector->m_pAtomic);
                    #
                    # 		RwCameraEndUpdate(RwCameraGetCurrentCamera());
                    # 	}
                    # 	API_PL_RasterSaveImage(pRaster, acFilename);
                    #
                    # 	RwCameraSetFrame(pCamera, NULL);
                    # 	RwCameraSetRaster(pCamera, NULL);
                    # 	RwCameraSetZRaster(pCamera, NULL);
                    #
                    # 	RwRasterDestroy(pRasterZ);
                    # 	RwRasterDestroy(pRaster);
                    # 	RwFrameDestroy(pFrame);
                    # 	RwCameraDestroy(pCamera);
                    # }

                    from NtlPLDojoContainer import *  # noqa: F403 (it is fine)

                    def OnBnClickedButton6(self) -> None:
                        UpdateData(True)

                        iDojoID = .atoi(m_strTest1.GetBuffer())
                        iDojoLevel = .atoi(m_strTest2.GetBuffer())

                        if iDojoID < 0:
                            AfxMessageBox("error")
                            return

                        A = 2

                        EmblemFactor: "sEmblemFactor" = None
                        EmblemFactor.byTypeA = A
                        EmblemFactor.byTypeB = 1
                        EmblemFactor.byTypeC = 2
                        EmblemFactor.byTypeAColor = 1
                        EmblemFactor.byTypeBColor = 2
                        EmblemFactor.byTypeCColor = 2

                        GetSceneManager().GetDojoContainer().SetDojo(iDojoID, iDojoLevel, EmblemFactor)

def OnBnClickedButton7(self) -> None:
    GetSceneManager().GetDojoContainer().RefreshDojo()

def OnBnClickedButton8(self) -> None:
    UpdateData(True)

    iDojoLevel = .atoi(m_strTest2.GetBuffer())

    A = 2

    EmblemFactor: "sEmblemFactor" = None
    EmblemFactor.byTypeA = A
    EmblemFactor.byTypeB = 1
    EmblemFactor.byTypeC = 2
    EmblemFactor.byTypeAColor = 1
    EmblemFactor.byTypeBColor = 2
    EmblemFactor.byTypeCColor = 2

    GetSceneManager().GetDojoContainer().SetDojoWorld(iDojoLevel, EmblemFactor)
