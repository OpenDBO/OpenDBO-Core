# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLOccluder_Quad.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLOccluder_Quad.cpp` (1916 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlWorldCommon import *  # noqa: F403 (it is fine)

from NtlPLApi import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)

from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlOccluderManager import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLOccluder_Quad import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)
def __init__(self):
    m_pPlane = NTL_NEW CNtlPlane[EPLANE_OCCLUDER_NUM]

    for i in range(0, EPLANE_OCCLUDER_NUM):
        m_pPlane[i].Normalize()

    for i in range(0, 4):
        m_vVertexOriginal[i].x = 0.0
        m_vVertexOriginal[i].y = 0.0
        m_vVertexOriginal[i].z = 0.0

        # #ifdef dNTL_WORLD_TOOL_MODE
        m_sOccluderSwap.vTrans[i].x = 0.0
        m_sOccluderSwap.vTrans[i].y = 0.0
        m_sOccluderSwap.vTrans[i].z = 0.0
        # #endif

    m_BoundingSphere.center.x = 0.0
    m_BoundingSphere.center.y = 0.0
    m_BoundingSphere.center.z = 0.0
    m_BoundingSphere.radius = 0.0

    sprintf_s(m_acTriggerName, 128, "")

    # #ifdef dNTL_WORLD_TOOL_MODE
    m_sOccluderSwap.vRotate.x = 0.0
    m_sOccluderSwap.vRotate.y = 0.0
    m_sOccluderSwap.vRotate.z = 0.0
    m_sOccluderSwap.vScale.x = 10.0
    m_sOccluderSwap.vScale.y = 10.0
    m_sOccluderSwap.vScale.z = 10.0

    m_bTriggerCheck = False
    m_bTriggerRunable = False

    CalcOccluderData()
    # #endif

def __del__(self):
    NTL_ARRAY_DELETE(m_pPlane)

def Create(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLOccluder_Quad::Create")

    NTL_PRE(pParam)
    NTL_PRE(pParam.pPos)

    SetPosition(pParam.pPos)

    CNtlOccluderManager.GetInstance().RegisterOccluder(self)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLOccluder_Quad::Destroy")

    CNtlOccluderManager.GetInstance().UnRegisterOccluder(self)

    NTL_RETURNVOID()

def Render(self) -> "RwBool":
    NTL_FUNCTION("CNtlPLOccluder_Quad::Render")

    # #ifdef dNTL_WORLD_TOOL_MODE
    if dGET_CUR_PALETTE() == ePM_PERFORMANCE_OCCLUSION:
        for i in range(0, 2):
            aIm3DVertex = [None] * 4  # was RwIm3DVertex[4]

            if not i:
                RwD3D9SetRenderState(D3DRS_FILLMODE, D3DFILL_WIREFRAME)

            if not i or (m_bToolUI and m_iIndexPicked < 0):
                RwIm3DVertexSetPos(aIm3DVertex[0], m_vVertex[0].x, m_vVertex[0].y, m_vVertex[0].z)
                RwIm3DVertexSetPos(aIm3DVertex[1], m_vVertex[1].x, m_vVertex[1].y, m_vVertex[1].z)
                RwIm3DVertexSetPos(aIm3DVertex[2], m_vVertex[3].x, m_vVertex[3].y, m_vVertex[3].z)
                RwIm3DVertexSetPos(aIm3DVertex[3], m_vVertex[2].x, m_vVertex[2].y, m_vVertex[2].z)

                RwIm3DVertexSetRGBA(aIm3DVertex[0], 0, 0, 255, 255)
                RwIm3DVertexSetRGBA(aIm3DVertex[1], 0, 0, 255, 255)
                RwIm3DVertexSetRGBA(aIm3DVertex[2], 0, 0, 255, 255)
                RwIm3DVertexSetRGBA(aIm3DVertex[3], 0, 0, 255, 255)

                RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)

                if RwIm3DTransform(aIm3DVertex, 4, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA):
                    RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)
                    RwIm3DEnd()

                RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLFRONT)

                RwIm3DVertexSetRGBA(aIm3DVertex[0], 255, 255, 0, 255)
                RwIm3DVertexSetRGBA(aIm3DVertex[1], 255, 255, 0, 255)
                RwIm3DVertexSetRGBA(aIm3DVertex[2], 255, 255, 0, 255)
                RwIm3DVertexSetRGBA(aIm3DVertex[3], 255, 255, 0, 255)

                if RwIm3DTransform(aIm3DVertex, 4, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA):
                    RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)
                    RwIm3DEnd()

            RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)

            if not IsOccluderFuncFlag(EPLOCCLUDER_FUNC_PVS):
                for k in range(0, 4):
                    if not i or (m_bToolUI and m_iIndexPicked == k):
                        RwIm3DVertexSetRGBA(aIm3DVertex[0], 255, 0, 0, 255)
                        RwIm3DVertexSetRGBA(aIm3DVertex[1], 255, 0, 0, 255)
                        RwIm3DVertexSetRGBA(aIm3DVertex[2], 255, 0, 0, 255)
                        RwIm3DVertexSetRGBA(aIm3DVertex[3], 255, 0, 0, 255)

                        RwIm3DVertexSetPos(aIm3DVertex[0], 0.0, dPLOCCLUDER_POINT_RADIOS, 0.0)
                        RwIm3DVertexSetPos(aIm3DVertex[1], 0.0, 0.0, dPLOCCLUDER_POINT_RADIOS)
                        RwIm3DVertexSetPos(aIm3DVertex[2], -dPLOCCLUDER_POINT_RADIOS, 0.0, 0.0)
                        RwIm3DVertexSetPos(aIm3DVertex[3], 0.0, -dPLOCCLUDER_POINT_RADIOS, 0.0)

                        for j in range(0, 4):
                            mat: "RwMatrix" = None
                            RwMatrixRotate(mat, CNtlPLGlobal.m_vYAxisV3, 90.0 * j, rwCOMBINEREPLACE)
                            RwMatrixTranslate(mat, m_vVertex[k], rwCOMBINEPOSTCONCAT)
                            if RwIm3DTransform(aIm3DVertex, 4, mat, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA):
                                RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)
                                RwIm3DEnd()

            RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)
            RwD3D9SetRenderState(D3DRS_FILLMODE, D3DFILL_SOLID)

            RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
            RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
            RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

            if not m_bToolUI:
                break
    # #endif

    NTL_RETURN(True)

def SetTriggerName(self, pName) -> None:
    sprintf_s(m_acTriggerName, 128, "%s", pName)

    m_bTriggerRunable = False
    m_bTriggerCheck = strlen(m_acTriggerName)

def RunableTrigger(self, pName) -> None:
    if m_bTriggerCheck and pName:
        m_bTriggerRunable = not strcmp(m_acTriggerName, pName)
    else:
        m_bTriggerRunable = False

def Update(self, fElapsed) -> "RwBool":
    NTL_FUNCTION("CNtlPLOccluder_Base::Update")

    match m_ePlaneType:
        case EPLOCCLUDER_PLANE_ONESIDE:
            UpdateOneside(fElapsed)
        break
        case EPLOCCLUDER_PLANE_TWOSIDE:
            UpdateTwoside(fElapsed)
        break
        case EPLOCCLUDER_PLANE_BILLBOARD:
            UpdateBillboard(fElapsed)
        break

    m_bRunable = (not IsOccluderFuncFlag(EPLOCCLUDER_FUNC_PVS)) and VisibilityTest() and (m_bTriggerCheck ? m_bTriggerRunable : True)

    if m_bRunable:
        CNtlOccluderManager.GetInstance().AddOccluderVisiblity(self)

    NTL_RETURN(True)

def UpdateOneside(self, fElapsed) -> "RwBool":
    pvCameraPos = RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))

    for i in range(0, 4):
        m_vVertex[i] = m_vPos + m_vVertexOriginal[i]

    # 면을 구성한다.
    m_pPlane[EPLANE_OCCLUDER_RIGHT].PlaneFromPoints( pvCameraPos, m_vVertex[1], m_vVertex[0])  # Left
    m_pPlane[EPLANE_OCCLUDER_LEFT].PlaneFromPoints( pvCameraPos, m_vVertex[3], m_vVertex[2])  # Right
    m_pPlane[EPLANE_OCCLUDER_TOP].PlaneFromPoints( pvCameraPos, m_vVertex[2], m_vVertex[1])  # Up
    m_pPlane[EPLANE_OCCLUDER_BOTTOM].PlaneFromPoints( pvCameraPos, m_vVertex[0], m_vVertex[3])  # Down
    m_pPlane[EPLANE_OCCLUDER_NEAR].PlaneFromPoints(m_vVertex[0], m_vVertex[2], m_vVertex[1])  # Front

    return True

