# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWorldEntity.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWorldEntity.cpp` (823 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLWorldState import *  # noqa: F403 (it is fine)
from NtlPLEntityFreeList import *  # noqa: F403 (it is fine)
from NtlPLResource import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from Ntlworldinterface import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlPLWorldProp import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager4RWWorld import *  # noqa: F403 (it is fine)
from rtpick import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from NtlWorldBrush import *  # noqa: F403 (it is fine)
from NtlWorldBrushCircle import *  # noqa: F403 (it is fine)
from NtlWorldBrushRectangle import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlPLSky import *  # noqa: F403 (it is fine)
from NtlPLSkyDragon import *  # noqa: F403 (it is fine)
from NtlPLPicking import *  # noqa: F403 (it is fine)
from ntlworlddi import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from ntltext import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from table import *  # noqa: F403 (it is fine)
from NtlWorldLTManager import *  # noqa: F403 (it is fine)


def new(size) -> "void* CNtlPLWorldEntity.operator":
    NTL_FUNCTION("CNtlPLWorldEntity::operator new")

    NTL_RETURN(CNtlPLEntityFreeList.Alloc(PLENTITY_WORLD))

def delete(pObj) -> "void CNtlPLWorldEntity.operator":
    NTL_FUNCTION("CNtlPLWorldEntity::operator delete")

    CNtlPLEntityFreeList.Free(PLENTITY_WORLD, pObj)

    NTL_RETURNVOID()

def GetPlayerPosition(self, Pos) -> "RwBool":
    if GetWorldReady():
        Pos = m_AvatarPos
        return True

    return False

def SetPlayerPosition(self, Pos) -> None:
    .CopyMemory(m_AvatarPos, Pos, len(RwV3d))

def SetPortalPosition(self, Pos, _RUFInitFlag=True*/) -> "RwBool":
    CNtlPLWorldState.InitSpace()

    m_pNtlWorldFieldManger.SetPortalPosition(Pos, _RUFInitFlag)

    return True

def SetDNEffect(self, Brightness) -> "RwBool":
    if Brightness < 0 or Brightness > 255:
        return False

    dGET_WORLD_PARAM().ClrDayAndNight = (Brightness << 16) | (Brightness << 8) | (Brightness << 0)

    return True

def GetAtomic(self, Pos) -> "RpAtomic":
    IdxSector = m_pNtlWorldFieldManger.GetSectorIdx(Pos)

    if IdxSector == -1:
        return None
    else:
        return m_pNtlWorldFieldManger.GetAtomic(Pos)

    return None

def Init(self) -> None:
    NTL_FUNCTION("CNtlPLWorldEntity::Init")

    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)
    m_pNtlWorld = None
    # #endif

    m_pNtlPLResource = None
    m_pNtlWorldFieldManger = None
    m_pNtlBrush = None

    SetLayer(PLENTITY_LAYER_RWWORLD)
    SetClassType(PLENTITY_WORLD)
    SetFlags(NTL_PLEFLAG_ATTACH | NTL_PLEFLAG_NOT_PROPERTY_USED)

    CNtlMath.MathRwV3dAssign(m_AvatarPos, 0.0, 0.0, 0.0)

    NTL_RETURNVOID()

def IsAnotherFieldChanged(self) -> "RwBool":
    if not m_pNtlWorldFieldManger:
        return False

    return m_pNtlWorldFieldManger.GetFieldPropVariationStarting()

