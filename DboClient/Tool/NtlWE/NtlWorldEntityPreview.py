# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWorldEntityPreview.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWorldEntityPreview.cpp` (164 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NtlWorldEntityPreview import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from ntlworlddi import *  # noqa: F403 (it is fine)
from NtlPLCameraRenderTexture import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)


def __init__(self):
    m_pR2T = NTL_NEW CNtlPLCameraRenderTexture
    m_pR2T.Create(512, 512, 512, 512, 45.0, True)
    m_pR2T.SetFar(1000.0)

    PosCam = [0.0, 10.0, -10.0]
    PosLookAt = [0.0, 0.0, 0.0]

    m_pR2T.SetCameraPosition(PosCam, PosLookAt)

    # preview texture & frame
    m_pPreviewTexFrame = CNtlPLResourceManager.GetInstance().LoadTexture("PreviewFrame", "Tool\\SABER\\Texture\\UI\\")
    DBO_ASSERT(m_pPreviewTexFrame, "Texture load failed.")

    recipCameraZ = 1.0 / RwCameraGetNearClipPlane(CNtlPLGlobal.m_RwCamera)
    nStartX = 0
    nStartY = 512
    width = 512
    height = 512

    RwIm2DVertexSetScreenX(m_PreviewTexPanel[0], nStartX - 0.5)
    RwIm2DVertexSetScreenY(m_PreviewTexPanel[0], nStartY - 0.5)
    RwIm2DVertexSetScreenZ(m_PreviewTexPanel[0], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_PreviewTexPanel[0], recipCameraZ)
    RwIm2DVertexSetU(m_PreviewTexPanel[0], 0, recipCameraZ)
    RwIm2DVertexSetV(m_PreviewTexPanel[0], 0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_PreviewTexPanel[0], 255, 255, 255, 255)

    RwIm2DVertexSetScreenX(m_PreviewTexPanel[1], nStartX - 0.5)
    RwIm2DVertexSetScreenY(m_PreviewTexPanel[1], nStartY + height - 0.5)
    RwIm2DVertexSetScreenZ(m_PreviewTexPanel[1], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_PreviewTexPanel[1], recipCameraZ)
    RwIm2DVertexSetU(m_PreviewTexPanel[1], 0, recipCameraZ)
    RwIm2DVertexSetV(m_PreviewTexPanel[1], 1, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_PreviewTexPanel[1], 255, 255, 255, 255)

    RwIm2DVertexSetScreenX(m_PreviewTexPanel[2], nStartX + width - 0.5)
    RwIm2DVertexSetScreenY(m_PreviewTexPanel[2], nStartY - 0.5)
    RwIm2DVertexSetScreenZ(m_PreviewTexPanel[2], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_PreviewTexPanel[2], recipCameraZ)
    RwIm2DVertexSetU(m_PreviewTexPanel[2], 1, recipCameraZ)
    RwIm2DVertexSetV(m_PreviewTexPanel[2], 0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_PreviewTexPanel[2], 255, 255, 255, 255)

    RwIm2DVertexSetScreenX(m_PreviewTexPanel[3], nStartX + width - 0.5)
    RwIm2DVertexSetScreenY(m_PreviewTexPanel[3], nStartY + height - 0.5)
    RwIm2DVertexSetScreenZ(m_PreviewTexPanel[3], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_PreviewTexPanel[3], recipCameraZ)
    RwIm2DVertexSetU(m_PreviewTexPanel[3], 1, recipCameraZ)
    RwIm2DVertexSetV(m_PreviewTexPanel[3], 1, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_PreviewTexPanel[3], 255, 255, 255, 255)

def __del__(self):
    RwTextureDestroy(m_pPreviewTexFrame)
    m_pR2T.Destroy()
    NTL_DELETE(m_pR2T)

def GetCamera(self) -> "RwCamera":
    return m_pR2T.GetCamera()

def SetRotation(self, m_Rot) -> "VOID":
    pass  # TODO(snake): port the rest of this


def SetCameraAtObj(self, _pNtlPLEntity) -> "VOID":
    CNtlMath.MathRwV3dAssign(m_Rot, 0.0, 0.0, 0.0)
    m_Scale = 0.0

    Rot = [10.0, 180.0, 0.0]

    # light direction
    mRay: "RwMatrix" = None
    RwMatrixRotate(mRay, XAxis, Rot.x, rwCOMBINEREPLACE)
    RwMatrixRotate(mRay, YAxis, Rot.y, rwCOMBINEPOSTCONCAT)
    RwMatrixUpdate(mRay)

    # camera direction
    pCamFrame = RwCameraGetFrame(m_pR2T.GetCamera())
    RwMatrixCopy(RwFrameGetMatrix(pCamFrame), mRay)
    RwFrameUpdateObjects(pCamFrame)

    # Set the frustum (a cube) to enclose an object of the given radius.
    # The frustum may be centered on the object using
    #if (_pNtlPLEntity->GetClassType() == PLENTITY_OBJECT)
    #{
    #	static_cast<CNtlPLObject*>(_pNtlPLEntity)->CalcBoundingSphere();
    #}

    vw: "RwV2d" = None
    pSphere = _pNtlPLEntity.GetBoundingSphere()
    Radius = pSphere.radius

    m_pR2T.SetFar(2.0 * Radius)
    m_pR2T.SetNear(0.001 * Radius)
    vw.x = 1.0
    vw.y = 1.0
    RwCameraSetViewWindow(m_pR2T.GetCamera(), vw)

    # Set the center of the doodads camera frustum volume.
    # -0.5f could be changed 'cos the frustum is orthogonal.
    # It depends on deciding how big the frustum could include objects but if the cam. was far from the target,
    # shadow texture detail will be more lower.
    pCamMatrix = RwFrameGetMatrix(pCamFrame)
    Translation: "RwV3d" = None

    RwV3dNegate(Translation, RwMatrixGetPos(pCamMatrix)); Translation.y += Radius * 0.25
    #RwV3dAdd(&Translation, &Translation, &pSphere->center);
    RwV3dIncrementScaled(Translation, RwMatrixGetAt(pCamMatrix), -0.8 * RwCameraGetFarClipPlane(m_pR2T.GetCamera()))

    RwFrameTranslate(pCamFrame, Translation, rwCOMBINEPOSTCONCAT)

    m_pR2T.SetFar(1000.0)

def Update(self, pNtlPLEntity) -> "VOID":
    m_Rot.y += g_GetElapsedTime() * 10.0

    RotOld: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(RotOld, pNtlPLEntity.GetRotate().x, pNtlPLEntity.GetRotate().y, pNtlPLEntity.GetRotate().z)

    pNtlPLEntity.SetRotate(m_Rot.x, m_Rot.y, m_Rot.z)

    m_pR2T.RenderTexture(pNtlPLEntity)

    pNtlPLEntity.SetRotate(RotOld.x, RotOld.y, RotOld.z)

def Render(self) -> "VOID":
    PosScreen = [0, 512]
    LenScreen = [512, 512]

    # preview frame
    UpdateAlphaState(True)

    RwD3D9SetTexture(m_pPreviewTexFrame, 0)
    RwIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, m_PreviewTexPanel, 4)

    UpdateAlphaState(False)

    # preview render2surface
    m_pR2T.Render(CNtlPLGlobal.m_RwCamera, PosScreen, LenScreen)