def UpdateTwoside(self, fElapsed) -> "RwBool":
    pvCameraPos = RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))

    for i in range(0, 4):
        m_vVertex[i] = m_vPos + m_vVertexOriginal[i]

    # 면을 구성한다.
    m_pPlane[EPLANE_OCCLUDER_RIGHT].PlaneFromPoints( pvCameraPos, m_vVertex[1], m_vVertex[0])  # Left
    m_pPlane[EPLANE_OCCLUDER_LEFT].PlaneFromPoints( pvCameraPos, m_vVertex[3], m_vVertex[2])  # Right
    m_pPlane[EPLANE_OCCLUDER_TOP].PlaneFromPoints( pvCameraPos, m_vVertex[2], m_vVertex[1])  # Up
    m_pPlane[EPLANE_OCCLUDER_BOTTOM].PlaneFromPoints( pvCameraPos, m_vVertex[0], m_vVertex[3])  # Down
    m_pPlane[EPLANE_OCCLUDER_NEAR].PlaneFromPoints(m_vVertex[0], m_vVertex[2], m_vVertex[1])  # Front

    pvCameraAt = RwMatrixGetAt(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))

    if RwV3dDotProduct(m_pPlane[EPLANE_OCCLUDER_NEAR].GetNormal(), pvCameraAt/*&vDir*/) <= 0:
        for i in range(0, EPLANE_OCCLUDER_NUM):
            m_pPlane[i].GetNormal() *= -1.0
            m_pPlane[i].GetConstant() *= -1.0
    # 	RwV3d	vDir;
    #
    # 	vDir.x = pvCameraPos->x - m_vPos.x;
    # 	vDir.y = pvCameraPos->y - m_vPos.y;
    # 	vDir.z = pvCameraPos->z - m_vPos.z;
    #
    # 	// 현재 양면이기 때문에 면이 뒤쪽이라면 방향을 바꾸어 준다.
    # 	if (RwV3dDotProduct(&m_pPlane[3].GetNormal(), &vDir) >= 0)
    # 	{
    # 		for (int i = 0; i < EPLANE_OCCLUDER_NUM; ++i)
    # 		{
    # 			m_pPlane[i].GetNormal()		*= -1.0f;
    # 			m_pPlane[i].GetConstant()	*= -1.0f;
    # 		}
    # 	}

    return True

def UpdateBillboard(self, fElapsed) -> "RwBool":
    pvCameraPos = RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
    vDir: "RwV3d" = None

    vDir.x = m_vPos.x - pvCameraPos.x
    vDir.y = 0.0
    vDir.z = m_vPos.z - pvCameraPos.z

    RwV3dNormalize(vDir, vDir)

    mat: "RwMatrix" = None

    # 빌보드 매트릭스를 연산한다.
    CNtlMath.MathGetRotationMatrix(mat, CNtlPLGlobal.m_vZAxisV3, vDir)
    *RwMatrixGetPos(mat) = m_vPos

    RwV3dTransformPoints(m_vVertex[0], m_vVertexOriginal[0], 4, mat)

    # 면을 구성한다.
    m_pPlane[EPLANE_OCCLUDER_RIGHT].PlaneFromPoints( pvCameraPos, m_vVertex[1], m_vVertex[0])  # Left
    m_pPlane[EPLANE_OCCLUDER_LEFT].PlaneFromPoints( pvCameraPos, m_vVertex[3], m_vVertex[2])  # Right
    m_pPlane[EPLANE_OCCLUDER_TOP].PlaneFromPoints( pvCameraPos, m_vVertex[2], m_vVertex[1])  # Up
    m_pPlane[EPLANE_OCCLUDER_BOTTOM].PlaneFromPoints( pvCameraPos, m_vVertex[0], m_vVertex[3])  # Down
    m_pPlane[EPLANE_OCCLUDER_NEAR].PlaneFromPoints(m_vVertex[0], m_vVertex[2], m_vVertex[1])  # Front

    return True

def VisibilityTest(self) -> "RwBool":
    if RwCameraFrustumTestSphere(CNtlPLGlobal.m_RwCamera, m_BoundingSphere):
        nearPlane: "CNtlPlane" = None
        vPlanePos = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
        vPlaneDir = *RwMatrixGetAt(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))

        if RwV3dDotProduct(m_vPos, CNtlPLGlobal.m_RwCamera.frustumPlanes[1].plane.normal) - CNtlPLGlobal.m_RwCamera.frustumPlanes[1].plane.distance >= 0.0:
            return False

        if RwV3dDotProduct(m_pPlane[EPLANE_OCCLUDER_NEAR].GetNormal(), &(vPlanePos - m_vPos)) >= 0.0:
            return False



        fDist = m_pPlane[EPLANE_OCCLUDER_NEAR].DotProduct(vPlanePos)
        if fDist > 0.0:
            return False
        return True
    return False

def OccluderTestSphere(self, pSphere) -> "RwBool":
    if IsOccluderFuncFlag(EPLOCCLUDER_FUNC_PORTAL):
        fDist: "RwReal" = None

        fDist = m_pPlane[EPLANE_OCCLUDER_NEAR].DotProduct(pSphere.center)
        if fDist <= -pSphere.radius:
            return False

        fDist = m_pPlane[EPLANE_OCCLUDER_LEFT].DotProduct(pSphere.center)
        if fDist <= -pSphere.radius:
            return True

        fDist = m_pPlane[EPLANE_OCCLUDER_RIGHT].DotProduct(pSphere.center)
        if fDist <= -pSphere.radius:
            return True

        fDist = m_pPlane[EPLANE_OCCLUDER_TOP].DotProduct(pSphere.center)
        if fDist <= -pSphere.radius:
            return True

        fDist = m_pPlane[EPLANE_OCCLUDER_BOTTOM].DotProduct(pSphere.center)
        if fDist <= -pSphere.radius:
            return True

        return False
    else:
        fDist: "RwReal" = None

        fDist = m_pPlane[EPLANE_OCCLUDER_NEAR].DotProduct(pSphere.center)
        if fDist <= -pSphere.radius:
            return False

        fDist = m_pPlane[EPLANE_OCCLUDER_LEFT].DotProduct(pSphere.center)
        if fDist <= pSphere.radius:
            return False

        fDist = m_pPlane[EPLANE_OCCLUDER_RIGHT].DotProduct(pSphere.center)
        if fDist <= pSphere.radius:
            return False

        fDist = m_pPlane[EPLANE_OCCLUDER_TOP].DotProduct(pSphere.center)
        if fDist <= pSphere.radius:
            return False

        # 바닥 면은 Portal이 아닌 경우 굳이 할 필요는 없다. Occluder는 공중에 뛰어서 배치 하지 않는다.
        # 		fDist = m_pPlane[EPLANE_OCCLUDER_BOTTOM].DotProduct(&pSphere->center);
        # 		if (fDist <= pSphere->radius)
        # 		{
        # 			return FALSE;
        # 		}
        return True
    return False