def Create(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLWorldEntity::Init")

    # #ifdef dNTL_WORLD_TOOL_MODE
    m_pNtlWorld = RpNtlWorldCreate()
    DBO_ASSERT(m_pNtlWorld, "World create failed.")

    if m_pNtlWorld:
        CNtlPLGlobal.SetActiveWorld(m_pNtlWorld)
    # #endif

    NTL_RETURN(True)

def CreateWorld(self, SPos) -> None:
    NTL_PRE(m_pNtlWorldFieldManger == None)

    CNtlPLWorldState.Init()

    #	DBO_WARNING_MESSAGE("dGET_WORLD_PARAM()->WorldType: " << dGET_WORLD_PARAM()->WorldType);
    if dGET_WORLD_PARAM().WorldType == 0:
        m_pNtlWorldFieldManger = NTL_NEW CNtlWorldFieldManager(None, SPos, AW_HEGITHFIELD)
        CNtlPLWorldState.eActiveWorldType = AW_HEGITHFIELD
    else:
        m_pNtlWorldFieldManger = NTL_NEW CNtlWorldFieldManager4RWWorld(None, SPos, AW_RWWORLD)
        CNtlPLWorldState.eActiveWorldType = AW_RWWORLD

    DBO_ASSERT(m_pNtlWorldFieldManger, "Memory alloc failed.")

    m_pNtlWorldFieldManger.Init(None, SPos)

    # #ifdef dNTL_WORLD_TOOL_MODE
    # create circular brush 4 default
    m_pNtlBrush = NTL_NEW CNtlWorldBrush
    pController = NTL_NEW CNtlWB_Circle<CNtlWorldFieldManager>(eNBT_CIRCLE, m_pNtlWorldFieldManger, CNtlWorldFieldManager.GetWorldSectorHeight)
    m_pNtlBrush.SetController(pController)
    # #endif

    # #ifndef dNTL_WORLD_TOOL_MODE

    m_AvatarPos = SPos

    # #endif

def Destroy(self) -> None:
    if m_pNtlWorldFieldManger:
        m_pNtlWorldFieldManger.SaveCurFieldsBeforeExit()
        m_pNtlWorldFieldManger.Free()
        NTL_DELETE(m_pNtlWorldFieldManger)

    # #ifdef dNTL_WORLD_TOOL_MODE
    if m_pNtlWorld:
        RpWorldDestroy(m_pNtlWorld)
        m_pNtlWorld = None
    # #endif

    CNtlPLWorldState.Terminate()

    CNtlPLGlobal.SetActiveWorld(None)

    NTL_DELETE(m_pNtlBrush)

def SetProperty(self, pProperty) -> "RwBool":
    NTL_FUNCTION("CNtlPLWorldEntity::SetProperty")

    if pProperty == None:
        NTL_RETURN(False)

    pWorldProperty = CNtlPLWorldProp(CNtlPLProperty(pProperty))
    if pWorldProperty == None:
        NTL_RETURN( False )

    NTL_RETURN(True)

def GetMonoFactor(self) -> "RwReal":
    return m_pNtlWorldFieldManger.GetMonoFactor()

def GetMapNameCode(self, Pos) -> "TBLIDX":
    NtlFieldProp: "sNTL_FIELD_PROP" = None
    if not m_pNtlWorldFieldManger.GetAFieldProp(Pos, NtlFieldProp):
        return 0xffffffff

    if not _stricmp(NtlFieldProp._Name, "null") or not _stricmp(NtlFieldProp._Name, ""):
        return 0xffffffff

    return TBLIDX(.atoi(NtlFieldProp._Name))

def GetWorldFieldIdx(self, Pos, FieldSPos) -> "RwInt32":
    FieldIdx = m_pNtlWorldFieldManger.GetFieldIdx(Pos)

    if FieldIdx != -1:
        FieldSPos = CNtlWorldField(m_pNtlWorldFieldManger.GetFields())[FieldIdx].GetSPos()
    else:
        FieldSPos.x = FieldSPos.y = FieldSPos.z = 0.0

    return FieldIdx

def GetMapTileProp(self, Pos) -> "DWORD":
    return m_pNtlWorldFieldManger.GetMapTileProp(Pos)

def GetMaterialTileProp(self, Pos) -> "BYTE":
    return m_pNtlWorldFieldManger.GetMaterialTileProp(Pos)

def GetWorldShadowColor(self, vPos, pOutColor) -> "RwBool":
    return m_pNtlWorldFieldManger.GetWorldShadowColor(vPos, pOutColor)

def GetWorldLightColor(self, vPos, pOutColor, bCalcShadow) -> "RwBool":
    return m_pNtlWorldFieldManger.GetWorldLightColor(vPos, pOutColor, bCalcShadow)

def GetWaterHeight(self, Pos) -> "RwReal":
    return m_pNtlWorldFieldManger.GetWaterHeight(Pos)

def GetAFieldProp(self, Pos, NtlFieldProp) -> "RwBool":
    m_pNtlWorldFieldManger.GetAFieldProp(Pos, NtlFieldProp)

    return True

def GetWorldDecal(self, vPosition, vSize, nPolyMaxCount, nRenderVertexCount, fUpdateVertextRadius, pVertices, OffsetY) -> "RwBool":
    NTL_FUNCTION("CNtlPLWorldEntity::GetWorldDecal")

    NTL_RETURN(m_pNtlWorldFieldManger.GetWorldDecal(vPosition, vSize, nPolyMaxCount, nRenderVertexCount, fUpdateVertextRadius, pVertices, OffsetY))

def GetWorldSectorHeight(self, Pos) -> "RwReal":
    if not m_pNtlWorldFieldManger:
        return -999.0

    return m_pNtlWorldFieldManger.GetWorldSectorHeight(Pos)

def IsWorking(self) -> "bool":
    if m_pNtlWorldFieldManger:
        return True
    else:
        return False

def PickTerrainAndWater(self, ScreenPosX, ScreenPosY, _IntersectionPt) -> "RwBool":
    return m_pNtlWorldFieldManger.Pick(ScreenPosX, ScreenPosY, _IntersectionPt, None)

def PickTerrainAndWater(self, StartPos, EndPos, _IntersectionPt) -> "RwBool":
    return m_pNtlWorldFieldManger.Pick(StartPos, EndPos, _IntersectionPt, None)

def PickTerrain(self, ScreenPosX, ScreenPosY, _IntersectionPt) -> "RwBool":
    return m_pNtlWorldFieldManger.PickTerrain(ScreenPosX, ScreenPosY, _IntersectionPt)

def PickTerrain(self, StartPos, EndPos, _IntersectionPt) -> "RwBool":
    return m_pNtlWorldFieldManger.PickTerrain(StartPos, EndPos, _IntersectionPt)

def Pick(self, ScreenPosX, ScreenPosY, _IntersectionPt) -> "RwBool":
    return m_pNtlWorldFieldManger.Pick(ScreenPosX, ScreenPosY, _IntersectionPt, None)

def Pick(self, StartPos, EndPos, _IntersectionPt) -> "RwBool":
    return m_pNtlWorldFieldManger.Pick(StartPos, EndPos, _IntersectionPt, None)

def OnBtnDN(self, x, y) -> None:
    if not m_pNtlWorldFieldManger:
        return

    if m_pNtlWorldFieldManger:
        vPickPos: "RwV3d" = None
        dGET_COLLISION_INFO_UPDATE() = True
        m_pNtlWorldFieldManger.Pick(x, y, vPickPos, dGET_COLLISION_INFO())
        dGET_COLLISION_INFO_UPDATE() = False

    if not m_pNtlBrush:
        return

    match dGET_CUR_PALETTE():
        case ePM_TERRAIN:
            if m_pNtlBrush.GetController():
                if m_pNtlBrush.GetController().GetID() == eNBT_RECTANGLE:
                    Pos: "RwV3d" = None
                    CNtlMath.MathRwV3dAssign(Pos, dGET_COLLISION_INFO().RayIntersectionPt4Terrain.x, 0.0, dGET_COLLISION_INFO().RayIntersectionPt4Terrain.z)
                    reinterpret_cast<CNtlWB_Rectangle<CNtlWorldFieldManager>*>(m_pNtlBrush.GetController()).SetPosS(Pos)

            if dGET_TERRAIN_MODE() == eMEM_JUST:
                dGET_COLLISION_INFO().FlgStopColliding = True
        break
        case ePM_TEXTURE:
            pass  # TODO(snake): port the rest of this
            # 현재 필드 다열로그를 채워야 한다.
        break
        case ePM_ORNAMENT:
            break
        case ePM_UNIT:
            break
        case ePM_REGION:
            break
        case ePM_TRIGGER:
            break

def OnBtnMV(self, x, y) -> None:
    if not m_pNtlWorldFieldManger:
        return

    if dGET_TERRAIN_MODE() == eMEM_JUST and dGET_COLLISION_INFO().FlgStopColliding:
        return

    if m_pNtlWorldFieldManger:
        vPickPos: "RwV3d" = None
        dGET_COLLISION_INFO_UPDATE() = True
        m_pNtlWorldFieldManger.Pick(x, y, vPickPos, dGET_COLLISION_INFO())
        dGET_COLLISION_INFO_UPDATE() = False

    if not m_pNtlBrush:
        return

def OnBtnUP(self, x, y) -> None:
    if not m_pNtlWorldFieldManger:
        return

    if dGET_TERRAIN_MODE() == eMEM_JUST:
        dGET_COLLISION_INFO().FlgStopColliding = False

    if m_pNtlWorldFieldManger:
        vPickPos: "RwV3d" = None
        dGET_COLLISION_INFO_UPDATE() = True
        m_pNtlWorldFieldManger.Pick(x, y, vPickPos, dGET_COLLISION_INFO())
        dGET_COLLISION_INFO_UPDATE() = False

    if not m_pNtlBrush:
        return

def GetActiveWorldType(self) -> "EActiveWorldType":
    if not m_pNtlWorldFieldManger:
        return AW_NONE
    return m_pNtlWorldFieldManger.GetActiveWorldType()

def GetWorldReady(self) -> "RwBool":
    return m_pNtlWorldFieldManger.GetWorldReady()

def OnBrushRender(self) -> None:
    if not m_pNtlWorldFieldManger:
        return

    # #ifdef dNTL_WORLD_TOOL_MODE

    if GetActiveWorldType() == AW_HEGITHFIELD:
        pNtlWorldFieldManger = m_pNtlWorldFieldManger

        if dGET_WORLD_PARAM().SectorGuideLine:
            pNtlWorldFieldManger.RenderSectorGuide()

        if dGET_WORLD_PARAM().FieldGuideLine:
            pNtlWorldFieldManger.RenderFieldGuide()

        if dGET_WORLD_PARAM().SectorGuideLine or dGET_WORLD_PARAM().FieldGuideLine:
            if dGET_CUR_PALETTE() == ePM_TEXTURE:
                pNtlWorldFieldManger.RenderFieldGuidePicked()

        if dGET_CUR_PALETTE() == ePM_TERRAIN or dGET_CUR_PALETTE() == ePM_TEXTURE or dGET_CUR_PALETTE() == ePM_DIFFUSE:
            m_pNtlBrush.Render()
    elif GetActiveWorldType() == AW_RWWORLD:
        pNtlWorldFieldManger = m_pNtlWorldFieldManger

        if dGET_WORLD_PARAM().BlockGuideLine:
            pNtlWorldFieldManger.RenderBlockGuide()

        if dGET_WORLD_PARAM().SectorGuideLine:
            pNtlWorldFieldManger.RenderSectorGuide()

        if dGET_WORLD_PARAM().FieldGuideLine:
            pNtlWorldFieldManger.RenderFieldGuide()

    # #endif

def OnDragonSkyAppearence(self, _FlgDragonAppeared) -> None:
    m_pNtlWorldFieldManger.OnDragonSkyAppearence(_FlgDragonAppeared)

def Update(self, fElapsed) -> "RwBool":
    if m_pNtlWorldFieldManger:
        # #ifndef dNTL_WORLD_TOOL_MODE
        if not GetSceneManager().GetAvailablePos(m_AvatarPos):
            DBO_ASSERT((False), "unavailable avatar pos.")
            return True

        # Camera는 World의 전체크기 밖으로만 나가지 않으면 되므로 AOI 영역을 제외하고 검사하지 않는다.
        Max = RwReal(dGET_WORLD_PARAM().WorldValueMax - 1)
        Min = RwReal(dGET_WORLD_PARAM().WorldValueMin + 1)
        if m_AvatarPos.x > Max or m_AvatarPos.x < Min or m_AvatarPos.z > Max or m_AvatarPos.z < Min:
            DBO_ASSERT((False), "unavailable camera pos.")
            return True
        # #endif

        m_pNtlWorldFieldManger.Update(m_AvatarPos, fElapsed)

        CNtlPLWorldState.Update(m_AvatarPos)

    return True

def RenderWater(self, pNtlWorldSector, pInstancedData, pResEntryHeader) -> None:
    m_pNtlWorldFieldManger.RenderWater(pNtlWorldSector, pInstancedData, pResEntryHeader)

def Render(self) -> "RwBool":
    # #ifdef dNTL_WORLD_TOOL_MODE
    OnBrushRender()
    # #endif
    if m_pNtlWorldFieldManger:
        m_pNtlWorldFieldManger.Render()

    return True

def SetVisiblePlanet(self, bVisible) -> None:
    m_pNtlWorldFieldManger.SetVisiblePlanet(bVisible)

def GetWorld(self) -> "RpWorld":
    # #ifdef dNTL_WORLD_TOOL_MODE
    pRpWorld = None
    # #endif
    if m_pNtlWorldFieldManger:
        # #ifdef dNTL_WORLD_TOOL_MODE
        pRpWorld = m_pNtlWorldFieldManger.GetWorld()
        # #else
        return m_pNtlWorldFieldManger.GetWorld()
        # #endif
    # #ifdef dNTL_WORLD_TOOL_MODE
    return (pRpWorld ? pRpWorld : m_pNtlWorld)
    # #else
    return None
    # #endif

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self, vCenter, vNormal, vTangent, fWidth, fHeight, fDepth):
    m_vCenter = vCenter
    m_vNormal = vNormal

    vCrossNT: "RwV3d" = None
    fDist: "RwReal" = None

    RwV3dCrossProduct(vCrossNT, vNormal, vTangent)

    # Left / Right
    fDist = RwV3dDotProduct(vCenter, vTangent)
    m_planeLeft.normal = vTangent
    m_planeLeft.distance = fWidth * 0.5 - fDist
    #m_planeRight.normal		= -vTangent;
    RwV3dNegate(m_planeRight.normal, vTangent)
    m_planeRight.distance = fWidth * 0.5 + fDist

    # Top / Bottom
    fDist = RwV3dDotProduct(vCenter, vCrossNT)
    m_planeBottom.normal = vCrossNT
    m_planeBottom.distance = fHeight * 0.5 - fDist
    #m_planeTop.normal		= -vCrossNT;
    RwV3dNegate(m_planeTop.normal, vCrossNT)
    m_planeTop.distance = fHeight * 0.5 + fDist

    # Front / Back
    fDist = RwV3dDotProduct(vCenter, vNormal)
    m_planeBack.normal = vNormal
    m_planeBack.distance = fDepth - fDist
    #m_planeFront.normal		= -vNormal;
    RwV3dNegate(m_planeFront.normal, vNormal)
    m_planeFront.distance = fDepth + fDist

    m_iDecalVertexCount = 0
    m_iDecalTriangleCount = 0

    fOneW = 1.0 / fWidth
    fOneH = 1.0 / fHeight
    for i in range(0, m_iDecalVertexCount):
        v = m_vertexArray[i] - m_vCenter
        m_texcoordArray[i].x = RwV3dDotProduct(v, vTangent) * fOneW + 0.5
        m_texcoordArray[i].y = RwV3dDotProduct(v, vCrossNT) * fOneH + 0.5