def OccluderTestBox(self, pBox) -> "RwBool":
    # 정확하지 않다. 정확한 판단을 하기 위해서 연산이 추가된다.
    # 하지만 모든 점이 Occluder Frustum 안에 없다면, Render 해야되기 때문에 정확하게 연산할
    # 필요는 없을 것 같다.
    if pBox.inf.x == pBox.sup.x and pBox.inf.y == pBox.sup.y and pBox.inf.z == pBox.sup.z:
        return False

    if IsOccluderFuncFlag(EPLOCCLUDER_FUNC_PORTAL):
        fDistInf: "RwReal" = None
        fDistSup: "RwReal" = None

        fDistInf = m_pPlane[EPLANE_OCCLUDER_NEAR].DotProduct(pBox.inf)
        fDistSup = m_pPlane[EPLANE_OCCLUDER_NEAR].DotProduct(pBox.sup)
        if fDistInf <= 0 and fDistSup <= 0:
            return True

        fDistInf = m_pPlane[EPLANE_OCCLUDER_LEFT].DotProduct(pBox.inf)
        fDistSup = m_pPlane[EPLANE_OCCLUDER_LEFT].DotProduct(pBox.sup)
        if fDistInf <= 0 and fDistSup <= 0:
            return True

        fDistInf = m_pPlane[EPLANE_OCCLUDER_RIGHT].DotProduct(pBox.inf)
        fDistSup = m_pPlane[EPLANE_OCCLUDER_RIGHT].DotProduct(pBox.sup)
        if fDistInf <= 0 and fDistSup <= 0:
            return True

        fDistInf = m_pPlane[EPLANE_OCCLUDER_TOP].DotProduct(pBox.inf)
        fDistSup = m_pPlane[EPLANE_OCCLUDER_TOP].DotProduct(pBox.sup)
        if fDistInf <= 0 and fDistSup <= 0:
            return True

        fDistInf = m_pPlane[EPLANE_OCCLUDER_BOTTOM].DotProduct(pBox.inf)
        fDistSup = m_pPlane[EPLANE_OCCLUDER_BOTTOM].DotProduct(pBox.sup)
        if fDistInf <= 0 and fDistSup <= 0:
            return True

        return False
    else:
        fDistInf: "RwReal" = None
        fDistSup: "RwReal" = None

        fDistInf = m_pPlane[EPLANE_OCCLUDER_LEFT].DotProduct(pBox.inf)
        fDistSup = m_pPlane[EPLANE_OCCLUDER_LEFT].DotProduct(pBox.sup)
        if fDistInf <= 0 or fDistSup <= 0:
            return False

        fDistInf = m_pPlane[EPLANE_OCCLUDER_RIGHT].DotProduct(pBox.inf)
        fDistSup = m_pPlane[EPLANE_OCCLUDER_RIGHT].DotProduct(pBox.sup)
        if fDistInf <= 0 or fDistSup <= 0:
            return False

        fDistInf = m_pPlane[EPLANE_OCCLUDER_TOP].DotProduct(pBox.inf)
        fDistSup = m_pPlane[EPLANE_OCCLUDER_TOP].DotProduct(pBox.sup)
        if fDistInf <= 0 or fDistSup <= 0:
            return False

        # 		fDistInf = m_pPlane[EPLANE_OCCLUDER_BOTTOM].DotProduct(&pBox->inf);
        # 		fDistSup = m_pPlane[EPLANE_OCCLUDER_BOTTOM].DotProduct(&pBox->sup);
        # 		if (fDistInf <= 0 || fDistSup <= 0)
        # 		{
        # 			return FALSE;
        # 		}

        fDistInf = m_pPlane[EPLANE_OCCLUDER_NEAR].DotProduct(pBox.inf)
        fDistSup = m_pPlane[EPLANE_OCCLUDER_NEAR].DotProduct(pBox.sup)
        if fDistInf <= 0 or fDistSup <= 0:
            return False

        return True
    return False

def CalcBoundingSphere(self) -> None:
    #
    # 2 1
    # 3 0

    fLB2RT = RwV3dLength(&(m_vVertexOriginal[0] - m_vVertexOriginal[2]))
    fLT2RB = RwV3dLength(&(m_vVertexOriginal[1] - m_vVertexOriginal[3]))

    if fLB2RT > fLT2RB:
        m_BoundingSphere.center = CNtlMath.Interpolation(m_vVertexOriginal[0], m_vVertexOriginal[2], 0.5) + m_vPos
        m_BoundingSphere.radius = fLB2RT * 0.5
    else:
        m_BoundingSphere.center = CNtlMath.Interpolation(m_vVertexOriginal[1], m_vVertexOriginal[3], 0.5) + m_vPos
        m_BoundingSphere.radius = fLT2RB * 0.5

def Pick(self, pfDist, piIndex) -> "RwBool":
    ptPickScreen: "RwV2d" = None
    ptPickScreen.x = dGET_MOUSE().GetPosClicked().x
    ptPickScreen.y = dGET_MOUSE().GetPosClicked().y

    rayCamera: "RwLine" = None
    RwCameraCalcPixelRay(CNtlPLGlobal.m_RwCamera, rayCamera, ptPickScreen)

    RwV3d vDirRay, vRayDeltha
    RwV3dSubMacro(vDirRay, rayCamera.end, rayCamera.start)
    RwV3dSubMacro(vRayDeltha, dGET_COLLISION_INFO().RayIntersectionPt4Terrain, rayCamera.start)

    RwV3dNormalize(vDirRay, vDirRay)

    bPicked = False
    fTemp = 0.0

    # 버텍스를 선택 했는지 여부를 확인 한다.
    if piIndex:
        *piIndex = -1
        for i in range(0, 4):
            vLength = m_vVertex[i] - rayCamera.start
            fLength = RwV3dLength(&(vLength - (RwV3dDotProduct(vDirRay, vLength) * vDirRay)))
            if fLength <= dPLOCCLUDER_POINT_RADIOS:
                bPicked = True
                *pfDist = RwV3dLength(vLength)
                *piIndex = i
                break

    # 뒷면 앞면 모두 픽킹이 가능하다.
    if RtIntersectionLineTriangle(rayCamera.start, vRayDeltha, m_vVertex[0], m_vVertex[1], m_vVertex[2], fTemp):
        bPicked = True
    elif RtIntersectionLineTriangle(rayCamera.start, vRayDeltha, m_vVertex[0], m_vVertex[2], m_vVertex[3], fTemp):
        bPicked = True
    elif RtIntersectionLineTriangle(rayCamera.start, vRayDeltha, m_vVertex[2], m_vVertex[1], m_vVertex[0], fTemp):
        bPicked = True
    elif RtIntersectionLineTriangle(rayCamera.start, vRayDeltha, m_vVertex[3], m_vVertex[2], m_vVertex[0], fTemp):
        bPicked = True

    if bPicked:
        *pfDist = fTemp
    return bPicked

def PVSTest(self, pvStart, pvEnd) -> "RwBool":
    vVertex = [None] * 4  # was RwV3d[4]

    if m_ePlaneType == EPLOCCLUDER_PLANE_BILLBOARD:
        vDir: "RwV3d" = None

        vDir.x = m_vPos.x - pvStart.x
        vDir.y = 0.0
        vDir.z = m_vPos.z - pvStart.z

        RwV3dNormalize(vDir, vDir)

        mat: "RwMatrix" = None
        CNtlMath.MathGetRotationMatrix(mat, CNtlPLGlobal.m_vZAxisV3, vDir)
        *RwMatrixGetPos(mat) = m_vPos

        RwV3dTransformPoints(vVertex[0], m_vVertexOriginal[0], 4, mat)
    else:
        for i in range(0, 4):
            vVertex[i] = m_vVertexOriginal[i] + m_vPos

    # intersection check를 위해서 y 값을 조정한다.
    vVertex[0].y = -2048.0
    vVertex[3].y = -2048.0

    fDist: "RwReal" = None
    vRayDeltha: "RwV3d" = None
    RwV3dSubMacro(vRayDeltha, pvEnd, pvStart)

    if RtIntersectionLineTriangle(pvStart, vRayDeltha, vVertex[0], vVertex[1], vVertex[2], fDist):
        return True
    elif RtIntersectionLineTriangle(pvStart, vRayDeltha, vVertex[0], vVertex[2], vVertex[3], fDist):
        return True

    # 양면일 경우는 뒷면도 확인해야 한다.
    if m_ePlaneType == EPLOCCLUDER_PLANE_TWOSIDE:
        if RtIntersectionLineTriangle(pvStart, vRayDeltha, vVertex[2], vVertex[1], vVertex[0], fDist):
            return True
        elif RtIntersectionLineTriangle(pvStart, vRayDeltha, vVertex[3], vVertex[2], vVertex[0], fDist):
            return True

    return False

# #ifdef dNTL_WORLD_TOOL_MODE
def CalcOccluderData(self) -> None:
    mat: "RwMatrix" = None

    if IsOccluderFuncFlag(EPLOCCLUDER_FUNC_PVS):
        # PVS 용 더미 오클루더 일 경우. Scale은 384.0f 가 Max 이다.
        CLAMP(m_sOccluderSwap.vScale.x, 1.0, 384.0)
        CLAMP(m_sOccluderSwap.vScale.y, 1.0, 384.0)
        m_sOccluderSwap.vScale.z = 1.0
    else:
        # 일반(사각형) 오클루더 일 경우. Scale은 512.0f 가 Max 이다.
        CLAMP(m_sOccluderSwap.vScale.x, 1.0, 512.0)
        CLAMP(m_sOccluderSwap.vScale.y, 1.0, 512.0)
        m_sOccluderSwap.vScale.z = 1.0

    RwMatrixScale(mat, m_sOccluderSwap.vScale, rwCOMBINEREPLACE)

    # 빌보드 일때는 vRotate가 적용 되지 않는다.
    if GetOccluderPlaneType() != EPLOCCLUDER_PLANE_BILLBOARD:
        RwMatrixRotate(mat, CNtlPLGlobal.m_vYAxisV3, m_sOccluderSwap.vRotate.y, rwCOMBINEPOSTCONCAT)

    # Vertex Index :	2 1 : 5 Datum
    #					3 0
    vVertex = [  # initializer list, now a list
        ,
        ,
        ,
        ,
        ]

    if IsOccluderFuncFlag(EPLOCCLUDER_FUNC_PVS):
        RwV3dTransformPoints(m_vVertexOriginal[0], vVertex[0], 4, mat)
    else:
        vTemp = [None] * 4  # was RwV3d[4]
        for i in range(0, 4):
            RwV3dAdd(vTemp[i], vVertex[i], m_sOccluderSwap.vTrans[i])

        RwV3dTransformPoints(m_vVertexOriginal[0], vTemp[0], 4, mat)

        # 일반(사각형) 오클루더 일 경우. Vertex Trans를 지원하기 때문에. Max(512.0f)를 넘었는지 확인하고 교정한다.
        for i in range(0, 4):
            vDir: "RwV3d" = None
            vBackupY: "RwReal" = None
            fLength: "RwReal" = None

            vDir = m_vVertexOriginal[i]
            vDir.y = 0.0
            vBackupY= m_vVertexOriginal[i].y
            fLength = RwV3dLength(vDir)
            if fLength > 256.0:
                RwV3dNormalize(vDir, vDir)
                RwV3dScale(m_vVertexOriginal[i], vDir, 256.0)
                m_vVertexOriginal[i].y = vBackupY

    CalcBoundingSphere()

def SaveSwapFile(self, x, y, z) -> None:
    vSectorPos: "RwV3d" = None

    vSectorPos.x = x
    vSectorPos.y = y
    vSectorPos.z = z

    iSectorIdx = GetSceneManager().GetWorld().GetWorldFieldMgr().GetSectorIdx(vSectorPos)
    if iSectorIdx != -1:
        pSector = &GetSceneManager().GetWorld().GetWorldFieldMgr().m_pSectors[iSectorIdx]

        _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
        if _chdir("swap") == -1:
            _mkdir("swap")
            _chdir("swap")

        if _chdir("occ") == -1:
            _mkdir("occ")
            _chdir("occ")

        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.ocq", iSectorIdx)

        pFile: "FILE" = None
        if fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return

        iNum = RwInt32(pSector.m_vecNtlPLEntityOccluder_Quad.size())

        fwrite(iNum, len(RwInt32), 1, pFile)
        for i in range(0, iNum):
            pOccluder = CNtlPLOccluder_Quad(pSector.m_vecNtlPLEntityOccluder_Quad.at(i))
            fwrite(pOccluder.m_sOccluderSwap.vScale, len(RwV3d), 1, pFile)
            fwrite(pOccluder.m_sOccluderSwap.vRotate, len(RwV3d), 1, pFile)
            fwrite(pOccluder.m_sOccluderSwap.vTrans[0], len(RwV3d)* 4, 1, pFile)

        fclose(pFile)
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

def LoadSwapFile(self, x, y, z) -> None:
    vSectorPos: "RwV3d" = None

    vSectorPos.x = x
    vSectorPos.y = y
    vSectorPos.z = z

    iSectorIdx = GetSceneManager().GetWorld().GetWorldFieldMgr().GetSectorIdx(vSectorPos)
    if iSectorIdx != -1:
        pSector = &GetSceneManager().GetWorld().GetWorldFieldMgr().m_pSectors[iSectorIdx]

        _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
        _chdir("swap")
        _chdir("occ")

        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.ocq", iSectorIdx)

        pFile: "FILE" = None
        if fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "rb"):
            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return

        iNum: "RwInt32" = None

        fread(iNum, len(RwInt32), 1, pFile)

        for i in range(0, iNum):
            pOccluder = CNtlPLOccluder_Quad(pSector.m_vecNtlPLEntityOccluder_Quad.at(i))
            fread(pOccluder.m_sOccluderSwap.vScale, len(RwV3d), 1, pFile)
            fread(pOccluder.m_sOccluderSwap.vRotate, len(RwV3d), 1, pFile)
            fread(pOccluder.m_sOccluderSwap.vTrans[0], len(RwV3d)* 4, 1, pFile)

        fclose(pFile)
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
# #endif

def LoadFromFile(self, pFile) -> "RwBool":
    iPlaneType: "RwInt32" = None
    fread(iPlaneType, len(RwInt32), 1, pFile)

    acTemp = [None] * 128  # was RwChar[128]
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        iLength = 0
        fread(iLength, len(RwUInt32), 1, pFile)
        fread(acTemp, len(RwChar) * iLength, 1, pFile)
        acTemp[iLength] = '\0'

    for j in range(0, 4):
        vVertex: "RwV3d" = None
        fread(vVertex, len(RwV3d), 1, pFile)
        SetVertexOriginal(j, vVertex)

    SetOccluderPlaneType(iPlaneType)
    SetTriggerName(acTemp)
    CalcBoundingSphere()

    return True

def SaveIntoFile(self, pFile) -> "RwBool":
    iPlaneType = GetOccluderPlaneType()
    fwrite(iPlaneType, len(RwInt32), 1, pFile)

    acTemp = [None] * 128  # was RwChar[128]
    strcpy_s(acTemp, 128, GetTriggerName())

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION_OLD):
        fwrite(acTemp, len(RwChar) * 128, 1, pFile)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION):
        uiLength = strlen(acTemp)

        fwrite(uiLength, len(RwUInt32), 1, pFile)
        fwrite(acTemp, len(RwChar) * uiLength, 1, pFile)

    for i in range(0, 4):
        vTemp = *GetVertexOriginal(i)
        fwrite(vTemp, len(RwV3d), 1, pFile)

    return True

def SkipToFile(self, pFile) -> "RwInt32":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        .fseek(pFile, len(RwInt32), SEEK_CUR)

        uiLength = 0
        .fread(uiLength, len(RwUInt32), 1, pFile)
        .fseek(pFile, len(RwChar) * uiLength, SEEK_CUR)

        .fseek(pFile, len(RwV3d) * 4, SEEK_CUR)

    return .ftell(pFile)

def SaveIntoFileFromFileMem(self, pFile, pFileMem) -> "BYTE":
    iPlaneType: "RwInt32" = None
    CopyMemory(iPlaneType, pFileMem, len(RwInt32))  # iPlaneType
    pFileMem += len(RwInt32)
    .fwrite(iPlaneType, len(RwInt32), 1, pFile)

    acTemp = [None] * 128  # was RwChar[128]
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        CopyMemory(acTemp, pFileMem, len(RwChar) * 128)
        .fwrite(acTemp, len(RwChar) * 128, 1, pFile)
        pFileMem += len(RwChar) * 128

    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0
        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        .fwrite(uiLength, len(RwUInt32), 1, pFile)
        pFileMem += len(RwUInt32)

        CopyMemory(acTemp, pFileMem, len(RwChar) * uiLength)
        acTemp[uiLength] = '\0'

        .fwrite(acTemp, len(RwChar) * uiLength, 1, pFile)
        pFileMem += len(RwChar) * uiLength

    for i in range(0, 4):
        vTemp: "RwV3d" = None
        CopyMemory(vTemp, pFileMem, len(RwV3d))  # vVertex
        pFileMem += len(RwV3d)
        .fwrite(vTemp, len(RwV3d), 1, pFile)

    return pFileMem