def __del__(self):
    pass  # TODO(snake): port the rest of this

def AddPolygon(self, iVertCount, vVertex, vNormal) -> "RwBool":
    iCount = m_iDecalVertexCount
    if iCount + iVertCount >= dDECAL_VERTICES_MAX:
        return False

    triangle = m_triangleArray + m_iDecalTriangleCount
    m_iDecalTriangleCount += iVertCount - 2
    for i in range(2, iVertCount):
        triangle.vertIndex[0] = (iCount)
        triangle.vertIndex[1] = (iCount + i - 1)
        triangle.vertIndex[2] = (iCount + i)
        triangle += 1

    f = 1.0 / (1.0 - dDECAL_EPSILON)
    for i in range(0, iVertCount):
        m_vertexArray[iCount] = vVertex[i]

        fAlpha = (RwV3dDotProduct(m_vNormal, vNormal[i]) / RwV3dLength(vNormal[i]) - dDECAL_EPSILON) * f

        m_colorArray[iCount].red = 1.0
        m_colorArray[iCount].green = 1.0
        m_colorArray[iCount].blue = 1.0
        m_colorArray[iCount].alpha = (fAlpha > 0.0 ? fAlpha : 0.0)

        iCount += 1

    m_iDecalVertexCount = iCount

    return True