def SkipToFileMem(self, pFileMem) -> "BYTE":
    pFileMem += len(RwInt32)

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        pFileMem += len(RwChar) * 128
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0
        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        pFileMem += len(RwUInt32)
        pFileMem += len(RwChar) * uiLength

    for i in range(0, 4):
        pFileMem += len(RwV3d)

    return pFileMem

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

def __init__(self):
    m_pPlane = NTL_NEW CNtlPlane[EPLANE_OCCLUDER_NUM]

    for i in range(0, EPLANE_OCCLUDER_NUM):
        m_pPlane[i].Normalize()

    for i in range(0, 4):
        m_vVertexOriginal[i].x = 0.0
        m_vVertexOriginal[i].y = 0.0
        m_vVertexOriginal[i].z = 0.0

        # #ifdef dNTL_WORLD_TOOL_MODE
        m_sOccluderSwap.vTrans[i].x = 0.0
        m_sOccluderSwap.vTrans[i].y = 0.0
        m_sOccluderSwap.vTrans[i].z = 0.0
        # #endif

    m_BoundingSphere.center.x = 0.0
    m_BoundingSphere.center.y = 0.0
    m_BoundingSphere.center.z = 0.0
    m_BoundingSphere.radius = 0.0

    sprintf_s(m_acTriggerName, 128, "")

    # #ifdef dNTL_WORLD_TOOL_MODE
    m_sOccluderSwap.vRotate.x = 0.0
    m_sOccluderSwap.vRotate.y = 0.0
    m_sOccluderSwap.vRotate.z = 0.0
    m_sOccluderSwap.vScale.x = 10.0
    m_sOccluderSwap.vScale.y = 10.0
    m_sOccluderSwap.vScale.z = 10.0

    m_bTriggerCheck = False
    m_bTriggerRunable = False

    CalcOccluderData()
    # #endif

def __del__(self):
    NTL_ARRAY_DELETE(m_pPlane)

def Create(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLOccluder_Quad::Create")

    NTL_PRE(pParam)
    NTL_PRE(pParam.pPos)

    SetPosition(pParam.pPos)

    CNtlOccluderManager.GetInstance().RegisterOccluder(self)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLOccluder_Quad::Destroy")

    CNtlOccluderManager.GetInstance().UnRegisterOccluder(self)

    NTL_RETURNVOID()

def Render(self) -> "RwBool":
    NTL_FUNCTION("CNtlPLOccluder_Quad::Render")

    # #ifdef dNTL_WORLD_TOOL_MODE
    if dGET_CUR_PALETTE() == ePM_PERFORMANCE_OCCLUSION:
        for i in range(0, 2):
            aIm3DVertex = [None] * 4  # was RwIm3DVertex[4]

            if not i:
                RwD3D9SetRenderState(D3DRS_FILLMODE, D3DFILL_WIREFRAME)

            if not i or (m_bToolUI and m_iIndexPicked < 0):
                RwIm3DVertexSetPos(aIm3DVertex[0], m_vVertex[0].x, m_vVertex[0].y, m_vVertex[0].z)
                RwIm3DVertexSetPos(aIm3DVertex[1], m_vVertex[1].x, m_vVertex[1].y, m_vVertex[1].z)
                RwIm3DVertexSetPos(aIm3DVertex[2], m_vVertex[3].x, m_vVertex[3].y, m_vVertex[3].z)
                RwIm3DVertexSetPos(aIm3DVertex[3], m_vVertex[2].x, m_vVertex[2].y, m_vVertex[2].z)

                RwIm3DVertexSetRGBA(aIm3DVertex[0], 0, 0, 255, 255)
                RwIm3DVertexSetRGBA(aIm3DVertex[1], 0, 0, 255, 255)
                RwIm3DVertexSetRGBA(aIm3DVertex[2], 0, 0, 255, 255)
                RwIm3DVertexSetRGBA(aIm3DVertex[3], 0, 0, 255, 255)

                RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)

                if RwIm3DTransform(aIm3DVertex, 4, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA):
                    RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)
                    RwIm3DEnd()

                RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLFRONT)

                RwIm3DVertexSetRGBA(aIm3DVertex[0], 255, 255, 0, 255)
                RwIm3DVertexSetRGBA(aIm3DVertex[1], 255, 255, 0, 255)
                RwIm3DVertexSetRGBA(aIm3DVertex[2], 255, 255, 0, 255)
                RwIm3DVertexSetRGBA(aIm3DVertex[3], 255, 255, 0, 255)

                if RwIm3DTransform(aIm3DVertex, 4, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA):
                    RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)
                    RwIm3DEnd()

            RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)

            if not IsOccluderFuncFlag(EPLOCCLUDER_FUNC_PVS):
                for k in range(0, 4):
                    if not i or (m_bToolUI and m_iIndexPicked == k):
                        RwIm3DVertexSetRGBA(aIm3DVertex[0], 255, 0, 0, 255)
                        RwIm3DVertexSetRGBA(aIm3DVertex[1], 255, 0, 0, 255)
                        RwIm3DVertexSetRGBA(aIm3DVertex[2], 255, 0, 0, 255)
                        RwIm3DVertexSetRGBA(aIm3DVertex[3], 255, 0, 0, 255)

                        RwIm3DVertexSetPos(aIm3DVertex[0], 0.0, dPLOCCLUDER_POINT_RADIOS, 0.0)
                        RwIm3DVertexSetPos(aIm3DVertex[1], 0.0, 0.0, dPLOCCLUDER_POINT_RADIOS)
                        RwIm3DVertexSetPos(aIm3DVertex[2], -dPLOCCLUDER_POINT_RADIOS, 0.0, 0.0)
                        RwIm3DVertexSetPos(aIm3DVertex[3], 0.0, -dPLOCCLUDER_POINT_RADIOS, 0.0)

                        for j in range(0, 4):
                            mat: "RwMatrix" = None
                            RwMatrixRotate(mat, CNtlPLGlobal.m_vYAxisV3, 90.0 * j, rwCOMBINEREPLACE)
                            RwMatrixTranslate(mat, m_vVertex[k], rwCOMBINEPOSTCONCAT)
                            if RwIm3DTransform(aIm3DVertex, 4, mat, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA):
                                RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)
                                RwIm3DEnd()

            RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)
            RwD3D9SetRenderState(D3DRS_FILLMODE, D3DFILL_SOLID)

            RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
            RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
            RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

            if not m_bToolUI:
                break
    # #endif

    NTL_RETURN(True)

def SetTriggerName(self, pName) -> None:
    sprintf_s(m_acTriggerName, 128, "%s", pName)

    m_bTriggerRunable = False
    m_bTriggerCheck = strlen(m_acTriggerName)

def RunableTrigger(self, pName) -> None:
    if m_bTriggerCheck and pName:
        m_bTriggerRunable = not strcmp(m_acTriggerName, pName)
    else:
        m_bTriggerRunable = False

def Update(self, fElapsed) -> "RwBool":
    NTL_FUNCTION("CNtlPLOccluder_Base::Update")

    match m_ePlaneType:
        case EPLOCCLUDER_PLANE_ONESIDE:
            UpdateOneside(fElapsed)
        break
        case EPLOCCLUDER_PLANE_TWOSIDE:
            UpdateTwoside(fElapsed)
        break
        case EPLOCCLUDER_PLANE_BILLBOARD:
            UpdateBillboard(fElapsed)
        break

    m_bRunable = (not IsOccluderFuncFlag(EPLOCCLUDER_FUNC_PVS)) and VisibilityTest() and (m_bTriggerCheck ? m_bTriggerRunable : True)

    if m_bRunable:
        CNtlOccluderManager.GetInstance().AddOccluderVisiblity(self)

    NTL_RETURN(True)

def UpdateOneside(self, fElapsed) -> "RwBool":
    pvCameraPos = RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))

    for i in range(0, 4):
        m_vVertex[i] = m_vPos + m_vVertexOriginal[i]

    # 면을 구성한다.
    m_pPlane[EPLANE_OCCLUDER_RIGHT].PlaneFromPoints( pvCameraPos, m_vVertex[1], m_vVertex[0])  # Left
    m_pPlane[EPLANE_OCCLUDER_LEFT].PlaneFromPoints( pvCameraPos, m_vVertex[3], m_vVertex[2])  # Right
    m_pPlane[EPLANE_OCCLUDER_TOP].PlaneFromPoints( pvCameraPos, m_vVertex[2], m_vVertex[1])  # Up
    m_pPlane[EPLANE_OCCLUDER_BOTTOM].PlaneFromPoints( pvCameraPos, m_vVertex[0], m_vVertex[3])  # Down
    m_pPlane[EPLANE_OCCLUDER_NEAR].PlaneFromPoints(m_vVertex[0], m_vVertex[2], m_vVertex[1])  # Front

    return True

def UpdateTwoside(self, fElapsed) -> "RwBool":
    pvCameraPos = RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))

    for i in range(0, 4):
        m_vVertex[i] = m_vPos + m_vVertexOriginal[i]

    # 면을 구성한다.
    m_pPlane[EPLANE_OCCLUDER_RIGHT].PlaneFromPoints( pvCameraPos, m_vVertex[1], m_vVertex[0])  # Left
    m_pPlane[EPLANE_OCCLUDER_LEFT].PlaneFromPoints( pvCameraPos, m_vVertex[3], m_vVertex[2])  # Right
    m_pPlane[EPLANE_OCCLUDER_TOP].PlaneFromPoints( pvCameraPos, m_vVertex[2], m_vVertex[1])  # Up
    m_pPlane[EPLANE_OCCLUDER_BOTTOM].PlaneFromPoints( pvCameraPos, m_vVertex[0], m_vVertex[3])  # Down
    m_pPlane[EPLANE_OCCLUDER_NEAR].PlaneFromPoints(m_vVertex[0], m_vVertex[2], m_vVertex[1])  # Front

    pvCameraAt = RwMatrixGetAt(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))

    if RwV3dDotProduct(m_pPlane[EPLANE_OCCLUDER_NEAR].GetNormal(), pvCameraAt/*&vDir*/) <= 0:
        for i in range(0, EPLANE_OCCLUDER_NUM):
            m_pPlane[i].GetNormal() *= -1.0
            m_pPlane[i].GetConstant() *= -1.0
    # 	RwV3d	vDir;
    #
    # 	vDir.x = pvCameraPos->x - m_vPos.x;
    # 	vDir.y = pvCameraPos->y - m_vPos.y;
    # 	vDir.z = pvCameraPos->z - m_vPos.z;
    #
    # 	// 현재 양면이기 때문에 면이 뒤쪽이라면 방향을 바꾸어 준다.
    # 	if (RwV3dDotProduct(&m_pPlane[3].GetNormal(), &vDir) >= 0)
    # 	{
    # 		for (int i = 0; i < EPLANE_OCCLUDER_NUM; ++i)
    # 		{
    # 			m_pPlane[i].GetNormal()		*= -1.0f;
    # 			m_pPlane[i].GetConstant()	*= -1.0f;
    # 		}
    # 	}

    return True

def UpdateBillboard(self, fElapsed) -> "RwBool":
    pvCameraPos = RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
    vDir: "RwV3d" = None

    vDir.x = m_vPos.x - pvCameraPos.x
    vDir.y = 0.0
    vDir.z = m_vPos.z - pvCameraPos.z

    RwV3dNormalize(vDir, vDir)

    mat: "RwMatrix" = None

    # 빌보드 매트릭스를 연산한다.
    CNtlMath.MathGetRotationMatrix(mat, CNtlPLGlobal.m_vZAxisV3, vDir)
    *RwMatrixGetPos(mat) = m_vPos

    RwV3dTransformPoints(m_vVertex[0], m_vVertexOriginal[0], 4, mat)

    # 면을 구성한다.
    m_pPlane[EPLANE_OCCLUDER_RIGHT].PlaneFromPoints( pvCameraPos, m_vVertex[1], m_vVertex[0])  # Left
    m_pPlane[EPLANE_OCCLUDER_LEFT].PlaneFromPoints( pvCameraPos, m_vVertex[3], m_vVertex[2])  # Right
    m_pPlane[EPLANE_OCCLUDER_TOP].PlaneFromPoints( pvCameraPos, m_vVertex[2], m_vVertex[1])  # Up
    m_pPlane[EPLANE_OCCLUDER_BOTTOM].PlaneFromPoints( pvCameraPos, m_vVertex[0], m_vVertex[3])  # Down
    m_pPlane[EPLANE_OCCLUDER_NEAR].PlaneFromPoints(m_vVertex[0], m_vVertex[2], m_vVertex[1])  # Front

    return True

def VisibilityTest(self) -> "RwBool":
    if RwCameraFrustumTestSphere(CNtlPLGlobal.m_RwCamera, m_BoundingSphere):
        nearPlane: "CNtlPlane" = None
        vPlanePos = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
        vPlaneDir = *RwMatrixGetAt(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))

        if RwV3dDotProduct(m_vPos, CNtlPLGlobal.m_RwCamera.frustumPlanes[1].plane.normal) - CNtlPLGlobal.m_RwCamera.frustumPlanes[1].plane.distance >= 0.0:
            return False

        if RwV3dDotProduct(m_pPlane[EPLANE_OCCLUDER_NEAR].GetNormal(), &(vPlanePos - m_vPos)) >= 0.0:
            return False



        fDist = m_pPlane[EPLANE_OCCLUDER_NEAR].DotProduct(vPlanePos)
        if fDist > 0.0:
            return False
        return True
    return False

def OccluderTestSphere(self, pSphere) -> "RwBool":
    if IsOccluderFuncFlag(EPLOCCLUDER_FUNC_PORTAL):
        fDist: "RwReal" = None

        fDist = m_pPlane[EPLANE_OCCLUDER_NEAR].DotProduct(pSphere.center)
        if fDist <= -pSphere.radius:
            return False

        fDist = m_pPlane[EPLANE_OCCLUDER_LEFT].DotProduct(pSphere.center)
        if fDist <= -pSphere.radius:
            return True

        fDist = m_pPlane[EPLANE_OCCLUDER_RIGHT].DotProduct(pSphere.center)
        if fDist <= -pSphere.radius:
            return True

        fDist = m_pPlane[EPLANE_OCCLUDER_TOP].DotProduct(pSphere.center)
        if fDist <= -pSphere.radius:
            return True

        fDist = m_pPlane[EPLANE_OCCLUDER_BOTTOM].DotProduct(pSphere.center)
        if fDist <= -pSphere.radius:
            return True

        return False
    else:
        fDist: "RwReal" = None

        fDist = m_pPlane[EPLANE_OCCLUDER_NEAR].DotProduct(pSphere.center)
        if fDist <= -pSphere.radius:
            return False

        fDist = m_pPlane[EPLANE_OCCLUDER_LEFT].DotProduct(pSphere.center)
        if fDist <= pSphere.radius:
            return False

        fDist = m_pPlane[EPLANE_OCCLUDER_RIGHT].DotProduct(pSphere.center)
        if fDist <= pSphere.radius:
            return False

        fDist = m_pPlane[EPLANE_OCCLUDER_TOP].DotProduct(pSphere.center)
        if fDist <= pSphere.radius:
            return False

        # 바닥 면은 Portal이 아닌 경우 굳이 할 필요는 없다. Occluder는 공중에 뛰어서 배치 하지 않는다.
        # 		fDist = m_pPlane[EPLANE_OCCLUDER_BOTTOM].DotProduct(&pSphere->center);
        # 		if (fDist <= pSphere->radius)
        # 		{
        # 			return FALSE;
        # 		}
        return True
    return False