def ClipMesh(self, iTriCount, vVertex, vNormal) -> None:
    vNewVertex = [None] * 9  # was RwV3d[9]
    vNewNormal = [None] * 9  # was RwV3d[9]

    for i in range(0, iTriCount):
        i1 = 3 * i
        i2 = i1 + 1
        i3 = i2 + 1

        vCross: "RwV3d" = None
        RwV3dCrossProduct(vCross, &(vVertex[i2] - vVertex[i1]), &(vVertex[i3] - vVertex[i1]))
        if RwV3dDotProduct(m_vNormal, vCross) > dDECAL_EPSILON * RwV3dLength(vCross):
            vNewVertex[0] = vVertex[i1]
            vNewVertex[1] = vVertex[i2]
            vNewVertex[2] = vVertex[i3]

            vNewNormal[0] = vNormal[i1]
            vNewNormal[1] = vNormal[i2]
            vNewNormal[2] = vNormal[i3]

            iCount = ClipPolygon(3, vNewVertex, vNewNormal, vNewVertex, vNewNormal)
            if (iCount != 0) and (not AddPolygon(iCount, vNewVertex, vNewNormal)):
                break

def ClipMesh(self, iTriCount, vImVertex) -> None:
    vNewVertex = [None] * 9  # was RwV3d[9]
    vNewNormal = [None] * 9  # was RwV3d[9]

    for i in range(0, iTriCount):
        i1 = 3 * i
        i2 = i1 + 1
        i3 = i2 + 1

        vCross: "RwV3d" = None
        RwV3dCrossProduct(vCross, &(vImVertex[i2].objVertex - vImVertex[i1].objVertex), &(vImVertex[i3].objVertex - vImVertex[i1].objVertex))
        if RwV3dDotProduct(m_vNormal, vCross) > dDECAL_EPSILON * RwV3dLength(vCross):
            vNewVertex[0] = vImVertex[i1].objVertex
            vNewVertex[1] = vImVertex[i2].objVertex
            vNewVertex[2] = vImVertex[i3].objVertex

            vNewNormal[0] = vImVertex[i1].objNormal
            vNewNormal[1] = vImVertex[i2].objNormal
            vNewNormal[2] = vImVertex[i3].objNormal

            iCount = ClipPolygon(3, vNewVertex, vNewNormal, vNewVertex, vNewNormal)
            if (iCount != 0) and (not AddPolygon(iCount, vNewVertex, vNewNormal)):
                break