def OccluderTestBox(self, pBox) -> "RwBool":
    # 정확하지 않다. 정확한 판단을 하기 위해서 연산이 추가된다.
    # 하지만 모든 점이 Occluder Frustum 안에 없다면, Render 해야되기 때문에 정확하게 연산할
    # 필요는 없을 것 같다.
    if pBox.inf.x == pBox.sup.x and pBox.inf.y == pBox.sup.y and pBox.inf.z == pBox.sup.z:
        return False

    if IsOccluderFuncFlag(EPLOCCLUDER_FUNC_PORTAL):
        fDistInf: "RwReal" = None
        fDistSup: "RwReal" = None

        fDistInf = m_pPlane[EPLANE_OCCLUDER_NEAR].DotProduct(pBox.inf)
        fDistSup = m_pPlane[EPLANE_OCCLUDER_NEAR].DotProduct(pBox.sup)
        if fDistInf <= 0 and fDistSup <= 0:
            return True

        fDistInf = m_pPlane[EPLANE_OCCLUDER_LEFT].DotProduct(pBox.inf)
        fDistSup = m_pPlane[EPLANE_OCCLUDER_LEFT].DotProduct(pBox.sup)
        if fDistInf <= 0 and fDistSup <= 0:
            return True

        fDistInf = m_pPlane[EPLANE_OCCLUDER_RIGHT].DotProduct(pBox.inf)
        fDistSup = m_pPlane[EPLANE_OCCLUDER_RIGHT].DotProduct(pBox.sup)
        if fDistInf <= 0 and fDistSup <= 0:
            return True

        fDistInf = m_pPlane[EPLANE_OCCLUDER_TOP].DotProduct(pBox.inf)
        fDistSup = m_pPlane[EPLANE_OCCLUDER_TOP].DotProduct(pBox.sup)
        if fDistInf <= 0 and fDistSup <= 0:
            return True

        fDistInf = m_pPlane[EPLANE_OCCLUDER_BOTTOM].DotProduct(pBox.inf)
        fDistSup = m_pPlane[EPLANE_OCCLUDER_BOTTOM].DotProduct(pBox.sup)
        if fDistInf <= 0 and fDistSup <= 0:
            return True

        return False
    else:
        fDistInf: "RwReal" = None
        fDistSup: "RwReal" = None

        fDistInf = m_pPlane[EPLANE_OCCLUDER_LEFT].DotProduct(pBox.inf)
        fDistSup = m_pPlane[EPLANE_OCCLUDER_LEFT].DotProduct(pBox.sup)
        if fDistInf <= 0 or fDistSup <= 0:
            return False

        fDistInf = m_pPlane[EPLANE_OCCLUDER_RIGHT].DotProduct(pBox.inf)
        fDistSup = m_pPlane[EPLANE_OCCLUDER_RIGHT].DotProduct(pBox.sup)
        if fDistInf <= 0 or fDistSup <= 0:
            return False

        fDistInf = m_pPlane[EPLANE_OCCLUDER_TOP].DotProduct(pBox.inf)
        fDistSup = m_pPlane[EPLANE_OCCLUDER_TOP].DotProduct(pBox.sup)
        if fDistInf <= 0 or fDistSup <= 0:
            return False

        # 		fDistInf = m_pPlane[EPLANE_OCCLUDER_BOTTOM].DotProduct(&pBox->inf);
        # 		fDistSup = m_pPlane[EPLANE_OCCLUDER_BOTTOM].DotProduct(&pBox->sup);
        # 		if (fDistInf <= 0 || fDistSup <= 0)
        # 		{
        # 			return FALSE;
        # 		}

        fDistInf = m_pPlane[EPLANE_OCCLUDER_NEAR].DotProduct(pBox.inf)
        fDistSup = m_pPlane[EPLANE_OCCLUDER_NEAR].DotProduct(pBox.sup)
        if fDistInf <= 0 or fDistSup <= 0:
            return False

        return True
    return False

def CalcBoundingSphere(self) -> None:
    #
    # 2 1
    # 3 0

    fLB2RT = RwV3dLength(&(m_vVertexOriginal[0] - m_vVertexOriginal[2]))
    fLT2RB = RwV3dLength(&(m_vVertexOriginal[1] - m_vVertexOriginal[3]))

    if fLB2RT > fLT2RB:
        m_BoundingSphere.center = CNtlMath.Interpolation(m_vVertexOriginal[0], m_vVertexOriginal[2], 0.5) + m_vPos
        m_BoundingSphere.radius = fLB2RT * 0.5
    else:
        m_BoundingSphere.center = CNtlMath.Interpolation(m_vVertexOriginal[1], m_vVertexOriginal[3], 0.5) + m_vPos
        m_BoundingSphere.radius = fLT2RB * 0.5

def Pick(self, pfDist, piIndex) -> "RwBool":
    ptPickScreen: "RwV2d" = None
    ptPickScreen.x = dGET_MOUSE().GetPosClicked().x
    ptPickScreen.y = dGET_MOUSE().GetPosClicked().y

    rayCamera: "RwLine" = None
    RwCameraCalcPixelRay(CNtlPLGlobal.m_RwCamera, rayCamera, ptPickScreen)

    RwV3d vDirRay, vRayDeltha
    RwV3dSubMacro(vDirRay, rayCamera.end, rayCamera.start)
    RwV3dSubMacro(vRayDeltha, dGET_COLLISION_INFO().RayIntersectionPt4Terrain, rayCamera.start)

    RwV3dNormalize(vDirRay, vDirRay)

    bPicked = False
    fTemp = 0.0

    # 버텍스를 선택 했는지 여부를 확인 한다.
    if piIndex:
        *piIndex = -1
        for i in range(0, 4):
            vLength = m_vVertex[i] - rayCamera.start
            fLength = RwV3dLength(&(vLength - (RwV3dDotProduct(vDirRay, vLength) * vDirRay)))
            if fLength <= dPLOCCLUDER_POINT_RADIOS:
                bPicked = True
                *pfDist = RwV3dLength(vLength)
                *piIndex = i
                break

    # 뒷면 앞면 모두 픽킹이 가능하다.
    if RtIntersectionLineTriangle(rayCamera.start, vRayDeltha, m_vVertex[0], m_vVertex[1], m_vVertex[2], fTemp):
        bPicked = True
    elif RtIntersectionLineTriangle(rayCamera.start, vRayDeltha, m_vVertex[0], m_vVertex[2], m_vVertex[3], fTemp):
        bPicked = True
    elif RtIntersectionLineTriangle(rayCamera.start, vRayDeltha, m_vVertex[2], m_vVertex[1], m_vVertex[0], fTemp):
        bPicked = True
    elif RtIntersectionLineTriangle(rayCamera.start, vRayDeltha, m_vVertex[3], m_vVertex[2], m_vVertex[0], fTemp):
        bPicked = True

    if bPicked:
        *pfDist = fTemp
    return bPicked

def PVSTest(self, pvStart, pvEnd) -> "RwBool":
    vVertex = [None] * 4  # was RwV3d[4]

    if m_ePlaneType == EPLOCCLUDER_PLANE_BILLBOARD:
        vDir: "RwV3d" = None

        vDir.x = m_vPos.x - pvStart.x
        vDir.y = 0.0
        vDir.z = m_vPos.z - pvStart.z

        RwV3dNormalize(vDir, vDir)

        mat: "RwMatrix" = None
        CNtlMath.MathGetRotationMatrix(mat, CNtlPLGlobal.m_vZAxisV3, vDir)
        *RwMatrixGetPos(mat) = m_vPos

        RwV3dTransformPoints(vVertex[0], m_vVertexOriginal[0], 4, mat)
    else:
        for i in range(0, 4):
            vVertex[i] = m_vVertexOriginal[i] + m_vPos

    # intersection check를 위해서 y 값을 조정한다.
    vVertex[0].y = -2048.0
    vVertex[3].y = -2048.0

    fDist: "RwReal" = None
    vRayDeltha: "RwV3d" = None
    RwV3dSubMacro(vRayDeltha, pvEnd, pvStart)

    if RtIntersectionLineTriangle(pvStart, vRayDeltha, vVertex[0], vVertex[1], vVertex[2], fDist):
        return True
    elif RtIntersectionLineTriangle(pvStart, vRayDeltha, vVertex[0], vVertex[2], vVertex[3], fDist):
        return True

    # 양면일 경우는 뒷면도 확인해야 한다.
    if m_ePlaneType == EPLOCCLUDER_PLANE_TWOSIDE:
        if RtIntersectionLineTriangle(pvStart, vRayDeltha, vVertex[2], vVertex[1], vVertex[0], fDist):
            return True
        elif RtIntersectionLineTriangle(pvStart, vRayDeltha, vVertex[3], vVertex[2], vVertex[0], fDist):
            return True

    return False

# #ifdef dNTL_WORLD_TOOL_MODE
def CalcOccluderData(self) -> None:
    mat: "RwMatrix" = None

    if IsOccluderFuncFlag(EPLOCCLUDER_FUNC_PVS):
        # PVS 용 더미 오클루더 일 경우. Scale은 384.0f 가 Max 이다.
        CLAMP(m_sOccluderSwap.vScale.x, 1.0, 384.0)
        CLAMP(m_sOccluderSwap.vScale.y, 1.0, 384.0)
        m_sOccluderSwap.vScale.z = 1.0
    else:
        # 일반(사각형) 오클루더 일 경우. Scale은 512.0f 가 Max 이다.
        CLAMP(m_sOccluderSwap.vScale.x, 1.0, 512.0)
        CLAMP(m_sOccluderSwap.vScale.y, 1.0, 512.0)
        m_sOccluderSwap.vScale.z = 1.0

    RwMatrixScale(mat, m_sOccluderSwap.vScale, rwCOMBINEREPLACE)

    # 빌보드 일때는 vRotate가 적용 되지 않는다.
    if GetOccluderPlaneType() != EPLOCCLUDER_PLANE_BILLBOARD:
        RwMatrixRotate(mat, CNtlPLGlobal.m_vYAxisV3, m_sOccluderSwap.vRotate.y, rwCOMBINEPOSTCONCAT)

    # Vertex Index :	2 1 : 5 Datum
    #					3 0
    vVertex = [  # initializer list, now a list
        ,
        ,
        ,
        ,
        ]

    if IsOccluderFuncFlag(EPLOCCLUDER_FUNC_PVS):
        RwV3dTransformPoints(m_vVertexOriginal[0], vVertex[0], 4, mat)
    else:
        vTemp = [None] * 4  # was RwV3d[4]
        for i in range(0, 4):
            RwV3dAdd(vTemp[i], vVertex[i], m_sOccluderSwap.vTrans[i])

        RwV3dTransformPoints(m_vVertexOriginal[0], vTemp[0], 4, mat)

        # 일반(사각형) 오클루더 일 경우. Vertex Trans를 지원하기 때문에. Max(512.0f)를 넘었는지 확인하고 교정한다.
        for i in range(0, 4):
            vDir: "RwV3d" = None
            vBackupY: "RwReal" = None
            fLength: "RwReal" = None

            vDir = m_vVertexOriginal[i]
            vDir.y = 0.0
            vBackupY= m_vVertexOriginal[i].y
            fLength = RwV3dLength(vDir)
            if fLength > 256.0:
                RwV3dNormalize(vDir, vDir)
                RwV3dScale(m_vVertexOriginal[i], vDir, 256.0)
                m_vVertexOriginal[i].y = vBackupY

    CalcBoundingSphere()

def SaveSwapFile(self, x, y, z) -> None:
    vSectorPos: "RwV3d" = None

    vSectorPos.x = x
    vSectorPos.y = y
    vSectorPos.z = z

    iSectorIdx = GetSceneManager().GetWorld().GetWorldFieldMgr().GetSectorIdx(vSectorPos)
    if iSectorIdx != -1:
        pSector = &GetSceneManager().GetWorld().GetWorldFieldMgr().m_pSectors[iSectorIdx]

        _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
        if _chdir("swap") == -1:
            _mkdir("swap")
            _chdir("swap")

        if _chdir("occ") == -1:
            _mkdir("occ")
            _chdir("occ")

        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.ocq", iSectorIdx)

        pFile: "FILE" = None
        if fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return

        iNum = RwInt32(pSector.m_vecNtlPLEntityOccluder_Quad.size())

        fwrite(iNum, len(RwInt32), 1, pFile)
        for i in range(0, iNum):
            pOccluder = CNtlPLOccluder_Quad(pSector.m_vecNtlPLEntityOccluder_Quad.at(i))
            fwrite(pOccluder.m_sOccluderSwap.vScale, len(RwV3d), 1, pFile)
            fwrite(pOccluder.m_sOccluderSwap.vRotate, len(RwV3d), 1, pFile)
            fwrite(pOccluder.m_sOccluderSwap.vTrans[0], len(RwV3d)* 4, 1, pFile)

        fclose(pFile)
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

def LoadSwapFile(self, x, y, z) -> None:
    vSectorPos: "RwV3d" = None

    vSectorPos.x = x
    vSectorPos.y = y
    vSectorPos.z = z

    iSectorIdx = GetSceneManager().GetWorld().GetWorldFieldMgr().GetSectorIdx(vSectorPos)
    if iSectorIdx != -1:
        pSector = &GetSceneManager().GetWorld().GetWorldFieldMgr().m_pSectors[iSectorIdx]

        _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
        _chdir("swap")
        _chdir("occ")

        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.ocq", iSectorIdx)

        pFile: "FILE" = None
        if fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "rb"):
            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return

        iNum: "RwInt32" = None

        fread(iNum, len(RwInt32), 1, pFile)

        for i in range(0, iNum):
            pOccluder = CNtlPLOccluder_Quad(pSector.m_vecNtlPLEntityOccluder_Quad.at(i))
            fread(pOccluder.m_sOccluderSwap.vScale, len(RwV3d), 1, pFile)
            fread(pOccluder.m_sOccluderSwap.vRotate, len(RwV3d), 1, pFile)
            fread(pOccluder.m_sOccluderSwap.vTrans[0], len(RwV3d)* 4, 1, pFile)

        fclose(pFile)
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
# #endif

def LoadFromFile(self, pFile) -> "RwBool":
    iPlaneType: "RwInt32" = None
    fread(iPlaneType, len(RwInt32), 1, pFile)

    acTemp = [None] * 128  # was RwChar[128]
    fread(acTemp, len(RwChar) * 128, 1, pFile)

    for j in range(0, 4):
        vVertex: "RwV3d" = None
        fread(vVertex, len(RwV3d), 1, pFile)
        SetVertexOriginal(j, vVertex)

    SetOccluderPlaneType(iPlaneType)
    SetTriggerName(acTemp)
    CalcBoundingSphere()

    return True

def SaveIntoFile(self, pFile) -> "RwBool":
    iPlaneType = GetOccluderPlaneType()
    fwrite(iPlaneType, len(RwInt32), 1, pFile)

    acTemp = [None] * 128  # was RwChar[128]
    strcpy_s(acTemp, 128, GetTriggerName())
    fwrite(acTemp, len(RwChar) * 128, 1, pFile)

    for i in range(0, 4):
        vTemp = *GetVertexOriginal(i)
        fwrite(vTemp, len(RwV3d), 1, pFile)

    return True

def SkipToFile(self, pFile) -> "RwInt32":
    iRange = len(RwInt32) + (len(RwChar) * 128) + len(RwV3d) + len(RwV3d) + len(RwV3d) + len(RwV3d)

    .fseek(pFile, iRange, SEEK_CUR)

    return .ftell(pFile)

def SaveIntoFileFromFileMem(self, pFile, pFileMem) -> "BYTE":
    iPlaneType: "RwInt32" = None
    CopyMemory(iPlaneType, pFileMem, len(RwInt32))  # iPlaneType
    pFileMem += len(RwInt32)
    .fwrite(iPlaneType, len(RwInt32), 1, pFile)

    acTemp = [None] * 128  # was RwChar[128]
    CopyMemory(acTemp, pFileMem, len(RwChar) * 128)
    pFileMem += len(RwChar) * 128
    .fwrite(acTemp, len(RwChar) * 128, 1, pFile)

    for i in range(0, 4):
        vTemp: "RwV3d" = None
        CopyMemory(vTemp, pFileMem, len(RwV3d))  # vVertex
        pFileMem += len(RwV3d)
        .fwrite(vTemp, len(RwV3d), 1, pFile)

    return pFileMem

def SkipToFileMem(self, pFileMem) -> "BYTE":
    pFileMem += len(RwInt32)

    pFileMem += len(RwChar) * 128

    for i in range(0, 4):
        pFileMem += len(RwV3d)

    return pFileMem

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