def ClipPolygon(self, iVertCount, vVertex, vNormal, vNewVertex, vNewNormal) -> "RwInt32":
    vTempVertex = [None] * 9  # was RwV3d[9]
    vTempNormal = [None] * 9  # was RwV3d[9]

    iCount = ClipPolygonAgainstPlane(m_planeLeft, iVertCount, vVertex, vNormal, vTempVertex, vTempNormal)
    if iCount != 0:
        iCount = ClipPolygonAgainstPlane(m_planeRight, iCount, vTempVertex, vTempNormal, vNewVertex, vNewNormal)
        if iCount != 0:
            iCount = ClipPolygonAgainstPlane(m_planeBottom, iCount, vNewVertex, vNewNormal, vTempVertex, vTempNormal)
            if iCount != 0:
                iCount = ClipPolygonAgainstPlane(m_planeTop, iCount, vTempVertex, vTempNormal, vNewVertex, vNewNormal)
                if iCount != 0:
                    iCount = ClipPolygonAgainstPlane(m_planeBack, iCount, vNewVertex, vNewNormal, vTempVertex, vTempNormal)
                    if iCount != 0:
                        iCount = ClipPolygonAgainstPlane(m_planeFront, iCount, vTempVertex, vTempNormal, vNewVertex, vNewNormal)

    return iCount

def ClipPolygonAgainstPlane(self, plane, vVertCount, vVertex, vNormal, vNewVertex, vNewNormal) -> "RwInt32":
    bNegative = [None] * 10  # was RwBool[10]

    iNegativeCount = 0
    for i in range(0, vVertCount):
        if (bNegative[i] = ((RwV3dDotProduct(plane.normal, vVertex[i]) + plane.distance) < 0.0)):
            iNegativeCount += 1

    if iNegativeCount == vVertCount:
        return 0

    iCount = 0
    for i in range(0, vVertCount):
        iIndex = (i != 0) ? i - 1 : vVertCount - 1

        if bNegative[i]:
            if not bNegative[iIndex]:
                fT = (RwV3dDotProduct(plane.normal, vVertex[iIndex]) + plane.distance)
                / (plane.normal.x * (vVertex[iIndex].x - vVertex[i].x) + plane.normal.y * (vVertex[iIndex].y - vVertex[i].y) + plane.normal.z * (vVertex[iIndex].z - vVertex[i].z))

                vNewVertex[iCount] = vVertex[iIndex] * (1.0 - fT) + vVertex[i] * fT
                vNewNormal[iCount] = vNormal[iIndex] * (1.0 - fT) + vNormal[i] * fT

                iCount += 1
        else:
            if bNegative[iIndex]:
                fT = (RwV3dDotProduct(plane.normal, vVertex[i]) + plane.distance)
                / (plane.normal.x * (vVertex[i].x - vVertex[iIndex].x) + plane.normal.y * (vVertex[i].y - vVertex[iIndex].y) + plane.normal.z * (vVertex[i].z - vVertex[iIndex].z))

                vNewVertex[iCount] = vVertex[i] * (1.0 - fT) + vVertex[iIndex] * fT
                vNewNormal[iCount] = vNormal[i] * (1.0 - fT) + vNormal[iIndex] * fT

                iCount += 1

            vNewVertex[iCount] = vVertex[i]
            vNewNormal[iCount] = vNormal[i]
            iCount += 1

    return iCount
