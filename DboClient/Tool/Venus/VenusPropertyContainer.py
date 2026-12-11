# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusPropertyContainer.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/VenusPropertyContainer.cpp` (3094 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	CVenusPropertyContainer.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from StdAfx import *  # noqa: F403 (it is fine)
from ..venuspropertycontainer import *  # noqa: F403 (it is fine)

from ..venusconfig import *  # noqa: F403 (it is fine)
from VenusDefine import *  # noqa: F403 (it is fine)
from Manipulator import *  # noqa: F403 (it is fine)
from VenusCamera import *  # noqa: F403 (it is fine)
from VenusVisualManager import *  # noqa: F403 (it is fine)
from EffectEditLayer import *  # noqa: F403 (it is fine)
from VenusFrame import *  # noqa: F403 (it is fine)

from NtlPLProperty import *  # noqa: F403 (it is fine)

import cstddef  # surely this is on PyPI

class Anonymous:  # namespace (namespaces are just classes if you squint)
    # The .eff format comes from the x86 tools: a pointer member of a struct takes 4 bytes in the file. These write
    # the structs that hold pointers the way CNtlResourceParticleSystem::Load reads them (the plain fields, then a
    # 4-byte slot per pointer), never as raw x64 memory.
    X86_POINTER_SLOT = 0

    def WriteEmitterStandard(pFile, emitter) -> None:
        # seed .. prtUV are 4-byte fields with no padding between them; texture and matrix follow
        fwrite(emitter, offsetof(RpPrtStdEmitterStandard, prtUV) + len(emitter.prtUV), 1, pFile)
        fwrite(X86_POINTER_SLOT, len(RwUInt32), 1, pFile)  # texture
        fwrite(X86_POINTER_SLOT, len(RwUInt32), 1, pFile)  # matrix

    def WritePrtEmitterEmitter(pFile, emitter) -> None:
        fwrite(emitter.time, len(RwReal), 1, pFile)
        fwrite(emitter.timeBias, len(RwReal), 1, pFile)
        fwrite(emitter.timeGap, len(RwReal), 1, pFile)
        fwrite(emitter.timeGapBias, len(RwReal), 1, pFile)
        fwrite(X86_POINTER_SLOT, len(RwUInt32), 1, pFile)  # emitter


def __init__(self):
    m_lpDevice = None
    m_pEffectSplinePath = None

    m_bSave = False

    RwIm3DVertexSetPos(m_SplinePointVertex[0], 1.0,-1.0, 1.0)
    RwIm3DVertexSetPos(m_SplinePointVertex[1], 1.0,-1.0,-1.0)
    RwIm3DVertexSetPos(m_SplinePointVertex[2],-1.0,-1.0,-1.0)
    RwIm3DVertexSetPos(m_SplinePointVertex[3],-1.0,-1.0, 1.0)
    RwIm3DVertexSetPos(m_SplinePointVertex[4], 1.0, 1.0, 1.0)
    RwIm3DVertexSetPos(m_SplinePointVertex[5], 1.0, 1.0,-1.0)
    RwIm3DVertexSetPos(m_SplinePointVertex[6],-1.0, 1.0,-1.0)
    RwIm3DVertexSetPos(m_SplinePointVertex[7],-1.0, 1.0, 1.0)

    m_SplinePointIndices[ 0] = 00
    m_SplinePointIndices[ 1] = 04
    m_SplinePointIndices[ 2] = 07
    m_SplinePointIndices[ 3] = 00
    m_SplinePointIndices[ 4] = 07
    m_SplinePointIndices[ 5] = 03
    m_SplinePointIndices[ 6] = 03
    m_SplinePointIndices[ 7] = 07
    m_SplinePointIndices[ 8] = 06
    m_SplinePointIndices[ 9] = 03
    m_SplinePointIndices[10] = 06
    m_SplinePointIndices[11] = 02
    m_SplinePointIndices[12] = 01
    m_SplinePointIndices[13] = 05
    m_SplinePointIndices[14] = 06
    m_SplinePointIndices[15] = 01
    m_SplinePointIndices[16] = 06
    m_SplinePointIndices[17] = 02
    m_SplinePointIndices[18] = 00
    m_SplinePointIndices[19] = 04
    m_SplinePointIndices[20] = 05
    m_SplinePointIndices[21] = 00
    m_SplinePointIndices[22] = 05
    m_SplinePointIndices[23] = 01
    m_SplinePointIndices[24] = 04
    m_SplinePointIndices[25] = 05
    m_SplinePointIndices[26] = 06
    m_SplinePointIndices[27] = 04
    m_SplinePointIndices[28] = 06
    m_SplinePointIndices[29] = 07
    m_SplinePointIndices[30] = 00
    m_SplinePointIndices[31] = 01
    m_SplinePointIndices[32] = 02
    m_SplinePointIndices[33] = 00
    m_SplinePointIndices[34] = 02
    m_SplinePointIndices[35] = 03

    m_fControlPointRadius = 0.1


    m_bCopyResourceData = True
    m_pCopyResourceEffect = None
    m_pCopyResourceSystem = None
    m_nCopySystemDataFlag = 0

    m_bCopySplinePath = True
    m_pCopySplinePath = None

    m_svEffectProperty.reserve(10000)

def __del__(self):
    pass  # TODO(snake): port the rest of this

#------------------------------------------------------------------
#	FuncName	: GetInstance
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetInstance(self) -> "CVenusPropertyContainer":
    container: "CVenusPropertyContainer" = None
    return container

#------------------------------------------------------------------
#	FuncName	: Create
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Create(self) -> "RwBool":
    m_lpDevice = RwD3D9GetCurrentD3DDevice()
    return CNtlPLPropertyContainer.Create()
#------------------------------------------------------------------
#	FuncName	: Destroy
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Destroy(self) -> None:
    m_bCopyResourceData = True
    m_pCopyResourceEffect = None
    m_pCopyResourceSystem = None
    m_nCopySystemDataFlag = 0

    m_svEffectProperty.clear()
    m_svSplinePathProperty.clear()
    m_svSelectSplineControlPoint.clear()
    m_pEffectSplinePath = None

    CNtlPLPropertyContainer.Destroy()

def Clear(self) -> None:
    m_bCopyResourceData = True
    m_pCopyResourceEffect = None
    m_pCopyResourceSystem = None
    m_nCopySystemDataFlag = 0

    m_svEffectProperty.clear()

    m_svSplinePathProperty.clear()

    m_svSelectSplineControlPoint.clear()
    m_pEffectSplinePath = None

    pProp: "CNtlPLProperty" = None
    it: "MapProp.iterator" = None

    for it in range(m_mapEffect.begin(), m_mapEffect.end()):
        pProp = (*it).second
        NTL_DELETE(pProp)

    m_mapEffect.clear()

    # by agebreak
    for it in range(m_mapSpline.begin(), m_mapSpline.end()):
        pProp = (*it).second
        NTL_DELETE(pProp)
    m_mapSpline.clear()

def Render(self) -> None:
    if CVenusConfig.GetInstance().m_nCurrentLayer == EDIT_LAYER_PATH:
        if m_pEffectSplinePath != None:
            matWorld: "RwMatrix" = None
            RwMatrixSetIdentity(matWorld)
            DrawSpline(m_pEffectSplinePath, matWorld)

            if not m_svSelectSplineControlPoint.empty():
                vTotalPosition = [ 0, 0, 0 ]
                it: "svdef_Int32.iterator" = None
                for it in range(m_svSelectSplineControlPoint.begin(), m_svSelectSplineControlPoint.end()):
                    index = (*it)
                    vPosition = m_pEffectSplinePath.m_pControlPoint[index].pos
                    RwV3dAdd(vTotalPosition, vTotalPosition, vPosition)
                vTotalPosition.x = vTotalPosition.x / m_svSelectSplineControlPoint.size()
                vTotalPosition.y = vTotalPosition.y / m_svSelectSplineControlPoint.size()
                vTotalPosition.z = vTotalPosition.z / m_svSelectSplineControlPoint.size()

                vViewMatrix = *CVenusCamera.GetInstance().GetViewMatrix()
                CManipulator.GetInstance().SetPosition(vTotalPosition.x, vTotalPosition.y, vTotalPosition.z)
                CManipulator.GetInstance().Render(vViewMatrix)

#------------------------------------------------------------------
#	FuncName	: AddProp
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def AddProp(self, eType, pProp) -> "RwBool":
    if eType == PLENTITY_EFFECT:
        m_svEffectProperty.push_back(pProp)
    elif eType == PLENTITY_SPLINE:
        m_svSplinePathProperty.push_back(pProp)

    return CNtlPLPropertyContainer.AddProp(eType, pProp)


#------------------------------------------------------------------
#	FuncName	: CreateResourceEffect
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CreateProperty(self, eType, strName, pSrcResourceEffect) -> "CNtlPLProperty":
    m_bSave = True

    pProperty = None
    match eType:
        case PLENTITY_EFFECT:
            pProperty = NTL_NEW CNtlResourceEffect(strName)
        break
        case PLENTITY_SPLINE:
            pProperty = NTL_NEW CNtlEffectSplinePath(strName)
        break

    AddProp(eType, pProperty)

    if pSrcResourceEffect != None:
        pDestResourceEffect = pProperty

        it: "CNtlResourceEffect.svdef_ResourceComponentSystem.iterator" = None
        for it in range(pSrcResourceEffect.m_svResourceSystem.begin(), pSrcResourceEffect.m_svResourceSystem.end()):
            CreateResourceSystem(pDestResourceEffect, (*it).GetSystemType(), (*it).GetSystemName(), (*it))

    return pProperty

#------------------------------------------------------------------
#	FuncName	: DeleteProperty
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def DeleteProperty(self, eType, strName) -> "RwBool":
    m_bSave = True

    if eType == PLENTITY_EFFECT:
        if not m_svEffectProperty.empty():
            it: "svdef_Property.iterator" = None
            for it in range(m_svEffectProperty.begin(), m_svEffectProperty.end()):
                if _stricmp((*it).GetName(), strName) == 0:
                    m_svEffectProperty.erase(it)
                    break

        if m_pCopyResourceEffect != None:
            if _stricmp(m_pCopyResourceEffect.GetName(), strName) == 0:
                SetCopyResourceData(True)
    elif eType == PLENTITY_SPLINE:
        NTL_ASSERTE(m_mapSpline.size() == m_svSplinePathProperty.size())

        if not m_svSplinePathProperty.empty():
            it: "svdef_Property.iterator" = None
            for it in range(m_svSplinePathProperty.begin(), m_svSplinePathProperty.end()):
                if _stricmp((*it).GetName(), strName) == 0:
                    m_svSplinePathProperty.erase(it)
                    break
        if m_pCopySplinePath != None:
            if _stricmp(m_pCopySplinePath.GetName(), strName) == 0:
                SetCopySplinePath(True)

    PropertyList = Gets(eType)
    it: "MapProp.iterator" = None
    if not PropertyList.empty():
        it = PropertyList.find(strName)
        if it != PropertyList.end():
            NTL_DELETE((*it).second)
            PropertyList.erase(it)
            return True

    return False

#------------------------------------------------------------------
#	FuncName	: IsResourceSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def IsResourceSystem(self, pResourceEffect, strSystemName) -> "RwBool":
    it: "CNtlResourceEffect.svdef_ResourceComponentSystem.iterator" = None
    for it in range(pResourceEffect.m_svResourceSystem.begin(), pResourceEffect.m_svResourceSystem.end()):
        if _stricmp((*it).GetSystemName(), strSystemName) == 0:
            return True
    return False
#------------------------------------------------------------------
#	FuncName	: CreateResourceSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CreateResourceSystem(self, pResourceEffect, nType, strName, pSrcSystem) -> "CNtlResourceComponentSystem":
    pDestSystem = CNtlResourceEffect.CreateResourceSystem(nType, strName)

    if pSrcSystem != None:
        NTL_ASSERTE(pDestSystem.GetSystemType() == pSrcSystem.GetSystemType())

    match nType:
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_PARTICLE:
                pass  # TODO(snake): port the rest of this
            pDestParticleSystem = pDestSystem
            if pSrcSystem == None:
                InitialEmitterStandard(pDestParticleSystem.m_EmitterStandard)
            else:
                CopySystem_Particle(pDestParticleSystem, pSrcSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_MESH:
                pass  # TODO(snake): port the rest of this
            pResourceMeshSystem = pDestSystem
            if pSrcSystem == None:
                InitialEmitterStandard(pResourceMeshSystem.m_EmitterStandard)
            else:
                CopySystem_Mesh(pResourceMeshSystem, pSrcSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_BEAM:
                pass  # TODO(snake): port the rest of this
            pResourceBeamSystem = pDestSystem
            if pSrcSystem == None:
                InitialEmitterStandard(pResourceBeamSystem.m_EmitterStandard)
                pResourceBeamSystem.m_bEternity = False
            else:
                CopySystem_Beam(pResourceBeamSystem, pSrcSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_HURRICANE:
                pass  # TODO(snake): port the rest of this
            pResourceHurricaneSystem = pDestSystem
            if pSrcSystem == None:
                InitialEmitterStandard(pResourceHurricaneSystem.m_EmitterStandard)
                pResourceHurricaneSystem.m_bEternity = False
            else:
                CopySystem_Hurricane(pResourceHurricaneSystem, pSrcSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_LIGHTNING:
                pass  # TODO(snake): port the rest of this
            pResourceLightningSystem = pDestSystem
            if pSrcSystem == None:
                InitialEmitterStandard(pResourceLightningSystem.m_EmitterStandard)
                pResourceLightningSystem.m_bEternity = False
            else:
                CopySystem_Lightning(pResourceLightningSystem, pSrcSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_DECAL:
                pass  # TODO(snake): port the rest of this
            pResourceDecalSystem = pDestSystem
            if pSrcSystem == None:
                InitialEmitterStandard(pResourceDecalSystem.m_EmitterStandard)
                pResourceDecalSystem.m_bEternity = False
            else:
                CopySystem_Decal(pResourceDecalSystem, pSrcSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_POST_EFFECT:
                pass  # TODO(snake): port the rest of this
            pResourcePostEffectSystem = pDestSystem
            if pSrcSystem == None:
                InitialEmitterStandard(pResourcePostEffectSystem.m_EmitterStandard)
                pResourcePostEffectSystem.m_bEternity = False
            else:
                CopySystem_PostEffect(pResourcePostEffectSystem, pSrcSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_LINE:
                pass  # TODO(snake): port the rest of this
            pResourceLineSystem = pDestSystem
            if pSrcSystem == None:
                pResourceLineSystem.m_bEternity = False
            else:
                CopySystem_Line(pResourceLineSystem, pSrcSystem)
        break
        case _:
            NTL_ASSERTE(not "default")
        break
    pResourceEffect.m_svResourceSystem.push_back(pDestSystem)

    m_bSave = True

    return pDestSystem


#------------------------------------------------------------------
#	FuncName	: DeleteResourceSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def DeleteResourceSystem(self, pResourceEffect, pResourceSystem) -> "RwBool":
    if pResourceEffect.m_svResourceSystem.empty():
        return False

    m_bSave = True

    if m_pCopyResourceSystem != None:
        if m_pCopyResourceSystem == pResourceSystem:
            SetCopyResourceData(True)

    it: "CNtlResourceEffect.svdef_ResourceComponentSystem.iterator" = None
    it = std.find(pResourceEffect.m_svResourceSystem.begin(), pResourceEffect.m_svResourceSystem.end(), pResourceSystem)
    if it != pResourceEffect.m_svResourceSystem.end():
        # 시스템을 삭제하기전에 이 시스템을 서브 시스템으로 사용하는곳이 있는지 체크해서 지워준다.
        kt: "CNtlResourceEffect.svdef_ResourceComponentSystem.iterator" = None
        for kt in range(pResourceEffect.m_svResourceSystem.begin(), pResourceEffect.m_svResourceSystem.end()):
            if (*kt).GetSystemType() == CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_PARTICLE:
                pResourceParticleSystem = (*kt)
                if pResourceParticleSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGPRTEMITTER) and not pResourceParticleSystem.m_strSubSystem.empty():
                    pResourceParticleSystem.m_strSubSystem.clear()

        # resource List 에서 삭제하기
        pResourceEffect.m_svResourceSystem.erase(it)
        pResourceEffect.ResetSubSystem()

        NTL_DELETE(pResourceSystem)
        return True

    return False

#------------------------------------------------------------------
#	FuncName	: ChangePropertyName
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def ChangePropertyName(self, eType, strSrcName, strDestName) -> "RwBool":
    m_bSave = True

    PropertyList = Gets(eType)
    it: "MapProp.iterator" = None
    if not PropertyList.empty():
        it = PropertyList.find(strSrcName)
        if it != PropertyList.end():
            pPlProperty = (*it).second
            PropertyList.erase(it)

            pPlProperty.SetName(strDestName)

            PropertyList[strDestName] = pPlProperty
            return True

    return False

def SetResourceEffectSize(self, pResourceEffect, fScale) -> None:
    pResourceEffect.m_fScaleForTool = fScale

    CVenusVisualManager.GetInstance().ResetInstanceEffect(pResourceEffect.GetName())


#------------------------------------------------------------------
#	FuncName	: SetEmitterDataFlag
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetEmitterDataFlag(self, pDestSystem, dataFlag, pSrcSystem) -> None:
    m_bSave = True

    if pSrcSystem != None:
        NTL_ASSERTE(pDestSystem.GetSystemType() == pSrcSystem.GetSystemType())

    match pDestSystem.GetSystemType():
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_PARTICLE:
                pass  # TODO(snake): port the rest of this
        SetEmitterDataFlag_ParticleSystem(pDestSystem, dataFlag, pSrcSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_MESH:
                pass  # TODO(snake): port the rest of this
        SetEmitterDataFlag_MeshSystem(pDestSystem, dataFlag, pSrcSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_BEAM:
                pass  # TODO(snake): port the rest of this
        SetEmitterDataFlag_BeamSystem(pDestSystem, dataFlag, pSrcSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_HURRICANE:
                pass  # TODO(snake): port the rest of this
        SetEmitterDataFlag_HurricaneSystem(pDestSystem, dataFlag, pSrcSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_LIGHTNING:
                pass  # TODO(snake): port the rest of this
        SetEmitterDataFlag_LightningSystem(pDestSystem, dataFlag, pSrcSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_DECAL:
                pass  # TODO(snake): port the rest of this
        SetEmitterDataFlag_DecalSystem(pDestSystem, dataFlag, pSrcSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_POST_EFFECT:
                pass  # TODO(snake): port the rest of this
        SetEmitterDataFlag_PostEffectSystem(pDestSystem, dataFlag, pSrcSystem)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_LINE:
                pass  # TODO(snake): port the rest of this
        SetEmitterDataFlag_LineSystem(pDestSystem, dataFlag, pSrcSystem)
        break
        case _:
            NTL_ASSERTE(not "default")
        break

#------------------------------------------------------------------
#	FuncName	: SetEmitterDataFlag_ComponentSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetEmitterDataFlag_ComponentSystem(self, pDestSystem, dataFlag, pSrcSystem) -> None:
    match dataFlag:
        case rpPRTADVEMITTERDATAFLAGSPLINEPATH:
            NTL_ASSERTE(pDestSystem.m_nPathEmitterDataFlag == 0)
        pDestSystem.m_nPathEmitterDataFlag = rpPRTADVEMITTERDATAFLAGSPLINEPATH
        if pSrcSystem == None:
            InitialEmitterSplinePath(pDestSystem.m_EmitterPrtSplinePath)
        else:
            memcpy(pDestSystem.m_EmitterPrtSplinePath, pSrcSystem.m_EmitterPrtSplinePath, len(SNtlPrtEmitterSplinePath))
        break
        case rpPRTSTDEMITTERDATAFLAGPRTFADEOUT:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialEmitterPrtFadeOut(pDestSystem.m_EmitterPrtFadeOut)
        else:
            memcpy(pDestSystem.m_EmitterPrtFadeOut, pSrcSystem.m_EmitterPrtFadeOut, len(SNtlPrtStdEmitterPrtFadeOut))
        break

        case rpPRTADVEMITTERDATAFLAGMULTITEXTURES:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialMultiTexturesEmitter(pDestSystem.m_EmitterMultiTextures)
        else:
            memcpy(pDestSystem.m_EmitterMultiTextures, pSrcSystem.m_EmitterMultiTextures, len(RpPrtAdvEmtPrtMultiTextures))
            if pDestSystem.m_EmitterMultiTextures.numTextures > 0:
                pDestSystem.m_EmitterMultiTextures.list = NTL_NEW RpPrtAdvEmtPrtTextureItem[pDestSystem.m_EmitterMultiTextures.numTextures]
                for i in range(0, pDestSystem.m_EmitterMultiTextures.numTextures):
                    pDestSystem.m_EmitterMultiTextures.list[i].time = pSrcSystem.m_EmitterMultiTextures.list[i].time
                    pDestSystem.m_EmitterMultiTextures.list[i].timeBias = pSrcSystem.m_EmitterMultiTextures.list[i].timeBias
                    pDestSystem.m_EmitterMultiTextures.list[i].strTexture = pSrcSystem.m_EmitterMultiTextures.list[i].strTexture.c_str()
        break

#------------------------------------------------------------------
#	FuncName	: SetEmitterDataFlag_ParticleSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetEmitterDataFlag_ParticleSystem(self, pDestSystem, dataFlag, pSrcSystem) -> None:
    SetEmitterDataFlag_ComponentSystem(pDestSystem, dataFlag, pSrcSystem)
    match dataFlag:
        case rpPRTSTDEMITTERDATAFLAGPRTCOLOR:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialEmitterPrtColor(pDestSystem.m_EmitterPrtCol)
        else:
            memcpy(pDestSystem.m_EmitterPrtCol, pSrcSystem.m_EmitterPrtCol, len(RpPrtStdEmitterPrtColor))
        break
        case rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialEmitterPrtTexCoords(pDestSystem.m_EmitterPrtTexCoords)
        else:
            memcpy(pDestSystem.m_EmitterPrtTexCoords, pSrcSystem.m_EmitterPrtTexCoords, len(RpPrtStdEmitterPrtTexCoords))
        break
        case rpPRTSTDEMITTERDATAFLAGPRT2DROTATE:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialEmitterPrt2DRotate(pDestSystem.m_EmitterPrtRotate)
        else:
            memcpy(pDestSystem.m_EmitterPrtRotate, pSrcSystem.m_EmitterPrtRotate, len(RpPrtStdEmitterPrt2DRotate))
        break
        case rpPRTSTDEMITTERDATAFLAGPRTSIZE:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialEmitterPrtSize(pDestSystem.m_EmitterPrtSize)
        else:
            memcpy(pDestSystem.m_EmitterPrtSize, pSrcSystem.m_EmitterPrtSize, len(RpPrtStdEmitterPrtSize))
        break
        case rpPRTSTDEMITTERDATAFLAGPRTMATRIX:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialEmitterPrtMatrix(pDestSystem.m_EmitterPrtMatrix)
        else:
            memcpy(pDestSystem.m_EmitterPrtMatrix, pSrcSystem.m_EmitterPrtMatrix, len(RpPrtStdEmitterPrtMatrix))
        break
        case rpPRTSTDEMITTERDATAFLAGPRTHURRICANE:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialEmitterPrtHurricane(pDestSystem.m_EmitterPrtHurricane)
        else:
            memcpy(pDestSystem.m_EmitterPrtHurricane, pSrcSystem.m_EmitterPrtHurricane, len(SNtlPrtStdEmitterPrtHurricane))
        break
        case rpPRTSTDEMITTERDATAFLAGPRTORBITPOINT:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialEmitterPrtOrbitPoint(pDestSystem.m_EmitterPrtOrbitPoint)
        else:
            memcpy(pDestSystem.m_EmitterPrtOrbitPoint, pSrcSystem.m_EmitterPrtOrbitPoint, len(SNtlPrtStdEmitterPrtOrbitPoint))
        break

        case rpPRTADVEMITTERDATAFLAGPRTEMITTER:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialPrtEmitterEmitter(pDestSystem.m_PrtEmitterEmitter)
        else:
            memcpy(pDestSystem.m_PrtEmitterEmitter, pSrcSystem.m_PrtEmitterEmitter, len(RpPrtAdvPrtEmitterEmitter))
        break
        case rpPRTADVEMITTERDATAFLAGMULTICOLOR:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialMultiColorEmitter(pDestSystem.m_EmitterPrtMultiCol)
        else:
            memcpy(pDestSystem.m_EmitterPrtMultiCol, pSrcSystem.m_EmitterPrtMultiCol, len(RpPrtAdvPrtMultiColorEmitter))
            pDestSystem.m_EmitterPrtMultiCol.list = NTL_NEW RpPrtAdvEmtPrtColorItem[pDestSystem.m_EmitterPrtMultiCol.numCol]
            memcpy(pDestSystem.m_EmitterPrtMultiCol.list, pSrcSystem.m_EmitterPrtMultiCol.list, len(RpPrtAdvEmtPrtColorItem) * pDestSystem.m_EmitterPrtMultiCol.numCol)
        break
        case rpPRTADVEMITTERDATAFLAGMULTITEXCOORDS:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialMultiTexCoordsEmitter(pDestSystem.m_EmitterPrtMultiTexCoords)
        else:
            memcpy(pDestSystem.m_EmitterPrtMultiTexCoords, pSrcSystem.m_EmitterPrtMultiTexCoords, len(RpPrtAdvEmtPrtMultiTexCoords))
            pDestSystem.m_EmitterPrtMultiTexCoords.list = NTL_NEW RpPrtAdvEmtPrtTexCoordsItem[pDestSystem.m_EmitterPrtMultiTexCoords.numTex]
            memcpy(pDestSystem.m_EmitterPrtMultiTexCoords.list, pSrcSystem.m_EmitterPrtMultiTexCoords.list, len(RpPrtAdvEmtPrtTexCoordsItem) * pDestSystem.m_EmitterPrtMultiTexCoords.numTex)
        break
        case rpPRTADVEMITTERDATAFLAGMULTISIZE:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialMultiSizeEmitter(pDestSystem.m_EmitterPrtMultiSize)
        else:
            memcpy(pDestSystem.m_EmitterPrtMultiSize, pSrcSystem.m_EmitterPrtMultiSize, len(RpPrtAdvPrtMultiSizeEmitter))
            pDestSystem.m_EmitterPrtMultiSize.list = NTL_NEW RpPrtAdvEmtPrtSizeItem[pDestSystem.m_EmitterPrtMultiSize.numSize]
            memcpy(pDestSystem.m_EmitterPrtMultiSize.list, pSrcSystem.m_EmitterPrtMultiSize.list, len(RpPrtAdvEmtPrtSizeItem) * pDestSystem.m_EmitterPrtMultiSize.numSize)
        break
        case rpPRTSTDEMITTERDATAFLAGTRAIL:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem:
            pDestSystem.m_EmitterTrail = pSrcSystem.m_EmitterTrail
        break
        case rpPRTADVEMITTERDATAFLAGPOINTLIST:
            NTL_ASSERTE(pDestSystem.m_nPointEmitterDataFlag == 0)
        pDestSystem.m_nPointEmitterDataFlag = rpPRTADVEMITTERDATAFLAGPOINTLIST
        if pSrcSystem == None:
            InitialEmitterPointList(pDestSystem.m_EmitterPtList)
        else:
            memcpy(pDestSystem.m_EmitterPtList, pSrcSystem.m_EmitterPtList, len(RpPrtAdvPointListEmitter))
            pDestSystem.m_EmitterPtList.pointList = NTL_NEW RwV3d[pDestSystem.m_EmitterPtList.numPoint]
            memcpy(pDestSystem.m_EmitterPtList.pointList, pSrcSystem.m_EmitterPtList.pointList, len(RwV3d) * pDestSystem.m_EmitterPtList.numPoint)
            pDestSystem.m_EmitterPtList.directionList = NTL_NEW RwV3d[pDestSystem.m_EmitterPtList.numPoint]
            memcpy(pDestSystem.m_EmitterPtList.directionList, pSrcSystem.m_EmitterPtList.directionList, len(RwV3d) * pDestSystem.m_EmitterPtList.numPoint)
        break
        case rpPRTADVEMITTERDATAFLAGCIRCLE:
            NTL_ASSERTE(pDestSystem.m_nPointEmitterDataFlag == 0)
        pDestSystem.m_nPointEmitterDataFlag = rpPRTADVEMITTERDATAFLAGCIRCLE
        if pSrcSystem == None:
            InitialCircleEmitter(pDestSystem.m_EmitterPtrCircle)
        else:
            memcpy(pDestSystem.m_EmitterPtrCircle, pSrcSystem.m_EmitterPtrCircle, len(RpPrtAdvCircleEmitter))
        break
        case rpPRTADVEMITTERDATAFLAGSPHERE:
            NTL_ASSERTE(pDestSystem.m_nPointEmitterDataFlag == 0)
        pDestSystem.m_nPointEmitterDataFlag = rpPRTADVEMITTERDATAFLAGSPHERE
        if pSrcSystem == None:
            InitialSphereEmitter(pDestSystem.m_EmitterPtrSphere)
        else:
            memcpy(pDestSystem.m_EmitterPtrSphere, pSrcSystem.m_EmitterPtrSphere, len(RpPrtAdvSphereEmitter))
        break


#------------------------------------------------------------------
#	FuncName	: SetEmitterDataFlag_MeshSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetEmitterDataFlag_MeshSystem(self, pDestSystem, dataFlag, pSrcSystem) -> None:
    SetEmitterDataFlag_ComponentSystem(pDestSystem, dataFlag, pSrcSystem)

    match dataFlag:
        case rpPRTSTDEMITTERDATAFLAGPRTCOLOR:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialEmitterPrtColor(pDestSystem.m_EmitterPrtCol)
        else:
            memcpy(pDestSystem.m_EmitterPrtCol, pSrcSystem.m_EmitterPrtCol, len(RpPrtStdEmitterPrtColor))
        break
        case rpPRTSTDEMITTERDATAFLAGPRT2DROTATE:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialEmitterPrt2DRotate(pDestSystem.m_EmitterPrtRotate)
        else:
            memcpy(pDestSystem.m_EmitterPrtRotate, pSrcSystem.m_EmitterPrtRotate, len(SNtlPrtStdEmitterPrtRotate))
        break
        case rpPRTSTDEMITTERDATAFLAGPRTSIZE:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialEmitterPrtSize(pDestSystem.m_EmitterPrtSize)
        else:
            memcpy(pDestSystem.m_EmitterPrtSize, pSrcSystem.m_EmitterPrtSize, len(SNtlPrtStdEmitterPrtSize))
        break
        case rpPRTSTDEMITTERDATAFLAGPRTFINISH:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem:
            memcpy(pDestSystem.m_EmitterPrtFinish, pSrcSystem.m_EmitterPrtFinish, len(SNtlPrtStdEmitterPrtFinish))
        break
        case rpPRTSTDEMITTERDATAFLAGTRAIL:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem:
            pDestSystem.m_EmitterTrail = pSrcSystem.m_EmitterTrail
        break
        case rpPRTADVEMITTERDATAFLAGMULTICOLOR:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialMultiColorEmitter(pDestSystem.m_EmitterPrtMultiCol)
        else:
            memcpy(pDestSystem.m_EmitterPrtMultiCol, pSrcSystem.m_EmitterPrtMultiCol, len(RpPrtAdvPrtMultiColorEmitter))
            pDestSystem.m_EmitterPrtMultiCol.list = NTL_NEW RpPrtAdvEmtPrtColorItem[pDestSystem.m_EmitterPrtMultiCol.numCol]
            memcpy(pDestSystem.m_EmitterPrtMultiCol.list, pSrcSystem.m_EmitterPrtMultiCol.list, len(RpPrtAdvEmtPrtColorItem) * pDestSystem.m_EmitterPrtMultiCol.numCol)
        break
        case rpPRTADVEMITTERDATAFLAGMULTISIZE:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialMultiSizeEmitter(pDestSystem.m_EmitterPrtMultiSize)
        else:
            memcpy(pDestSystem.m_EmitterPrtMultiSize, pSrcSystem.m_EmitterPrtMultiSize, len(SNtlAdvMultiSizeEmitter))
            pDestSystem.m_EmitterPrtMultiSize.list = NTL_NEW SNtlAdvEmtPrtSizeItem[pDestSystem.m_EmitterPrtMultiSize.numSize]
            memcpy(pDestSystem.m_EmitterPrtMultiSize.list, pSrcSystem.m_EmitterPrtMultiSize.list, len(SNtlAdvEmtPrtSizeItem) * pDestSystem.m_EmitterPrtMultiSize.numSize)
        break
        case rpPRTADVEMITTERDATAFLAGMULTIROTATE:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialMultiRotateEmitter(pDestSystem.m_EmitterPrtMultiRotate)
        else:
            memcpy(pDestSystem.m_EmitterPrtMultiRotate, pSrcSystem.m_EmitterPrtMultiRotate, len(SNtlAdvMultiRotateEmitter))
            pDestSystem.m_EmitterPrtMultiRotate.list = NTL_NEW SNtlAdvEmtPrtRotateItem[pDestSystem.m_EmitterPrtMultiRotate.numRotate]
            memcpy(pDestSystem.m_EmitterPrtMultiRotate.list, pSrcSystem.m_EmitterPrtMultiRotate.list, len(SNtlAdvEmtPrtRotateItem) * pDestSystem.m_EmitterPrtMultiRotate.numRotate)
        break

#------------------------------------------------------------------
#	FuncName	: SetEmitterDataFlag_ImVertexSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetEmitterDataFlag_ImVertexSystem(self, pDestSystem, dataFlag, pSrcSystem) -> None:
    SetEmitterDataFlag_ComponentSystem(pDestSystem, dataFlag, pSrcSystem)

    match dataFlag:
        case rpPRTSTDEMITTERDATAFLAGPRTCOLOR:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialEmitterPrtColor(pDestSystem.m_EmitterPrtCol)
        else:
            memcpy(pDestSystem.m_EmitterPrtCol, pSrcSystem.m_EmitterPrtCol, len(RpPrtStdEmitterPrtColor))
        break
        case rpPRTSTDEMITTERDATAFLAGPRTSIZE:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialEmitterPrtSize(pDestSystem.m_EmitterPrtSize)
        else:
            memcpy(pDestSystem.m_EmitterPrtSize, pSrcSystem.m_EmitterPrtSize, len(SNtlPrtStdEmitterPrtSize))
        break
        case rpPRTSTDEMITTERDATAFLAGPRTFINISH:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem:
            memcpy(pDestSystem.m_EmitterPrtFinish, pSrcSystem.m_EmitterPrtFinish, len(SNtlPrtStdEmitterPrtFinish))
        break
        case rpPRTADVEMITTERDATAFLAGMULTICOLOR:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialMultiColorEmitter(pDestSystem.m_EmitterPrtMultiCol)
        else:
            memcpy(pDestSystem.m_EmitterPrtMultiCol, pSrcSystem.m_EmitterPrtMultiCol, len(RpPrtAdvPrtMultiColorEmitter))
            pDestSystem.m_EmitterPrtMultiCol.list = NTL_NEW RpPrtAdvEmtPrtColorItem[pDestSystem.m_EmitterPrtMultiCol.numCol]
            memcpy(pDestSystem.m_EmitterPrtMultiCol.list, pSrcSystem.m_EmitterPrtMultiCol.list, len(RpPrtAdvEmtPrtColorItem) * pDestSystem.m_EmitterPrtMultiCol.numCol)
        break
        case rpPRTADVEMITTERDATAFLAGMULTISIZE:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialMultiSizeEmitter(pDestSystem.m_EmitterPrtMultiSize)
        else:
            memcpy(pDestSystem.m_EmitterPrtMultiSize, pSrcSystem.m_EmitterPrtMultiSize, len(SNtlAdvMultiSizeEmitter))
            pDestSystem.m_EmitterPrtMultiSize.list = NTL_NEW SNtlAdvEmtPrtSizeItem[pDestSystem.m_EmitterPrtMultiSize.numSize]
            memcpy(pDestSystem.m_EmitterPrtMultiSize.list, pSrcSystem.m_EmitterPrtMultiSize.list, len(SNtlAdvEmtPrtSizeItem) * pDestSystem.m_EmitterPrtMultiSize.numSize)
        break

def SetEmitterDataFlag_BeamSystem(self, pDestSystem, dataFlag, pSrcSystem) -> None:
    SetEmitterDataFlag_ImVertexSystem(pDestSystem, dataFlag, pSrcSystem)

def SetEmitterDataFlag_HurricaneSystem(self, pDestSystem, dataFlag, pSrcSystem) -> None:
    SetEmitterDataFlag_ImVertexSystem(pDestSystem, dataFlag, pSrcSystem)

def SetEmitterDataFlag_LightningSystem(self, pDestSystem, dataFlag, pSrcSystem) -> None:
    SetEmitterDataFlag_ImVertexSystem(pDestSystem, dataFlag, pSrcSystem)

def SetEmitterDataFlag_DecalSystem(self, pDestSystem, dataFlag, pSrcSystem) -> None:
    SetEmitterDataFlag_ImVertexSystem(pDestSystem, dataFlag, pSrcSystem)
    match dataFlag:
        case rpPRTSTDEMITTERDATAFLAGPRT2DROTATE:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialEmitterPrt2DRotate(pDestSystem.m_EmitterPrtRotate)
        else:
            memcpy(pDestSystem.m_EmitterPrtRotate, pSrcSystem.m_EmitterPrtRotate, len(RpPrtStdEmitterPrt2DRotate))
        break
        case rpPRTSTDEMITTERDATAFLAGUVANIM:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem:
            pDestSystem.m_EmitterUVAnim = pSrcSystem.m_EmitterUVAnim
        break

def SetEmitterDataFlag_PostEffectSystem(self, pDestSystem, dataFlag, pSrcSystem) -> None:
    SetEmitterDataFlag_ComponentSystem(pDestSystem, dataFlag, pSrcSystem)

    match dataFlag:
        case rpPRTSTDEMITTERDATAFLAGPRTCOLOR:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialEmitterPrtColor(pDestSystem.m_EmitterPrtCol)
        else:
            memcpy(pDestSystem.m_EmitterPrtCol, pSrcSystem.m_EmitterPrtCol, len(RpPrtStdEmitterPrtColor))
        break
        case rpPRTADVEMITTERDATAFLAGMULTICOLOR:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialMultiColorEmitter(pDestSystem.m_EmitterPrtMultiCol)
        else:
            memcpy(pDestSystem.m_EmitterPrtMultiCol, pSrcSystem.m_EmitterPrtMultiCol, len(RpPrtAdvPrtMultiColorEmitter))
            pDestSystem.m_EmitterPrtMultiCol.list = NTL_NEW RpPrtAdvEmtPrtColorItem[pDestSystem.m_EmitterPrtMultiCol.numCol]
            memcpy(pDestSystem.m_EmitterPrtMultiCol.list, pSrcSystem.m_EmitterPrtMultiCol.list, len(RpPrtAdvEmtPrtColorItem) * pDestSystem.m_EmitterPrtMultiCol.numCol)
        break

def SetEmitterDataFlag_LineSystem(self, pDestSystem, dataFlag, pSrcSystem=None*/) -> None:
    SetEmitterDataFlag_ImVertexSystem(pDestSystem, dataFlag, pSrcSystem)

    match dataFlag:
        case rpPRTADVEMITTERDATAFLAGSPHERE:
            pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem:
            memcpy(pDestSystem.m_EmitterSphere, pSrcSystem.m_EmitterSphere, len(SNtlPrtStdEmitterPrtSphere))
        break
        case rpPRTSTDEMITTERDATAFLAGPRT2DROTATE:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialEmitterPrt2DRotate(pDestSystem.m_EmitterPrtRotate)
        else:
            memcpy(pDestSystem.m_EmitterPrtRotate, pSrcSystem.m_EmitterPrtRotate, len(SNtlPrtStdEmitterPrtRotate))
        break
        case rpPRTADVEMITTERDATAFLAGMULTIROTATE:
            NTL_ASSERTE(not pDestSystem.IsEmitterDataFlag(dataFlag))
        pDestSystem.m_nEmitterDataFlag |= dataFlag
        if pSrcSystem == None:
            InitialMultiRotateEmitter(pDestSystem.m_EmitterPrtMultiRotate)
        else:
            memcpy(pDestSystem.m_EmitterPrtMultiRotate, pSrcSystem.m_EmitterPrtMultiRotate, len(SNtlAdvMultiRotateEmitter))
            pDestSystem.m_EmitterPrtMultiRotate.list = NTL_NEW SNtlAdvEmtPrtRotateItem[pDestSystem.m_EmitterPrtMultiRotate.numRotate]
            memcpy(pDestSystem.m_EmitterPrtMultiRotate.list, pSrcSystem.m_EmitterPrtMultiRotate.list, len(SNtlAdvEmtPrtRotateItem) * pDestSystem.m_EmitterPrtMultiRotate.numRotate)
        break

#------------------------------------------------------------------
#	FuncName	: DeleteEmitterDataFlag
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def DeleteEmitterDataFlag(self, pResourceComponentSystem, dataFlag) -> None:
    m_bSave = True

    match pResourceComponentSystem.GetSystemType():
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_PARTICLE:
                pass  # TODO(snake): port the rest of this
        DeleteEmitterDataFlag_ParticleSystem(pResourceComponentSystem, dataFlag)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_MESH:
                pass  # TODO(snake): port the rest of this
        DeleteEmitterDataFlag_MeshSystem(pResourceComponentSystem, dataFlag)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_BEAM:
                pass  # TODO(snake): port the rest of this
        DeleteEmitterDataFlag_BeamSystem(pResourceComponentSystem, dataFlag)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_HURRICANE:
                pass  # TODO(snake): port the rest of this
        DeleteEmitterDataFlag_HurricaneSystem(pResourceComponentSystem, dataFlag)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_LIGHTNING:
                pass  # TODO(snake): port the rest of this
        DeleteEmitterDataFlag_LightningSystem(pResourceComponentSystem, dataFlag)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_DECAL:
                pass  # TODO(snake): port the rest of this
        DeleteEmitterDataFlag_DecalSystem(pResourceComponentSystem, dataFlag)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_POST_EFFECT:
                pass  # TODO(snake): port the rest of this
        DeleteEmitterDataFlag_PostEffectSystem(pResourceComponentSystem, dataFlag)
        break
        case CNtlResourceComponentSystem::
            RESOURCE_SYSTEMTYPE_LINE:
                pass  # TODO(snake): port the rest of this
        DeleteEmitterDataFlag_LineSystem(pResourceComponentSystem, dataFlag)
        break
        case _:
            NTL_ASSERTE(not "default")
        break

#------------------------------------------------------------------
#	FuncName	: DeleteEmitterDataFlag_ParticleSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def DeleteEmitterDataFlag_ParticleSystem(self, pResourceParticleSystem, dataFlag) -> None:
    match dataFlag:
        case rpPRTSTDEMITTERDATAFLAGPRTCOLOR:
            case rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS:
                case rpPRTSTDEMITTERDATAFLAGPRT2DROTATE:
                    case rpPRTSTDEMITTERDATAFLAGPRTSIZE:
                        case rpPRTSTDEMITTERDATAFLAGPRTMATRIX:
                            case rpPRTSTDEMITTERDATAFLAGPRTHURRICANE:
                                case rpPRTSTDEMITTERDATAFLAGPRTORBITPOINT:
                                    case rpPRTSTDEMITTERDATAFLAGPRTFADEOUT:
                                        NTL_ASSERTE(pResourceParticleSystem.IsEmitterDataFlag(dataFlag))
        pResourceParticleSystem.m_nEmitterDataFlag &= ~dataFlag
        break

        case rpPRTADVEMITTERDATAFLAGPRTEMITTER:
            NTL_ASSERTE(pResourceParticleSystem.IsEmitterDataFlag(dataFlag))
        pResourceParticleSystem.m_nEmitterDataFlag &= ~dataFlag
        pResourceParticleSystem.m_strSubSystem = ""
        break

        case rpPRTADVEMITTERDATAFLAGMULTICOLOR:
            NTL_ASSERTE(pResourceParticleSystem.IsEmitterDataFlag(dataFlag))
        pResourceParticleSystem.m_nEmitterDataFlag &= ~dataFlag
        NTL_ARRAY_DELETE(pResourceParticleSystem.m_EmitterPrtMultiCol.list)
        pResourceParticleSystem.m_EmitterPrtMultiCol.list = None
        break
        case rpPRTADVEMITTERDATAFLAGMULTITEXCOORDS:
            NTL_ASSERTE(pResourceParticleSystem.IsEmitterDataFlag(dataFlag))
        pResourceParticleSystem.m_nEmitterDataFlag &= ~dataFlag
        NTL_ARRAY_DELETE(pResourceParticleSystem.m_EmitterPrtMultiTexCoords.list)
        pResourceParticleSystem.m_EmitterPrtMultiTexCoords.list = None
        break
        case rpPRTADVEMITTERDATAFLAGMULTISIZE:
            NTL_ASSERTE(pResourceParticleSystem.IsEmitterDataFlag(dataFlag))
        pResourceParticleSystem.m_nEmitterDataFlag &= ~dataFlag
        NTL_ARRAY_DELETE(pResourceParticleSystem.m_EmitterPrtMultiSize.list)
        pResourceParticleSystem.m_EmitterPrtMultiSize.list = None
        break
        case rpPRTADVEMITTERDATAFLAGMULTITEXTURES:
            NTL_ASSERTE(pResourceParticleSystem.IsEmitterDataFlag(dataFlag))
        NTL_ARRAY_DELETE(pResourceParticleSystem.m_EmitterMultiTextures.list)
        pResourceParticleSystem.m_EmitterMultiTextures.list = None
        pResourceParticleSystem.m_nEmitterDataFlag &= ~dataFlag
        break
        case rpPRTSTDEMITTERDATAFLAGTRAIL:
            pResourceParticleSystem.m_nEmitterDataFlag &= ~dataFlag
        break
        case rpPRTADVEMITTERDATAFLAGSPLINEPATH:
            NTL_ASSERTE(pResourceParticleSystem.m_nPathEmitterDataFlag != 0)
        pResourceParticleSystem.m_nPathEmitterDataFlag = 0
        break

        case rpPRTADVEMITTERDATAFLAGPOINTLIST:
            NTL_ASSERTE(pResourceParticleSystem.m_nPointEmitterDataFlag != 0)
        NTL_ARRAY_DELETE(pResourceParticleSystem.m_EmitterPtList.pointList)
        pResourceParticleSystem.m_EmitterPtList.pointList = None
        pResourceParticleSystem.m_nPointEmitterDataFlag = 0
        break
        case rpPRTADVEMITTERDATAFLAGCIRCLE:
            NTL_ASSERTE(pResourceParticleSystem.m_nPointEmitterDataFlag != 0)
        pResourceParticleSystem.m_nPointEmitterDataFlag = 0
        break
        case rpPRTADVEMITTERDATAFLAGSPHERE:
            NTL_ASSERTE(pResourceParticleSystem.m_nPointEmitterDataFlag != 0)
        pResourceParticleSystem.m_nPointEmitterDataFlag = 0
        break

#------------------------------------------------------------------
#	FuncName	: DeleteEmitterDataFlag_MeshSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def DeleteEmitterDataFlag_MeshSystem(self, pResourceMeshSystem, dataFlag) -> None:
    match dataFlag:
        case rpPRTSTDEMITTERDATAFLAGPRTCOLOR:
            case rpPRTSTDEMITTERDATAFLAGPRT2DROTATE:
                case rpPRTSTDEMITTERDATAFLAGPRTSIZE:
                    NTL_ASSERTE(pResourceMeshSystem.IsEmitterDataFlag(dataFlag))
        pResourceMeshSystem.m_nEmitterDataFlag &= ~dataFlag
        break
        case rpPRTADVEMITTERDATAFLAGMULTICOLOR:
            NTL_ASSERTE(pResourceMeshSystem.IsEmitterDataFlag(dataFlag))
        pResourceMeshSystem.m_nEmitterDataFlag &= ~dataFlag
        NTL_ARRAY_DELETE(pResourceMeshSystem.m_EmitterPrtMultiCol.list)
        pResourceMeshSystem.m_EmitterPrtMultiCol.list = None
        break
        case rpPRTADVEMITTERDATAFLAGMULTISIZE:
            NTL_ASSERTE(pResourceMeshSystem.IsEmitterDataFlag(dataFlag))
        pResourceMeshSystem.m_nEmitterDataFlag &= ~dataFlag
        NTL_ARRAY_DELETE(pResourceMeshSystem.m_EmitterPrtMultiSize.list)
        pResourceMeshSystem.m_EmitterPrtMultiSize.list = None
        break
        case rpPRTADVEMITTERDATAFLAGMULTIROTATE:
            NTL_ASSERTE(pResourceMeshSystem.IsEmitterDataFlag(dataFlag))
        pResourceMeshSystem.m_nEmitterDataFlag &= ~dataFlag
        NTL_ARRAY_DELETE(pResourceMeshSystem.m_EmitterPrtMultiRotate.list)
        pResourceMeshSystem.m_EmitterPrtMultiRotate.list = None
        break

        case rpPRTADVEMITTERDATAFLAGSPLINEPATH:
            NTL_ASSERTE(pResourceMeshSystem.m_nPathEmitterDataFlag != 0)
        pResourceMeshSystem.m_nPathEmitterDataFlag = 0
        break
        case rpPRTSTDEMITTERDATAFLAGTRAIL:
            pResourceMeshSystem.m_nEmitterDataFlag &= ~dataFlag
        break
        case rpPRTSTDEMITTERDATAFLAGPRTFINISH:
            pResourceMeshSystem.m_nEmitterDataFlag &= ~dataFlag
        break

#------------------------------------------------------------------
#	FuncName	: DeleteEmitterDataFlag_BeamSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def DeleteEmitterDataFlag_ImVertexSystem(self, pResourceImVertexSystem, dataFlag) -> None:
    match dataFlag:
        case rpPRTSTDEMITTERDATAFLAGPRTCOLOR:
            case rpPRTSTDEMITTERDATAFLAGPRTSIZE:
                case rpPRTSTDEMITTERDATAFLAGPRTFADEOUT:
                    case rpPRTSTDEMITTERDATAFLAGPRTFINISH:
                        NTL_ASSERTE(pResourceImVertexSystem.IsEmitterDataFlag(dataFlag))
        pResourceImVertexSystem.m_nEmitterDataFlag &= ~dataFlag
        break
        case rpPRTADVEMITTERDATAFLAGMULTICOLOR:
            NTL_ASSERTE(pResourceImVertexSystem.IsEmitterDataFlag(dataFlag))
        pResourceImVertexSystem.m_nEmitterDataFlag &= ~dataFlag
        NTL_ARRAY_DELETE(pResourceImVertexSystem.m_EmitterPrtMultiCol.list)
        pResourceImVertexSystem.m_EmitterPrtMultiCol.list = None
        break
        case rpPRTADVEMITTERDATAFLAGMULTISIZE:
            NTL_ASSERTE(pResourceImVertexSystem.IsEmitterDataFlag(dataFlag))
        pResourceImVertexSystem.m_nEmitterDataFlag &= ~dataFlag
        NTL_ARRAY_DELETE(pResourceImVertexSystem.m_EmitterPrtMultiSize.list)
        pResourceImVertexSystem.m_EmitterPrtMultiSize.list = None
        break
        case rpPRTADVEMITTERDATAFLAGMULTITEXTURES:
            NTL_ASSERTE(pResourceImVertexSystem.IsEmitterDataFlag(dataFlag))
        NTL_ARRAY_DELETE(pResourceImVertexSystem.m_EmitterMultiTextures.list)
        pResourceImVertexSystem.m_EmitterMultiTextures.list = None
        pResourceImVertexSystem.m_nEmitterDataFlag &= ~dataFlag
        break

#------------------------------------------------------------------
#	FuncName	: DeleteEmitterDataFlag_BeamSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def DeleteEmitterDataFlag_BeamSystem(self, pResourceBeamSystem, dataFlag) -> None:
    DeleteEmitterDataFlag_ImVertexSystem(pResourceBeamSystem, dataFlag)

#------------------------------------------------------------------
#	FuncName	: DeleteEmitterDataFlag_HurricaneSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def DeleteEmitterDataFlag_HurricaneSystem(self, pResourceHurricaneSystem, dataFlag) -> None:
    DeleteEmitterDataFlag_ImVertexSystem(pResourceHurricaneSystem, dataFlag)

#------------------------------------------------------------------
#	FuncName	: DeleteEmitterDataFlag_HurricaneSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def DeleteEmitterDataFlag_LightningSystem(self, pResourceLightningSystem, dataFlag) -> None:
    DeleteEmitterDataFlag_ImVertexSystem(pResourceLightningSystem, dataFlag)

#------------------------------------------------------------------
#	FuncName	: DeleteEmitterDataFlag_HurricaneSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def DeleteEmitterDataFlag_DecalSystem(self, pResourceDecalSystem, dataFlag) -> None:
    DeleteEmitterDataFlag_ImVertexSystem(pResourceDecalSystem, dataFlag)
    match dataFlag:
        case rpPRTSTDEMITTERDATAFLAGPRT2DROTATE:
            case rpPRTSTDEMITTERDATAFLAGUVANIM:
                NTL_ASSERTE(pResourceDecalSystem.IsEmitterDataFlag(dataFlag))
        pResourceDecalSystem.m_nEmitterDataFlag &= ~dataFlag
        break

#------------------------------------------------------------------
#	FuncName	: DeleteEmitterDataFlag_HurricaneSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def DeleteEmitterDataFlag_PostEffectSystem(self, pResourcePostEffectSystem, dataFlag) -> None:
    match dataFlag:
        case rpPRTSTDEMITTERDATAFLAGPRTCOLOR:
            NTL_ASSERTE(pResourcePostEffectSystem.IsEmitterDataFlag(dataFlag))
        pResourcePostEffectSystem.m_nEmitterDataFlag &= ~dataFlag
        break
        case rpPRTADVEMITTERDATAFLAGMULTICOLOR:
            NTL_ASSERTE(pResourcePostEffectSystem.IsEmitterDataFlag(dataFlag))
        pResourcePostEffectSystem.m_nEmitterDataFlag &= ~dataFlag
        NTL_ARRAY_DELETE(pResourcePostEffectSystem.m_EmitterPrtMultiCol.list)
        pResourcePostEffectSystem.m_EmitterPrtMultiCol.list = None
        break
        case rpPRTADVEMITTERDATAFLAGMULTITEXTURES:
            NTL_ASSERTE(pResourcePostEffectSystem.IsEmitterDataFlag(dataFlag))
        NTL_ARRAY_DELETE(pResourcePostEffectSystem.m_EmitterMultiTextures.list)
        pResourcePostEffectSystem.m_EmitterMultiTextures.list = None
        pResourcePostEffectSystem.m_nEmitterDataFlag &= ~dataFlag
        break


def DeleteEmitterDataFlag_LineSystem(self, pResourceLineSystem, dataFlag) -> None:
    DeleteEmitterDataFlag_ImVertexSystem(pResourceLineSystem, dataFlag)

    match dataFlag:
        case rpPRTADVEMITTERDATAFLAGSPHERE:
            case rpPRTSTDEMITTERDATAFLAGPRT2DROTATE:
                pResourceLineSystem.m_nEmitterDataFlag &= ~dataFlag
        break
        case rpPRTADVEMITTERDATAFLAGMULTIROTATE:
            NTL_ASSERTE(pResourceLineSystem.IsEmitterDataFlag(dataFlag))
        pResourceLineSystem.m_nEmitterDataFlag &= ~dataFlag
        NTL_ARRAY_DELETE(pResourceLineSystem.m_EmitterPrtMultiRotate.list)
        pResourceLineSystem.m_EmitterPrtMultiRotate.list = None
        break


#------------------------------------------------------------------
#	FuncName	: InitialEmitterStandard
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialEmitterStandard(self, pEmitterStandard) -> None:
    memset(pEmitterStandard, 0, len(RpPrtStdEmitterStandard))
    # Set the emitter's maximum particles
    pEmitterStandard.maxPrt = 1000

    pEmitterStandard.prtDelta2DRotate = 0.

    # Set the emitter's emission volume
    pEmitterStandard.emtSize.x = 0.0
    pEmitterStandard.emtSize.y = 0.0
    pEmitterStandard.emtSize.z = 0.0

    # Set the default particle's size
    pEmitterStandard.prtSize.x = 0.100000
    pEmitterStandard.prtSize.y = 0.100000

    # Set the particle emission gap : should not be bigger
    # than the batch size setted during the creation code
    pEmitterStandard.emtPrtEmit = 1
    pEmitterStandard.emtPrtEmitBias = 0
    pEmitterStandard.emtEmitGap = 0.2
    pEmitterStandard.emtEmitGapBias = 0.

    # Set the particle's life span
    pEmitterStandard.prtLife = 5.000000
    pEmitterStandard.prtLifeBias = 0.000000

    # Set the particles emission speed
    pEmitterStandard.prtInitVel = 1.0
    pEmitterStandard.prtInitVelBias = 0.000000

    # Set the particles emission Direction
    pEmitterStandard.prtInitDir.x = 0.000000
    pEmitterStandard.prtInitDir.y = 1.000000
    pEmitterStandard.prtInitDir.z = 0.000000
    pEmitterStandard.prtInitDirBias.x = 0.000000
    pEmitterStandard.prtInitDirBias.y = 0.000000
    pEmitterStandard.prtInitDirBias.z = 0.000000

    # Set the force emission Direction
    pEmitterStandard.force.x = 0.000000
    pEmitterStandard.force.y = 0.000000
    pEmitterStandard.force.z = 0.000000

    # Set the default Color
    pEmitterStandard.prtColor.red = 255
    pEmitterStandard.prtColor.green = 255
    pEmitterStandard.prtColor.blue = 255
    pEmitterStandard.prtColor.alpha = 255

    # Set the default Texture coordinate
    pEmitterStandard.prtUV[0].u = 0.000000
    pEmitterStandard.prtUV[0].v = 0.000000
    pEmitterStandard.prtUV[1].u = 1.000000
    pEmitterStandard.prtUV[1].v = 1.000000

#------------------------------------------------------------------
#	FuncName	: InitialEmitterStandard
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialEmitterStandard(self, pEmitterStandard) -> None:
    pEmitterStandard.bWriteEnable = False

    pEmitterStandard.prtColor.red = pEmitterStandard.prtColor.green = pEmitterStandard.prtColor.blue = pEmitterStandard.prtColor.alpha = 255

    pEmitterStandard.prtSize.x = pEmitterStandard.prtSize.y = pEmitterStandard.prtSize.z = 1.

#------------------------------------------------------------------
#	FuncName	: InitialEmitterStandard
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialEmitterStandard(self, pEmitterStandard) -> None:
    memset(pEmitterStandard, 0, len(SNtlBeamEmitterStandard))

    pEmitterStandard.fSpeed = 10.

    pEmitterStandard.prtColor.red = pEmitterStandard.prtColor.green = pEmitterStandard.prtColor.blue = pEmitterStandard.prtColor.alpha = 255

    pEmitterStandard.prtSize.x = pEmitterStandard.prtSize.y = pEmitterStandard.prtSize.z = 0.2

#------------------------------------------------------------------
#	FuncName	: InitialEmitterStandard
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialEmitterStandard(self, pEmitterStandard) -> None:
    memset(pEmitterStandard, 0, len(SNtlHurricaneEmitterStandard))

    pEmitterStandard.fSpeed = 10.

    pEmitterStandard.prtColor.red = pEmitterStandard.prtColor.green = pEmitterStandard.prtColor.blue = pEmitterStandard.prtColor.alpha = 255

    pEmitterStandard.prtSize.x = pEmitterStandard.prtSize.y = pEmitterStandard.prtSize.z = 0.3

    pEmitterStandard.bEternity = True
    pEmitterStandard.lifeTime = 10.
    pEmitterStandard.maxPolygonCount = 10000
    pEmitterStandard.radius = 0.3
    pEmitterStandard.radiusGap = 0.4
    pEmitterStandard.revolutionAngle = 10.

    pEmitterStandard.revolutionCount = 5

#------------------------------------------------------------------
#	FuncName	: InitialEmitterStandard
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialEmitterStandard(self, pEmitterStandard) -> None:
    memset(pEmitterStandard, 0, len(SNtlLightningEmitterStandard))

    pEmitterStandard.prtSize.x = 0.2
    pEmitterStandard.prtSize.y = 0.2
    pEmitterStandard.prtSize.z = 0.2

    pEmitterStandard.prtColor.red = pEmitterStandard.prtColor.green = pEmitterStandard.prtColor.blue = pEmitterStandard.prtColor.alpha = 255

    pEmitterStandard.fAmp = 1.
    pEmitterStandard.fRough = 1.

    pEmitterStandard.fUpdateTime = 0.1

#------------------------------------------------------------------
#	FuncName	: InitialEmitterStandard
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialEmitterStandard(self, pEmitterStandard) -> None:
    pass  # TODO(snake): port the rest of this

#------------------------------------------------------------------
#	FuncName	: InitialEmitterStandard
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialEmitterStandard(self, pEmitterStandard) -> None:
    pass  # TODO(snake): port the rest of this


#------------------------------------------------------------------
#	FuncName	: InitialEmitterPointList
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialEmitterPointList(self, pPointListEmitter) -> None:
    NTL_ASSERTE(pPointListEmitter.pointList == None)
    memset(pPointListEmitter, 0, len(RpPrtAdvPointListEmitter))
    pPointListEmitter.useDirection = True
    pPointListEmitter.random = True
    pPointListEmitter.numPoint = 2

    pPointListEmitter.pointList = NTL_NEW RwV3d[pPointListEmitter.numPoint]
    memset(pPointListEmitter.pointList, 0, len(RwV3d) * pPointListEmitter.numPoint)

    pPointListEmitter.pointList[0].x= -1.000000
    pPointListEmitter.pointList[0].y= 0.000000
    pPointListEmitter.pointList[0].z= 0.000000

    pPointListEmitter.pointList[1].x= 1.000000
    pPointListEmitter.pointList[1].y= 0.000000
    pPointListEmitter.pointList[1].z= 0.000000

    pPointListEmitter.directionList = NTL_NEW RwV3d[pPointListEmitter.numPoint]
    memset(pPointListEmitter.directionList, 0, len(RwV3d) * pPointListEmitter.numPoint)

    pPointListEmitter.directionList[0].x= 0.000000
    pPointListEmitter.directionList[0].y= 1.000000
    pPointListEmitter.directionList[0].z= 0.000000

    pPointListEmitter.directionList[1].x= 0.000000
    pPointListEmitter.directionList[1].y= -1.000000
    pPointListEmitter.directionList[1].z= 0.000000

#------------------------------------------------------------------
#	FuncName	: InitialCircleEmitter
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialCircleEmitter(self, pCircleEmitter) -> None:
    memset(pCircleEmitter, 0, len(RpPrtAdvCircleEmitter))

    pCircleEmitter.radius = 1.0
    pCircleEmitter.radiusGap = 0.0
    pCircleEmitter.height = 0.0
    pCircleEmitter.useCircleEmission = True
    pCircleEmitter.dirRotation = 0.45

#------------------------------------------------------------------
#	FuncName	: InitialCircleEmitter
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialSphereEmitter(self, pSphereEmitter) -> None:
    memset(pSphereEmitter, 0, len(RpPrtAdvSphereEmitter))
    pSphereEmitter.radius = 1.
    pSphereEmitter.radiusGap = 0.0
    pSphereEmitter.useSphereEmission = True

#------------------------------------------------------------------
#	FuncName	: InitialEmitterPrtColor
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialEmitterPrtColor(self, pEmitterPrtColor) -> None:
    memset(pEmitterPrtColor, 0, len(RpPrtStdEmitterPrtColor))
    pEmitterPrtColor.prtStartCol.red = 255.000000
    pEmitterPrtColor.prtStartCol.green = 0.000000
    pEmitterPrtColor.prtStartCol.blue = 0.000000
    pEmitterPrtColor.prtStartCol.alpha = 255.000000

    pEmitterPrtColor.prtEndCol.red = 0.000000
    pEmitterPrtColor.prtEndCol.green = 0.000000
    pEmitterPrtColor.prtEndCol.blue = 255.000000
    pEmitterPrtColor.prtEndCol.alpha = 0.000000

#------------------------------------------------------------------
#	FuncName	: InitialEmitterPrtTexCoords
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialEmitterPrtTexCoords(self, pEmitterPrtTexCoords) -> None:
    memset(pEmitterPrtTexCoords, 0, len(RpPrtStdEmitterPrtTexCoords))
    pEmitterPrtTexCoords.prtStartUV0.u = 0.
    pEmitterPrtTexCoords.prtStartUV0.v = 0.
    pEmitterPrtTexCoords.prtStartUV0Bias.u = 0.
    pEmitterPrtTexCoords.prtStartUV0Bias.v = 0.

    pEmitterPrtTexCoords.prtStartUV1.u = 0.5
    pEmitterPrtTexCoords.prtStartUV1.v = 1.0
    pEmitterPrtTexCoords.prtStartUV1Bias.u = 0.
    pEmitterPrtTexCoords.prtStartUV1Bias.v = 0.

    pEmitterPrtTexCoords.prtEndUV0.u = 0.5
    pEmitterPrtTexCoords.prtEndUV0.v = 0.
    pEmitterPrtTexCoords.prtEndUV0Bias.u = 0.
    pEmitterPrtTexCoords.prtEndUV0Bias.v = 0.

    pEmitterPrtTexCoords.prtEndUV1.u = 1.
    pEmitterPrtTexCoords.prtEndUV1.v = 1.
    pEmitterPrtTexCoords.prtEndUV1Bias.u = 0.
    pEmitterPrtTexCoords.prtEndUV1Bias.v = 0.

#------------------------------------------------------------------
#	FuncName	: InitialEmitterPrt2DRotate
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialEmitterPrt2DRotate(self, pEmitterPrt2DRotate) -> None:
    memset(pEmitterPrt2DRotate, 0, len(RpPrtStdEmitterPrt2DRotate))
    pEmitterPrt2DRotate.prtStart2DRotate = 0.
    pEmitterPrt2DRotate.prtStart2DRotateBias = 0.

    pEmitterPrt2DRotate.prtEnd2DRotate = 3.14
    pEmitterPrt2DRotate.prtEnd2DRotateBias = 0.

#------------------------------------------------------------------
#	FuncName	: InitialEmitterPrt2DRotate
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialEmitterPrt2DRotate(self, pEmitterPrt2DRotate) -> None:
    memset(pEmitterPrt2DRotate, 0, len(SNtlPrtStdEmitterPrtRotate))
    pEmitterPrt2DRotate.prtStartRotate.x = 0.
    pEmitterPrt2DRotate.prtStartRotate.y = 0.
    pEmitterPrt2DRotate.prtStartRotate.z = 0.

    pEmitterPrt2DRotate.prtEndRotate.x = 0.
    pEmitterPrt2DRotate.prtEndRotate.y = 360.0
    pEmitterPrt2DRotate.prtEndRotate.z = 0.


#------------------------------------------------------------------
#	FuncName	: InitialEmitterPrtSize
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialEmitterPrtSize(self, pEmitterPrtSize) -> None:
    memset(pEmitterPrtSize, 0, len(RpPrtStdEmitterPrtSize))
    pEmitterPrtSize.prtStartSize.x = 0.1
    pEmitterPrtSize.prtStartSize.y = 0.1

    pEmitterPrtSize.prtEndSize.x = 0.5
    pEmitterPrtSize.prtEndSize.y = 0.5

#------------------------------------------------------------------
#	FuncName	: InitialEmitterPrtSize
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialEmitterPrtSize(self, pEmitterPrtSize) -> None:
    memset(pEmitterPrtSize, 0, len(SNtlPrtStdEmitterPrtSize))
    pEmitterPrtSize.prtStartSize.x = 1.0
    pEmitterPrtSize.prtStartSize.y = 1.0
    pEmitterPrtSize.prtStartSize.z = 1.0

    pEmitterPrtSize.prtEndSize.x = 0.2
    pEmitterPrtSize.prtEndSize.y = 0.2
    pEmitterPrtSize.prtEndSize.z = 0.2

#------------------------------------------------------------------
#	FuncName	: InitialEmitterPrtMatrix
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialEmitterPrtMatrix(self, pEmitterPrtMatrix) -> None:
    memset(pEmitterPrtMatrix, 0, len(RpPrtStdEmitterPrtMatrix))
    RwMatrixSetIdentity(pEmitterPrtMatrix.prtCnsMtx)

    pEmitterPrtMatrix.prtPosMtxAt.x = 0.
    pEmitterPrtMatrix.prtPosMtxAt.y = 0.
    pEmitterPrtMatrix.prtPosMtxAt.z = -1.

    pEmitterPrtMatrix.prtPosMtxUp.x = 0.
    pEmitterPrtMatrix.prtPosMtxUp.y = 1.
    pEmitterPrtMatrix.prtPosMtxUp.z = 0.

#------------------------------------------------------------------
#	FuncName	: InitialEmitterPrtHurricane
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialEmitterPrtHurricane(self, pEmitterPrtHurricane) -> None:
    memset(pEmitterPrtHurricane, 0, len(SNtlPrtStdEmitterPrtHurricane))

    pEmitterPrtHurricane.fSpeed = 10.
    pEmitterPrtHurricane.radius = 0.2
    pEmitterPrtHurricane.revolutionCount = 5.
    pEmitterPrtHurricane.revolutionAngle = 2.


#------------------------------------------------------------------
#	FuncName	: InitialEmitterPrtOrbitPoint
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialEmitterPrtOrbitPoint(self, pEmitterPrtOrbitPoint) -> None:
    memset(pEmitterPrtOrbitPoint, 0, len(SNtlPrtStdEmitterPrtOrbitPoint))

#------------------------------------------------------------------
#	FuncName	: InitialEmitterPrtFadeOut
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialEmitterPrtFadeOut(self, pEmitterPrtFadeOut) -> None:
    memset(pEmitterPrtFadeOut, 0, len(SNtlPrtStdEmitterPrtFadeOut))

    pEmitterPrtFadeOut.time = 1.
    pEmitterPrtFadeOut.follow = True

#------------------------------------------------------------------
#	FuncName	: InitialPrtEmitterEmitter
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialPrtEmitterEmitter(self, pPrtEmitterEmitter) -> None:
    memset(pPrtEmitterEmitter, 0, len(RpPrtAdvPrtEmitterEmitter))

    pPrtEmitterEmitter.time = 1.0
    pPrtEmitterEmitter.timeBias = 0.0
    pPrtEmitterEmitter.timeGap = 1.0
    pPrtEmitterEmitter.timeGapBias = 0.0

#------------------------------------------------------------------
#	FuncName	: InitialMultiColorEmitter
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialMultiColorEmitter(self, pMultiColorEmitter) -> None:
    NTL_ASSERTE(pMultiColorEmitter.list == None)
    memset(pMultiColorEmitter, 0, len(RpPrtAdvPrtMultiColorEmitter))
    pMultiColorEmitter.numCol = 2

    pMultiColorEmitter.list = NTL_NEW RpPrtAdvEmtPrtColorItem[pMultiColorEmitter.numCol]
    memset(pMultiColorEmitter.list, 0, len(RpPrtAdvEmtPrtColorItem) * pMultiColorEmitter.numCol)

    pMultiColorEmitter.list[0].time = 0.100000
    pMultiColorEmitter.list[0].timeBias = 0.000000
    pMultiColorEmitter.list[0].midCol.red = 255.000000
    pMultiColorEmitter.list[0].midCol.green = 200.000000
    pMultiColorEmitter.list[0].midCol.blue = 200.000000
    pMultiColorEmitter.list[0].midCol.alpha = 255.000000
    pMultiColorEmitter.list[0].midColBias.red = 0.000000
    pMultiColorEmitter.list[0].midColBias.green = 0.000000
    pMultiColorEmitter.list[0].midColBias.blue = 0.000000
    pMultiColorEmitter.list[0].midColBias.alpha = 0.000000

    pMultiColorEmitter.list[1].time = 0.200000
    pMultiColorEmitter.list[1].timeBias = 0.000000
    pMultiColorEmitter.list[1].midCol.red = 0.000000
    pMultiColorEmitter.list[1].midCol.green = 200.000000
    pMultiColorEmitter.list[1].midCol.blue = 200.000000
    pMultiColorEmitter.list[1].midCol.alpha = 255.000000
    pMultiColorEmitter.list[1].midColBias.red = 0.000000
    pMultiColorEmitter.list[1].midColBias.green = 0.000000
    pMultiColorEmitter.list[1].midColBias.blue = 0.000000
    pMultiColorEmitter.list[1].midColBias.alpha = 0.000000

#------------------------------------------------------------------
#	FuncName	: InitialMultiSizeEmitter
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialMultiSizeEmitter(self, pMultiSizeEmitter) -> None:
    NTL_ASSERTE(pMultiSizeEmitter.list == None)
    memset(pMultiSizeEmitter, 0, len(RpPrtAdvPrtMultiSizeEmitter))
    pMultiSizeEmitter.numSize = 2

    pMultiSizeEmitter.list = NTL_NEW RpPrtAdvEmtPrtSizeItem[pMultiSizeEmitter.numSize]
    memset(pMultiSizeEmitter.list, 0, len(RpPrtAdvEmtPrtSizeItem) * pMultiSizeEmitter.numSize)

    pMultiSizeEmitter.list[0].time = 0.1
    pMultiSizeEmitter.list[0].timeBias = 0.1
    pMultiSizeEmitter.list[0].midSize.x = 0.3
    pMultiSizeEmitter.list[0].midSize.y = 0.3
    pMultiSizeEmitter.list[0].midSizeBias.x = 0.0
    pMultiSizeEmitter.list[0].midSizeBias.y = 0.0

    pMultiSizeEmitter.list[1].time = 0.2
    pMultiSizeEmitter.list[1].timeBias = 0.1
    pMultiSizeEmitter.list[1].midSize.x = 0.6
    pMultiSizeEmitter.list[1].midSize.y = 0.6
    pMultiSizeEmitter.list[1].midSizeBias.x = 0.0
    pMultiSizeEmitter.list[1].midSizeBias.y = 0.0

#------------------------------------------------------------------
#	FuncName	: InitialMultiSizeEmitter
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialMultiSizeEmitter(self, pMultiSizeEmitter) -> None:
    NTL_ASSERTE(pMultiSizeEmitter.list == None)
    memset(pMultiSizeEmitter, 0, len(SNtlAdvMultiSizeEmitter))
    pMultiSizeEmitter.numSize = 2

    pMultiSizeEmitter.list = NTL_NEW SNtlAdvEmtPrtSizeItem[pMultiSizeEmitter.numSize]
    memset(pMultiSizeEmitter.list, 0, len(SNtlAdvEmtPrtSizeItem) * pMultiSizeEmitter.numSize)

    pMultiSizeEmitter.list[0].time = 0.1
    pMultiSizeEmitter.list[0].timeBias = 0.1
    pMultiSizeEmitter.list[0].midSize.x = 0.3
    pMultiSizeEmitter.list[0].midSize.y = 0.3
    pMultiSizeEmitter.list[0].midSize.z = 0.3
    pMultiSizeEmitter.list[0].midSizeBias.x = 0.0
    pMultiSizeEmitter.list[0].midSizeBias.y = 0.0
    pMultiSizeEmitter.list[0].midSizeBias.z = 0.0

    pMultiSizeEmitter.list[1].time = 0.2
    pMultiSizeEmitter.list[1].timeBias = 0.1
    pMultiSizeEmitter.list[1].midSize.x = 0.6
    pMultiSizeEmitter.list[1].midSize.y = 0.6
    pMultiSizeEmitter.list[1].midSize.z = 0.6
    pMultiSizeEmitter.list[1].midSizeBias.x = 0.0
    pMultiSizeEmitter.list[1].midSizeBias.y = 0.0
    pMultiSizeEmitter.list[1].midSizeBias.z = 0.0

#------------------------------------------------------------------
#	FuncName	: InitialMultiSizeEmitter
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialMultiRotateEmitter(self, pMultiRotateEmitter) -> None:
    NTL_ASSERTE(pMultiRotateEmitter.list == None)
    memset(pMultiRotateEmitter, 0, len(SNtlAdvMultiRotateEmitter))
    pMultiRotateEmitter.numRotate = 2

    pMultiRotateEmitter.list = NTL_NEW SNtlAdvEmtPrtRotateItem[pMultiRotateEmitter.numRotate]
    memset(pMultiRotateEmitter.list, 0, len(SNtlAdvEmtPrtRotateItem) * pMultiRotateEmitter.numRotate)

    pMultiRotateEmitter.list[0].time = 0.3
    pMultiRotateEmitter.list[0].timeBias = 0.0
    pMultiRotateEmitter.list[0].midRotate.x = 0.1
    pMultiRotateEmitter.list[0].midRotate.y = 0.1
    pMultiRotateEmitter.list[0].midRotate.z = 0.1
    pMultiRotateEmitter.list[0].midRotateBias.x = 0.0
    pMultiRotateEmitter.list[0].midRotateBias.y = 0.0
    pMultiRotateEmitter.list[0].midRotateBias.z = 0.0

    pMultiRotateEmitter.list[1].time = 0.6
    pMultiRotateEmitter.list[1].timeBias = 0.0
    pMultiRotateEmitter.list[1].midRotate.x = 0.2
    pMultiRotateEmitter.list[1].midRotate.y = 0.2
    pMultiRotateEmitter.list[1].midRotate.z = 0.2
    pMultiRotateEmitter.list[1].midRotateBias.x = 0.0
    pMultiRotateEmitter.list[1].midRotateBias.y = 0.0
    pMultiRotateEmitter.list[1].midRotateBias.z = 0.0

#------------------------------------------------------------------
#	FuncName	: InitialMultiTexCoordsEmitter
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialMultiTexCoordsEmitter(self, pMultiTexCoordsEmitter) -> None:
    NTL_ASSERTE(pMultiTexCoordsEmitter.list == None)
    memset(pMultiTexCoordsEmitter, 0, len(RpPrtAdvEmtPrtMultiTexCoords))
    pMultiTexCoordsEmitter.numTex = 4

    pMultiTexCoordsEmitter.list = NTL_NEW RpPrtAdvEmtPrtTexCoordsItem[pMultiTexCoordsEmitter.numTex]
    memset(pMultiTexCoordsEmitter.list, 0, len(RpPrtAdvEmtPrtTexCoordsItem) * pMultiTexCoordsEmitter.numTex)

    pMultiTexCoordsEmitter.list[0].time = 0.1
    pMultiTexCoordsEmitter.list[0].timeBias = 0.0
    pMultiTexCoordsEmitter.list[0].midUV0.u = 0.0
    pMultiTexCoordsEmitter.list[0].midUV0.v = 0.0
    pMultiTexCoordsEmitter.list[0].midUV1.u = 0.5
    pMultiTexCoordsEmitter.list[0].midUV1.v = 0.5

    pMultiTexCoordsEmitter.list[1].time = 0.2
    pMultiTexCoordsEmitter.list[1].timeBias = 0.0
    pMultiTexCoordsEmitter.list[1].midUV0.u = 0.5
    pMultiTexCoordsEmitter.list[1].midUV0.v = 0.0
    pMultiTexCoordsEmitter.list[1].midUV1.u = 1.0
    pMultiTexCoordsEmitter.list[1].midUV1.v = 0.5

    pMultiTexCoordsEmitter.list[2].time = 0.3
    pMultiTexCoordsEmitter.list[2].timeBias = 0.0
    pMultiTexCoordsEmitter.list[2].midUV0.u = 0.0
    pMultiTexCoordsEmitter.list[2].midUV0.v = 0.5
    pMultiTexCoordsEmitter.list[2].midUV1.u = 0.5
    pMultiTexCoordsEmitter.list[2].midUV1.v = 1.0

    pMultiTexCoordsEmitter.list[3].time = 0.4
    pMultiTexCoordsEmitter.list[3].timeBias = 0.0
    pMultiTexCoordsEmitter.list[3].midUV0.u = 0.5
    pMultiTexCoordsEmitter.list[3].midUV0.v = 0.5
    pMultiTexCoordsEmitter.list[3].midUV1.u = 1.0
    pMultiTexCoordsEmitter.list[3].midUV1.v = 1.0

#------------------------------------------------------------------
#	FuncName	: InitialMultiTexturesEmitter
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialMultiTexturesEmitter(self, pMultiTexturesEmitter) -> None:
    NTL_ASSERTE(pMultiTexturesEmitter.list == None)
    memset(pMultiTexturesEmitter, 0, len(RpPrtAdvEmtPrtMultiTextures))

    pMultiTexturesEmitter.time = 0.
    pMultiTexturesEmitter.numTextures = 3
    pMultiTexturesEmitter.bLoop = True

    pMultiTexturesEmitter.list = NTL_NEW RpPrtAdvEmtPrtTextureItem[pMultiTexturesEmitter.numTextures]
    # std::string 가 있어서 memset 는 할수 없다
    #	memset(pMultiTexturesEmitter->list, 0, sizeof(RpPrtAdvEmtPrtTexCoordsItem) * pMultiTexCoordsEmitter->numTex);

    pMultiTexturesEmitter.list[0].time = 1.0
    pMultiTexturesEmitter.list[0].timeBias = 0.0

    pMultiTexturesEmitter.list[1].time = 1.0
    pMultiTexturesEmitter.list[1].timeBias = 0.0

    pMultiTexturesEmitter.list[2].time = 1.0
    pMultiTexturesEmitter.list[2].timeBias = 0.0

#------------------------------------------------------------------
#	FuncName	: InitialEmitterSplinePath
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitialEmitterSplinePath(self, pEmitterSplinePath) -> None:
    memset(pEmitterSplinePath, 0, len(SNtlPrtEmitterSplinePath))
    pEmitterSplinePath.loop = False
    pEmitterSplinePath.useRotate = False

#------------------------------------------------------------------
#	FuncName	: CopySystem_Component
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CopySystem_Component(self, pDestSystem, pSrcSystem) -> None:
    #RESOURCE_SYSTEMTYPE_NONE;
    # RwInt32				m_nSystemType;						// 복사 필요 없음
    # std::string			m_strName;							// 복사 필요 없음
    #
    # RwUInt32			m_nEmitterDataFlag;
    #
    # RwBool				m_bSubSystem;						// 새로 결정 하므로 필요 없다
    #
    # RwBool				m_bEternity;
    # RwReal				m_fStartTime;
    # RwReal				m_fLifeTime;
    #
    # RwUInt32					m_nPathEmitterDataFlag;
    # SNtlPrtEmitterSplinePath	m_EmitterPrtSplinePath;
    #
    # RpPrtAdvEmtPrtMultiTextures		m_EmitterMultiTextures;
    #
    # RwBool							m_bAlphaBlend;
    # RwBlendFunction					m_nSrcBlend;
    # RwBlendFunction					m_nDestBlend;
    #
    # RwV3d				m_vPosition;
    # RwV3d				m_vRotate;
    #
    # RwMatrix			m_matWorld;
    # RwMatrix			m_matPathWorld;
    pDestSystem.m_nEmitterDataFlag = pSrcSystem.m_nEmitterDataFlag

    pDestSystem.m_bEternity = pSrcSystem.m_bEternity
    pDestSystem.m_fStartTime = pSrcSystem.m_fStartTime
    pDestSystem.m_fLifeTime = pSrcSystem.m_fLifeTime

    pDestSystem.m_nPathEmitterDataFlag = pSrcSystem.m_nPathEmitterDataFlag
    memcpy(pDestSystem.m_EmitterPrtSplinePath, pSrcSystem.m_EmitterPrtSplinePath, len(SNtlPrtEmitterSplinePath))

    # SetEmitterDataFlag_ParticleSystem 에서 nEmitterDataFlag 가 assert 가 걸려 있기 때문에
    # 여기서 초기화를 하고 액션들을 다 복사한다음 다시 원래대로 세팅한다.
    nEmitterDataFlag = pDestSystem.m_nEmitterDataFlag
    pDestSystem.m_nEmitterDataFlag = 0

    if pSrcSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTFADEOUT):
        SetEmitterDataFlag_ComponentSystem(pDestSystem, rpPRTSTDEMITTERDATAFLAGPRTFADEOUT, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES):
        SetEmitterDataFlag_ComponentSystem(pDestSystem, rpPRTADVEMITTERDATAFLAGMULTITEXTURES, pSrcSystem)

    pDestSystem.m_nEmitterDataFlag = nEmitterDataFlag


    pDestSystem.m_bAlphaBlend = pSrcSystem.m_bAlphaBlend
    pDestSystem.m_nSrcBlend = pSrcSystem.m_nSrcBlend
    pDestSystem.m_nDestBlend = pSrcSystem.m_nDestBlend

    pDestSystem.m_vPosition = pSrcSystem.m_vPosition
    pDestSystem.m_vRotate = pSrcSystem.m_vRotate

    pDestSystem.m_matWorld = pSrcSystem.m_matWorld
    pDestSystem.m_matPathWorld = pSrcSystem.m_matPathWorld
    pDestSystem.m_sGroundFlag = pSrcSystem.m_sGroundFlag


#------------------------------------------------------------------
#	FuncName	: CopySystem_Particle
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CopySystem_Particle(self, pDestSystem, pSrcSystem) -> None:
    #RESOURCE_SYSTEMTYPE_PARTICLE;
    CopySystem_Component(pDestSystem, pSrcSystem)
    #
    # RwUInt32						m_nPointEmitterDataFlag;
    #
    # RwInt32							m_nParticleBatchMaxCount;
    #
    #
    # RpPrtStdEmitterStandard			m_EmitterStandard;
    # std::string						m_strTextureName;
    #
    # RpPrtStdEmitterPrtColor			m_EmitterPrtCol;
    # RpPrtStdEmitterPrtTexCoords		m_EmitterPrtTexCoords;
    # RpPrtStdEmitterPrt2DRotate		m_EmitterPrtRotate;
    # RpPrtStdEmitterPrtSize			m_EmitterPrtSize;
    # RpPrtStdEmitterPrtMatrix		m_EmitterPrtMatrix;
    #
    # RpPrtAdvPrtEmitterEmitter		m_PrtEmitterEmitter;
    # RpPrtAdvPrtMultiColorEmitter	m_EmitterPrtMultiCol;
    # RpPrtAdvEmtPrtMultiTexCoords	m_EmitterPrtMultiTexCoords;
    # RpPrtAdvPrtMultiSizeEmitter		m_EmitterPrtMultiSize;
    #
    # RpPrtAdvPointListEmitter		m_EmitterPtList;
    # RpPrtAdvSphereEmitter			m_EmitterPtrSphere;
    # RpPrtAdvCircleEmitter			m_EmitterPtrCircle;
    #
    # std::string						m_strSubSystem;					// sub system 은 없으므로 복사하지 않는다
    #
    # RwBool							m_bAlphaBlend;
    # RwBlendFunction					m_nSrcBlend;
    # RwBlendFunction					m_nDestBlend;

    pDestSystem.m_nPointEmitterDataFlag = pSrcSystem.m_nPointEmitterDataFlag
    pDestSystem.m_nParticleBatchMaxCount = pSrcSystem.m_nParticleBatchMaxCount

    memcpy(pDestSystem.m_EmitterStandard, pSrcSystem.m_EmitterStandard, len(RpPrtStdEmitterStandard))
    pDestSystem.m_strTextureName = pSrcSystem.m_strTextureName.c_str()

    # SetEmitterDataFlag_ParticleSystem 에서 nEmitterDataFlag 가 assert 가 걸려 있기 때문에
    # 여기서 초기화를 하고 액션들을 다 복사한다음 다시 원래대로 세팅한다.
    nEmitterDataFlag = pDestSystem.m_nEmitterDataFlag
    pDestSystem.m_nEmitterDataFlag = 0

    nPointEmitterDataFlag = pDestSystem.m_nPointEmitterDataFlag
    pDestSystem.m_nPointEmitterDataFlag = 0

    if pSrcSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        SetEmitterDataFlag_ParticleSystem(pDestSystem, rpPRTSTDEMITTERDATAFLAGPRTCOLOR, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS):
        SetEmitterDataFlag_ParticleSystem(pDestSystem, rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        SetEmitterDataFlag_ParticleSystem(pDestSystem, rpPRTSTDEMITTERDATAFLAGPRT2DROTATE, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        SetEmitterDataFlag_ParticleSystem(pDestSystem, rpPRTSTDEMITTERDATAFLAGPRTSIZE, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTMATRIX):
        SetEmitterDataFlag_ParticleSystem(pDestSystem, rpPRTSTDEMITTERDATAFLAGPRTMATRIX, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTHURRICANE):
        SetEmitterDataFlag_ParticleSystem(pDestSystem, rpPRTSTDEMITTERDATAFLAGPRTHURRICANE, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTORBITPOINT):
        SetEmitterDataFlag_ParticleSystem(pDestSystem, rpPRTSTDEMITTERDATAFLAGPRTORBITPOINT, pSrcSystem)

    if pSrcSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGPRTEMITTER):
        SetEmitterDataFlag_ParticleSystem(pDestSystem, rpPRTADVEMITTERDATAFLAGPRTEMITTER, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        SetEmitterDataFlag_ParticleSystem(pDestSystem, rpPRTADVEMITTERDATAFLAGMULTICOLOR, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXCOORDS):
        SetEmitterDataFlag_ParticleSystem(pDestSystem, rpPRTADVEMITTERDATAFLAGMULTITEXCOORDS, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        SetEmitterDataFlag_ParticleSystem(pDestSystem, rpPRTADVEMITTERDATAFLAGMULTISIZE, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGTRAIL):
        SetEmitterDataFlag_ParticleSystem(pDestSystem, rpPRTSTDEMITTERDATAFLAGTRAIL, pSrcSystem)

    if pSrcSystem.m_nPointEmitterDataFlag == rpPRTADVEMITTERDATAFLAGPOINTLIST:
        SetEmitterDataFlag_ParticleSystem(pDestSystem, rpPRTADVEMITTERDATAFLAGPOINTLIST, pSrcSystem)
    if pSrcSystem.m_nPointEmitterDataFlag == rpPRTADVEMITTERDATAFLAGCIRCLE:
        SetEmitterDataFlag_ParticleSystem(pDestSystem, rpPRTADVEMITTERDATAFLAGCIRCLE, pSrcSystem)
    if pSrcSystem.m_nPointEmitterDataFlag == rpPRTADVEMITTERDATAFLAGSPHERE:
        SetEmitterDataFlag_ParticleSystem(pDestSystem, rpPRTADVEMITTERDATAFLAGSPHERE, pSrcSystem)



    pDestSystem.m_nEmitterDataFlag = nEmitterDataFlag
    pDestSystem.m_nPointEmitterDataFlag = nPointEmitterDataFlag

#------------------------------------------------------------------
#	FuncName	: CopySystem_Mesh
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CopySystem_Mesh(self, pDestSystem, pSrcSystem) -> None:
    #RESOURCE_SYSTEMTYPE_MESH;
    CopySystem_Component(pDestSystem, pSrcSystem)

    # std::string						m_strMeshFileName;
    # std::string						m_strAniFileName;
    # std::string						m_strUvFileName;
    #
    # SNtlMeshEmitterStandard			m_EmitterStandard;
    #
    # RpPrtStdEmitterPrtColor			m_EmitterPrtCol;
    # SNtlPrtStdEmitterPrtSize		m_EmitterPrtSize;
    # SNtlPrtStdEmitterPrtRotate		m_EmitterPrtRotate;
    pDestSystem.m_strMeshFileName = pSrcSystem.m_strMeshFileName.c_str()
    pDestSystem.m_strAniFileName = pSrcSystem.m_strAniFileName.c_str()
    pDestSystem.m_strUvFileName = pSrcSystem.m_strUvFileName.c_str()
    memcpy(pDestSystem.m_EmitterStandard, pSrcSystem.m_EmitterStandard, len(SNtlMeshEmitterStandard))

    # SetEmitterDataFlag_ParticleSystem 에서 nEmitterDataFlag 가 assert 가 걸려 있기 때문에
    # 여기서 초기화를 하고 액션들을 다 복사한다음 다시 원래대로 세팅한다.
    nEmitterDataFlag = pDestSystem.m_nEmitterDataFlag
    pDestSystem.m_nEmitterDataFlag = 0

    if pSrcSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        SetEmitterDataFlag_MeshSystem(pDestSystem, rpPRTSTDEMITTERDATAFLAGPRTCOLOR, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        SetEmitterDataFlag_MeshSystem(pDestSystem, rpPRTSTDEMITTERDATAFLAGPRT2DROTATE, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        SetEmitterDataFlag_MeshSystem(pDestSystem, rpPRTSTDEMITTERDATAFLAGPRTSIZE, pSrcSystem)

    if pSrcSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        SetEmitterDataFlag_MeshSystem(pDestSystem, rpPRTADVEMITTERDATAFLAGMULTICOLOR, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        SetEmitterDataFlag_MeshSystem(pDestSystem, rpPRTADVEMITTERDATAFLAGMULTISIZE, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTIROTATE):
        SetEmitterDataFlag_MeshSystem(pDestSystem, rpPRTADVEMITTERDATAFLAGMULTIROTATE, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTFINISH):
        SetEmitterDataFlag_MeshSystem(pDestSystem, rpPRTSTDEMITTERDATAFLAGPRTFINISH, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGTRAIL):
        SetEmitterDataFlag_MeshSystem(pDestSystem, rpPRTSTDEMITTERDATAFLAGTRAIL, pSrcSystem)

    pDestSystem.m_nEmitterDataFlag = nEmitterDataFlag

#------------------------------------------------------------------
#	FuncName	: CopySystem_Particle
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CopySystem_ImVertex(self, pDestSystem, pSrcSystem) -> None:
    #RESOURCE_SYSTEMTYPE_NONE;
    CopySystem_Component(pDestSystem, pSrcSystem)
    #
    #
    # std::string						m_strTextureName;
    #
    # RpPrtStdEmitterPrtColor			m_EmitterPrtCol;
    # SNtlPrtStdEmitterPrtSize		m_EmitterPrtSize;
    #
    pDestSystem.m_strTextureName = pSrcSystem.m_strTextureName.c_str()

    # SetEmitterDataFlag_ParticleSystem 에서 nEmitterDataFlag 가 assert 가 걸려 있기 때문에
    # 여기서 초기화를 하고 액션들을 다 복사한다음 다시 원래대로 세팅한다.
    nEmitterDataFlag = pDestSystem.m_nEmitterDataFlag
    pDestSystem.m_nEmitterDataFlag = 0

    if pSrcSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        SetEmitterDataFlag_ImVertexSystem(pDestSystem, rpPRTSTDEMITTERDATAFLAGPRTCOLOR, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        SetEmitterDataFlag_ImVertexSystem(pDestSystem, rpPRTSTDEMITTERDATAFLAGPRTSIZE, pSrcSystem)

    if pSrcSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        SetEmitterDataFlag_ImVertexSystem(pDestSystem, rpPRTADVEMITTERDATAFLAGMULTICOLOR, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        SetEmitterDataFlag_ImVertexSystem(pDestSystem, rpPRTADVEMITTERDATAFLAGMULTISIZE, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTFINISH):
        SetEmitterDataFlag_ImVertexSystem(pDestSystem, rpPRTSTDEMITTERDATAFLAGPRTFINISH, pSrcSystem)

    pDestSystem.m_nEmitterDataFlag = nEmitterDataFlag

#------------------------------------------------------------------
#	FuncName	: CopySystem_Beam
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CopySystem_Beam(self, pDestSystem, pSrcSystem) -> None:
    #RESOURCE_SYSTEMTYPE_BEAM;
    CopySystem_ImVertex(pDestSystem, pSrcSystem)

    memcpy(pDestSystem.m_EmitterStandard, pSrcSystem.m_EmitterStandard, len(SNtlBeamEmitterStandard))

#------------------------------------------------------------------
#	FuncName	: CopySystem_Hurricane
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CopySystem_Hurricane(self, pDestSystem, pSrcSystem) -> None:
    #RESOURCE_SYSTEMTYPE_HURRICANE;
    CopySystem_ImVertex(pDestSystem, pSrcSystem)

    memcpy(pDestSystem.m_EmitterStandard, pSrcSystem.m_EmitterStandard, len(SNtlHurricaneEmitterStandard))

#------------------------------------------------------------------
#	FuncName	: CopySystem_Lightning
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CopySystem_Lightning(self, pDestSystem, pSrcSystem) -> None:
    #RESOURCE_SYSTEMTYPE_LIGHTNING;
    CopySystem_ImVertex(pDestSystem, pSrcSystem)

    memcpy(pDestSystem.m_EmitterStandard, pSrcSystem.m_EmitterStandard, len(SNtlLightningEmitterStandard))


def CopySystem_Line(self, pDestSystem, pSrcSystem) -> None:
    #RESOURCE_SYSTEMTYPE_LINE
    CopySystem_ImVertex(pDestSystem, pSrcSystem)

    # Emitter Standard
    memcpy(pDestSystem.m_EmitterStandard, pSrcSystem.m_EmitterStandard, len(SNtlLineEmitterStandard))

    # Emitter Sphere
    memcpy(pDestSystem .m_EmitterSphere, pSrcSystem.m_EmitterSphere, len(SNtlPrtStdEmitterPrtSphere))

    # Rotate Action
    memcpy(pDestSystem.m_EmitterPrtRotate, pSrcSystem.m_EmitterPrtRotate, len(SNtlPrtStdEmitterPrtRotate))
    memcpy(pDestSystem.m_EmitterPrtMultiRotate, pSrcSystem.m_EmitterPrtMultiRotate, len(SNtlAdvMultiRotateEmitter))




#------------------------------------------------------------------
#	FuncName	: CopySystem_Lightning
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CopySystem_Decal(self, pDestSystem, pSrcSystem) -> None:
    #RESOURCE_SYSTEMTYPE_DECAL
    CopySystem_ImVertex(pDestSystem, pSrcSystem)

    memcpy(pDestSystem.m_EmitterStandard, pSrcSystem.m_EmitterStandard, len(SNtlDecalEmitterStandard))
    memcpy(pDestSystem.m_EmitterPrtRotate, pSrcSystem.m_EmitterPrtRotate, len(RpPrtStdEmitterPrt2DRotate))
    memcpy(pDestSystem.m_EmitterUVAnim, pSrcSystem.m_EmitterUVAnim, len(SNtlPrtStdEmitterPrtUVAnim))

#------------------------------------------------------------------
#	FuncName	: CopySystem_Lightning
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CopySystem_PostEffect(self, pDestSystem, pSrcSystem) -> None:
    #RESOURCE_SYSTEMTYPE_POST_EFFECT
    CopySystem_Component(pDestSystem, pSrcSystem)

    memcpy(pDestSystem.m_EmitterStandard, pSrcSystem.m_EmitterStandard, len(SNtlPostEffectEmitterStandard))

    # SetEmitterDataFlag_ParticleSystem 에서 nEmitterDataFlag 가 assert 가 걸려 있기 때문에
    # 여기서 초기화를 하고 액션들을 다 복사한다음 다시 원래대로 세팅한다.
    nEmitterDataFlag = pDestSystem.m_nEmitterDataFlag
    pDestSystem.m_nEmitterDataFlag = 0

    if pSrcSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        SetEmitterDataFlag_PostEffectSystem(pDestSystem, rpPRTSTDEMITTERDATAFLAGPRTCOLOR, pSrcSystem)
    if pSrcSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        SetEmitterDataFlag_PostEffectSystem(pDestSystem, rpPRTADVEMITTERDATAFLAGMULTICOLOR, pSrcSystem)

    pDestSystem.m_nEmitterDataFlag = nEmitterDataFlag


#------------------------------------------------------------------
#	FuncName	: Save
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Save(self, strPathName) -> "RwBool":
    pFile = None
    fopen_s(pFile, strPathName, "wb")

    if pFile == None:
        szMsg = [0,]
        sprintf_s(szMsg, "[%s] File Is Can't Open to Save", strPathName)
        AfxMessageBox(szMsg)
        return False

    strFileHeader = EFFECT_FILE_HEADER
    fwrite(strFileHeader, strlen(EFFECT_FILE_HEADER), 1, pFile)

    nVersion = EFFECT_FILE_VERSION
    fwrite(nVersion, len(RwUInt32), 1, pFile)

    # ============================================================================
    # Spline Property
    # ============================================================================
    nSplineCount = m_mapSpline.size()
    fwrite(nSplineCount, len(RwInt32), 1, pFile)
    if nSplineCount > 0:
        for each(CNtlEffectSplinePath* pEffectSplinePath in m_svSplinePathProperty)
            length = strlen(pEffectSplinePath.GetName()) + 1
            fwrite(length, len(RwInt32), 1, pFile)
            fwrite(pEffectSplinePath.GetName(), len(RwChar), length, pFile)

            Save(pFile, pEffectSplinePath)

    # ============================================================================
    # Effect Property
    # ============================================================================
    NTL_ASSERTE(m_mapEffect.size() == m_svEffectProperty.size())
    nEffectCount = m_svEffectProperty.size()
    fwrite(nEffectCount, len(RwInt32), 1, pFile)
    if nEffectCount > 0:
        for each(CNtlResourceEffect* pResourceEffect in m_svEffectProperty)
            length = strlen(pResourceEffect.GetName()) + 1
            fwrite(length, len(RwInt32), 1, pFile)
            fwrite(pResourceEffect.GetName(), len(RwChar), length, pFile)

            Save(pFile, pResourceEffect)

    fclose(pFile)

    # ============================================================================
    # XML Save
    # ============================================================================
    strFileName = PATH_TREE_XML
    strFileName += GetFileNameFromPath(strPathName)
    strFileName.Replace("eff", "XML")
    pView = gGetEditLayer(EDIT_LAYER_EFFECT_EDIT)
    if not pView.SaveXMLTree(strFileName.GetBuffer(0)):
        AfxMessageBox("XML Tree File Save Fail!")

    m_bSave = False
    return True

#------------------------------------------------------------------
#	FuncName	: Save
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Save(self, pFile, pEffectSplinePath) -> "RwBool":
    fwrite(pEffectSplinePath.m_Info, len(CNtlEffectSplinePath.INFO), 1, pFile)

    nControlPointCount = pEffectSplinePath.m_Info.nControlCount
    fwrite(pEffectSplinePath.m_pControlPoint, len(SNTL_SPLINE_CONTROL_POINT), nControlPointCount, pFile)

    nTotalCurveCount = pEffectSplinePath.m_nTotalCurveCount
    fwrite(pEffectSplinePath.m_pCurveData, len(SNTL_SPLINE_CURVE_POINT), nTotalCurveCount, pFile)

    return True

#------------------------------------------------------------------
#	FuncName	: Save
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Save(self, pFile, pResourceEffect) -> "RwBool":
    nSystemCount = pResourceEffect.m_svResourceSystem.size()
    fwrite(nSystemCount, len(RwInt32), 1, pFile)
    if nSystemCount > 0:
        it: "CNtlResourceEffect.svdef_ResourceComponentSystem.iterator" = None
        for it in range(pResourceEffect.m_svResourceSystem.begin(), pResourceEffect.m_svResourceSystem.end()):
            nSystemType = (*it).GetSystemType()
            fwrite(nSystemType, len(RwInt32), 1, pFile)

            length = strlen((*it).GetSystemName()) + 1
            fwrite(length, len(RwInt32), 1, pFile)

            fwrite((*it).GetSystemName(), len(RwChar), length, pFile)

            match nSystemType:
                case CNtlResourceComponentSystem::
                    RESOURCE_SYSTEMTYPE_PARTICLE:
                        pass  # TODO(snake): port the rest of this
                Save(pFile, (*it))
                break
                case CNtlResourceComponentSystem::
                    RESOURCE_SYSTEMTYPE_MESH:
                        pass  # TODO(snake): port the rest of this
                Save(pFile, (*it))
                break
                case CNtlResourceComponentSystem::
                    RESOURCE_SYSTEMTYPE_BEAM:
                        pass  # TODO(snake): port the rest of this
                Save(pFile, (*it))
                break
                case CNtlResourceComponentSystem::
                    RESOURCE_SYSTEMTYPE_HURRICANE:
                        pass  # TODO(snake): port the rest of this
                Save(pFile, (*it))
                break
                case CNtlResourceComponentSystem::
                    RESOURCE_SYSTEMTYPE_LIGHTNING:
                        pass  # TODO(snake): port the rest of this
                Save(pFile, (*it))
                break
                case CNtlResourceComponentSystem::
                    RESOURCE_SYSTEMTYPE_DECAL:
                        pass  # TODO(snake): port the rest of this
                Save(pFile, (*it))
                break
                case CNtlResourceComponentSystem::
                    RESOURCE_SYSTEMTYPE_POST_EFFECT:
                        pass  # TODO(snake): port the rest of this
                Save(pFile, (*it))
                break
                case CNtlResourceComponentSystem::
                    RESOURCE_SYSTEMTYPE_LINE:
                        pass  # TODO(snake): port the rest of this
                Save(pFile, (*it))
                break
                case _:
                    NTL_ASSERTE(not "default")
                break

    # Sound Save
    fwrite(pResourceEffect.m_EffectSound, len(pResourceEffect.m_EffectSound), 1, pFile)
    # the file is saved as EFFECT_FILE_VERSION (>= 0x18), which the loader reads this value for
    fwrite(pResourceEffect.m_abyVersion18Value, len(pResourceEffect.m_abyVersion18Value), 1, pFile)

    # Bounding Sphere
    fwrite(pResourceEffect.m_EffectBoundingSphere, len(pResourceEffect.m_EffectBoundingSphere), 1, pFile)

    return True

#------------------------------------------------------------------
#	FuncName	: Save
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Save(self, pFile, pResourceSystem) -> "RwBool":
    fwrite(pResourceSystem.m_nEmitterDataFlag, len(RwUInt32), 1, pFile)

    fwrite(pResourceSystem.m_bSubSystem, len(RwBool), 1, pFile)

    fwrite(pResourceSystem.m_bEternity, len(RwBool), 1, pFile)
    fwrite(pResourceSystem.m_fStartTime, len(RwReal), 1, pFile)
    fwrite(pResourceSystem.m_fLifeTime, len(RwReal), 1, pFile)

    fwrite(pResourceSystem.m_nPathEmitterDataFlag, len(RwUInt32), 1, pFile)
    if pResourceSystem.m_nPathEmitterDataFlag == rpPRTADVEMITTERDATAFLAGSPLINEPATH:
        fwrite(pResourceSystem.m_EmitterPrtSplinePath, len(SNtlPrtEmitterSplinePath), 1, pFile)
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTFADEOUT):
        fwrite(pResourceSystem.m_EmitterPrtFadeOut, len(SNtlPrtStdEmitterPrtFadeOut), 1, pFile)
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES):
        fwrite(pResourceSystem.m_EmitterMultiTextures.time, len(RwReal), 1, pFile)
        fwrite(pResourceSystem.m_EmitterMultiTextures.bLoop, len(RwBool), 1, pFile)
        fwrite(pResourceSystem.m_EmitterMultiTextures.numTextures, len(RwUInt32), 1, pFile)
        if pResourceSystem.m_EmitterMultiTextures.numTextures > 0:
            for i in range(0, pResourceSystem.m_EmitterMultiTextures.numTextures):
                fwrite(pResourceSystem.m_EmitterMultiTextures.list[i].time, len(RwReal), 1, pFile)
                fwrite(pResourceSystem.m_EmitterMultiTextures.list[i].timeBias, len(RwReal), 1, pFile)

                Save(pFile, pResourceSystem.m_EmitterMultiTextures.list[i].strTexture)

    fwrite(pResourceSystem.m_bAlphaBlend, len(RwBool), 1, pFile)
    fwrite(pResourceSystem.m_nSrcBlend, len(RwBlendFunction), 1, pFile)
    fwrite(pResourceSystem.m_nDestBlend, len(RwBlendFunction), 1, pFile)

    fwrite(pResourceSystem.m_vPosition, len(RwV3d), 1, pFile)
    fwrite(pResourceSystem.m_vRotate, len(RwV3d), 1, pFile)

    fwrite(pResourceSystem.m_sGroundFlag, len(SGroundFlag), 1, pFile)
    fwrite(pResourceSystem.m_fBoundSphereRadius, len(RwReal), 1, pFile)
    # the file is saved as EFFECT_FILE_VERSION (>= 0x65), which the loader reads this value for
    fwrite(pResourceSystem.m_nVersion65Value, len(RwInt32), 1, pFile)

    return True

#------------------------------------------------------------------
#	FuncName	: Save
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Save(self, pFile, pResourceSystem) -> "RwBool":
    Save(pFile, pResourceSystem)

    fwrite(pResourceSystem.m_nPointEmitterDataFlag, len(RwUInt32), 1, pFile)

    fwrite(pResourceSystem.m_nParticleBatchMaxCount, len(RwInt32), 1, pFile)

    Save(pFile, pResourceSystem.m_strSubSystem)

    Save(pFile, pResourceSystem.m_strTextureName)

    WriteEmitterStandard(pFile, pResourceSystem.m_EmitterStandard)

    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        fwrite(pResourceSystem.m_EmitterPrtCol, len(RpPrtStdEmitterPrtColor), 1, pFile)
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS):
        fwrite(pResourceSystem.m_EmitterPrtTexCoords, len(RpPrtStdEmitterPrtTexCoords), 1, pFile)
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        fwrite(pResourceSystem.m_EmitterPrtRotate, len(RpPrtStdEmitterPrt2DRotate), 1, pFile)
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        fwrite(pResourceSystem.m_EmitterPrtSize, len(RpPrtStdEmitterPrtSize), 1, pFile)
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTMATRIX):
        fwrite(pResourceSystem.m_EmitterPrtMatrix, len(RpPrtStdEmitterPrtMatrix), 1, pFile)
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTHURRICANE):
        fwrite(pResourceSystem.m_EmitterPrtHurricane, len(SNtlPrtStdEmitterPrtHurricane), 1, pFile)
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTORBITPOINT):
        fwrite(pResourceSystem.m_EmitterPrtOrbitPoint, len(SNtlPrtStdEmitterPrtOrbitPoint), 1, pFile)


    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGPRTEMITTER):
        WritePrtEmitterEmitter(pFile, pResourceSystem.m_PrtEmitterEmitter)

    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        fwrite(pResourceSystem.m_EmitterPrtMultiCol.numCol, len(RwUInt32), 1, pFile)
        if pResourceSystem.m_EmitterPrtMultiCol.numCol > 0:
            fwrite(pResourceSystem.m_EmitterPrtMultiCol.list, len(RpPrtAdvEmtPrtColorItem), pResourceSystem.m_EmitterPrtMultiCol.numCol, pFile)
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXCOORDS):
        fwrite(pResourceSystem.m_EmitterPrtMultiTexCoords.numTex, len(RwUInt32), 1, pFile)
        if pResourceSystem.m_EmitterPrtMultiTexCoords.numTex > 0:
            fwrite(pResourceSystem.m_EmitterPrtMultiTexCoords.list, len(RpPrtAdvEmtPrtTexCoordsItem), pResourceSystem.m_EmitterPrtMultiTexCoords.numTex, pFile)
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        fwrite(pResourceSystem.m_EmitterPrtMultiSize.numSize, len(RwUInt32), 1, pFile)
        if pResourceSystem.m_EmitterPrtMultiSize.numSize > 0:
            fwrite(pResourceSystem.m_EmitterPrtMultiSize.list, len(RpPrtAdvEmtPrtSizeItem), pResourceSystem.m_EmitterPrtMultiSize.numSize, pFile)

    match pResourceSystem.m_nPointEmitterDataFlag:
        case rpPRTADVEMITTERDATAFLAGPOINTLIST:
            fwrite(pResourceSystem.m_EmitterPtList.useDirection, len(RwBool), 1, pFile)
            fwrite(pResourceSystem.m_EmitterPtList.numPoint, len(RwUInt32), 1, pFile)
            if pResourceSystem.m_EmitterPtList.numPoint > 0:
                fwrite(pResourceSystem.m_EmitterPtList.pointList, len(RwV3d), pResourceSystem.m_EmitterPtList.numPoint, pFile)
                fwrite(pResourceSystem.m_EmitterPtList.directionList, len(RwV3d), pResourceSystem.m_EmitterPtList.numPoint, pFile)
        break
        case rpPRTADVEMITTERDATAFLAGCIRCLE:
            fwrite(pResourceSystem.m_EmitterPtrCircle, len(RpPrtAdvCircleEmitter), 1, pFile)
        break
        case rpPRTADVEMITTERDATAFLAGSPHERE:
            fwrite(pResourceSystem.m_EmitterPtrSphere, len(RpPrtAdvSphereEmitter), 1, pFile)
        break

    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGTRAIL):
        fwrite(pResourceSystem.m_EmitterTrail, len(SNtlPrtStdEmitterTrail), 1, pFile)
        fwrite(pResourceSystem.m_abyTrailExtra, len(pResourceSystem.m_abyTrailExtra), 1, pFile)

    if pResourceSystem.IsEmitterDataFlag(NTLrpPRTSTDEMITTERDATAFLAGPRTZWRITE):
        fwrite(pResourceSystem.m_fDepthBias, len(RwReal), 1, pFile)

    return True

#------------------------------------------------------------------
#	FuncName	: Save
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Save(self, pFile, pResourceSystem) -> "RwBool":
    Save(pFile, pResourceSystem)

    Save(pFile, pResourceSystem.m_strMeshFileName)

    Save(pFile, pResourceSystem.m_strAniFileName)

    Save(pFile, pResourceSystem.m_strUvFileName)

    fwrite(pResourceSystem.m_EmitterStandard, len(SNtlMeshEmitterStandard), 1, pFile)

    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        fwrite(pResourceSystem.m_EmitterPrtCol, len(RpPrtStdEmitterPrtColor), 1, pFile)

    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        fwrite(pResourceSystem.m_EmitterPrtRotate, len(SNtlPrtStdEmitterPrtRotate), 1, pFile)

    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        fwrite(pResourceSystem.m_EmitterPrtSize, len(SNtlPrtStdEmitterPrtSize), 1, pFile)

    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        fwrite(pResourceSystem.m_EmitterPrtMultiCol.numCol, len(RwUInt32), 1, pFile)
        if pResourceSystem.m_EmitterPrtMultiCol.numCol > 0:
            fwrite(pResourceSystem.m_EmitterPrtMultiCol.list, len(RpPrtAdvEmtPrtColorItem), pResourceSystem.m_EmitterPrtMultiCol.numCol, pFile)
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        fwrite(pResourceSystem.m_EmitterPrtMultiSize.numSize, len(RwUInt32), 1, pFile)
        if pResourceSystem.m_EmitterPrtMultiSize.numSize > 0:
            fwrite(pResourceSystem.m_EmitterPrtMultiSize.list, len(SNtlAdvEmtPrtSizeItem), pResourceSystem.m_EmitterPrtMultiSize.numSize, pFile)
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTIROTATE):
        fwrite(pResourceSystem.m_EmitterPrtMultiRotate.numRotate, len(RwUInt32), 1, pFile)
        if pResourceSystem.m_EmitterPrtMultiRotate.numRotate > 0:
            fwrite(pResourceSystem.m_EmitterPrtMultiRotate.list, len(SNtlAdvEmtPrtRotateItem), pResourceSystem.m_EmitterPrtMultiRotate.numRotate, pFile)

    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTFINISH):
        fwrite(pResourceSystem.m_EmitterPrtFinish, len(SNtlPrtStdEmitterPrtFinish), 1, pFile)

    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGTRAIL):
        fwrite(pResourceSystem.m_EmitterTrail, len(SNtlPrtStdEmitterTrail), 1, pFile)
        fwrite(pResourceSystem.m_abyTrailExtra, len(pResourceSystem.m_abyTrailExtra), 1, pFile)

    return True

#------------------------------------------------------------------
#	FuncName	: Save
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Save(self, pFile, pResourceSystem) -> "RwBool":
    Save(pFile, pResourceSystem)

    Save(pFile, pResourceSystem.m_strTextureName)

    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        fwrite(pResourceSystem.m_EmitterPrtCol, len(RpPrtStdEmitterPrtColor), 1, pFile)

    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        fwrite(pResourceSystem.m_EmitterPrtSize, len(SNtlPrtStdEmitterPrtSize), 1, pFile)

    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        fwrite(pResourceSystem.m_EmitterPrtMultiCol.numCol, len(RwUInt32), 1, pFile)
        if pResourceSystem.m_EmitterPrtMultiCol.numCol > 0:
            fwrite(pResourceSystem.m_EmitterPrtMultiCol.list, len(RpPrtAdvEmtPrtColorItem), pResourceSystem.m_EmitterPrtMultiCol.numCol, pFile)
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        fwrite(pResourceSystem.m_EmitterPrtMultiSize.numSize, len(RwUInt32), 1, pFile)
        if pResourceSystem.m_EmitterPrtMultiSize.numSize > 0:
            fwrite(pResourceSystem.m_EmitterPrtMultiSize.list, len(SNtlAdvEmtPrtSizeItem), pResourceSystem.m_EmitterPrtMultiSize.numSize, pFile)

    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTFINISH):
        fwrite(pResourceSystem.m_EmitterPrtFinish, len(SNtlPrtStdEmitterPrtFinish), 1, pFile)

    return True

#------------------------------------------------------------------
#	FuncName	: Save
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Save(self, pFile, pResourceSystem) -> "RwBool":
    Save(pFile, pResourceSystem)

    fwrite(pResourceSystem.m_EmitterStandard, len(SNtlBeamEmitterStandard), 1, pFile)
    return True

#------------------------------------------------------------------
#	FuncName	: Save
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Save(self, pFile, pResourceSystem) -> "RwBool":
    Save(pFile, pResourceSystem)

    fwrite(pResourceSystem.m_EmitterStandard, len(SNtlHurricaneEmitterStandard), 1, pFile)
    return True

#------------------------------------------------------------------
#	FuncName	: Save
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Save(self, pFile, pResourceSystem) -> "RwBool":
    Save(pFile, pResourceSystem)

    fwrite(pResourceSystem.m_EmitterStandard, len(SNtlLightningEmitterStandard), 1, pFile)
    return True

#------------------------------------------------------------------
#	FuncName	: Save
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Save(self, pFile, pResourceSystem) -> "RwBool":
    Save(pFile, pResourceSystem)

    fwrite(pResourceSystem.m_EmitterStandard, len(SNtlDecalEmitterStandard), 1, pFile)
    fwrite(pResourceSystem.m_EmitterPrtRotate, len(RpPrtStdEmitterPrt2DRotate), 1, pFile)
    fwrite(pResourceSystem.m_EmitterUVAnim, len(SNtlPrtStdEmitterPrtUVAnim), 1, pFile)
    return True

#------------------------------------------------------------------
#	FuncName	: Save
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Save(self, pFile, pResourceSystem) -> "RwBool":
    Save(pFile, pResourceSystem)

    Save(pFile, pResourceSystem.m_strTextureName)

    fwrite(pResourceSystem.m_EmitterStandard, len(SNtlPostEffectEmitterStandard), 1, pFile)

    # Color Emitter
    if pResourceSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        fwrite(pResourceSystem.m_EmitterPrtCol, len(RpPrtStdEmitterPrtColor), 1, pFile)

    # Multi Color Emitter
    if pResourceSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        fwrite(pResourceSystem.m_EmitterPrtMultiCol.offsetTime, len(RwUInt32), 1, pFile)
        fwrite(pResourceSystem.m_EmitterPrtMultiCol.offsetStartCol, len(RwUInt32), 1, pFile)
        fwrite(pResourceSystem.m_EmitterPrtMultiCol.offsetDeltaCol, len(RwUInt32), 1, pFile)
        fwrite(pResourceSystem.m_EmitterPrtMultiCol.numCol, len(RwUInt32), 1, pFile)
        if pResourceSystem.m_EmitterPrtMultiCol.numCol > 0:
            fwrite(pResourceSystem.m_EmitterPrtMultiCol.list, len(RpPrtAdvEmtPrtColorItem), pResourceSystem.m_EmitterPrtMultiCol.numCol, pFile)

    return True

def Save(self, pFile, pResourceLineSystem) -> "RwBool":
    Save(pFile, pResourceLineSystem)

    fwrite(pResourceLineSystem.m_EmitterStandard, len(SNtlLineEmitterStandard), 1, pFile)

    if pResourceLineSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGSPHERE):
        fwrite(pResourceLineSystem.m_EmitterSphere, len(SNtlPrtStdEmitterPrtSphere), 1, pFile)

    if pResourceLineSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        fwrite(pResourceLineSystem.m_EmitterPrtRotate, len(SNtlPrtStdEmitterPrtRotate), 1, pFile)

    if pResourceLineSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTIROTATE):
        fwrite(pResourceLineSystem.m_EmitterPrtMultiRotate.numRotate, len(RwUInt32), 1, pFile)
        if pResourceLineSystem.m_EmitterPrtMultiRotate.numRotate > 0:
            fwrite(pResourceLineSystem.m_EmitterPrtMultiRotate.list, len(SNtlAdvEmtPrtRotateItem), pResourceLineSystem.m_EmitterPrtMultiRotate.numRotate, pFile)

    return True
#------------------------------------------------------------------
#	FuncName	: Save
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Save(self, pFile, string) -> "RwBool":
    length: "RwInt32" = None
    if string.empty():
        length = 0
        fwrite(length, len(RwInt32), 1, pFile)
    else:
        length = string.size() + 1
        fwrite(length, len(RwInt32), 1, pFile)
        fwrite(string.c_str(), len(RwChar), length, pFile)
    return True


#------------------------------------------------------------------
#	FuncName	: Load
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Load(self, strPathName) -> "RwBool":
    return CNtlPLPropertyContainer.LoadEffect(strPathName)

    # 이펙트 사용 메모리를 파일에 출력한다.
    #OutputUsedMemory();

def LoadSerialize(self, bEncrypt=False*/, szCryptPassword=None*/) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    return CNtlPLPropertyContainer.LoadSerialize(bEncrypt, szCryptPassword)  # by daneos

    if not LoadNtlWorld(""):
        NTL_ASSERTFAIL("Load World Fail")
        NTL_RETURN(False)

    if not LoadWater(".\\script\\waterproperty.xml"):
        NTL_ASSERTFAIL("Load Water Fail")
        NTL_RETURN(False)

    if not LoadShoreLine(".\\script\\ShoreLineProp.xml"):
        NTL_ASSERTFAIL("Load ShoreLine Fail")
        NTL_RETURN(False)

    NTL_RETURN(True)


#------------------------------------------------------------------
#	FuncName	: Sort
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Sort(self, bSequence) -> None:
    m_bSave = True

    m_svEffectProperty.clear()

    it: "MapProp.iterator" = None
    for it in range(m_mapEffect.begin(), m_mapEffect.end()):
        pProp = (*it).second

        jt: "svdef_Property.iterator" = None
        for jt in range(m_svEffectProperty.begin(), m_svEffectProperty.end()):
            if bSequence:
                if Sort((*jt).GetName(), pProp.GetName()) == -1:
                    break
            else:
                if Sort((*jt).GetName(), pProp.GetName()) == 1:
                    break
        m_svEffectProperty.insert(jt, pProp)

def Sort(self, strSrc_In, strDest_In) -> "RwInt32":
    RwChar strSrc[MAX_PATH], strDest[MAX_PATH]
    strcpy(strSrc, strSrc_In)
    strcpy(strDest, strDest_In)

    strlwr(strSrc)
    strlwr(strDest)

    nLength = strlen(strSrc) < strlen(strDest) ? strlen(strSrc) : strlen(strDest)
    for i in range(0, nLength):
        if strSrc[i] < strDest[i]:
            return 1
        elif strSrc[i] > strDest[i]:
            return -1
    if strlen(strSrc) < strlen(strDest):
        return 1
    elif strlen(strSrc) > strlen(strDest):
        return -1

    return 0

def FindProperty(self, strName) -> "CNtlResourceEffect":
    for each(CNtlPLProperty* pProperty in m_svEffectProperty)
        if strcmp(pProperty.GetName(), strName) == 0:
            return pProperty

    return None

def OutputUsedMemory(self) -> None:
    CFile file("EffectUsedMemoryList.txt", CFile.modeCreate | CFile.modeWrite)
    szBuf = [0,]
    nCount = 0

    for each(CNtlPLProperty* pProperty in m_svEffectProperty)
        nCount += 1
        pEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pProperty.GetName())
        if pEffect.GetMemoryUseSize() >= 1024 * 1024:
            sprintf_s(szBuf, "%d. %s\t\t\t\t %dKb       --- is Big Memory Used!!\r\n", nCount, pProperty.GetName(), pEffect.GetMemoryUseSize() / 1024)
        else:
            sprintf_s(szBuf, "%d. %s\t\t\t\t %dKb\r\n", nCount, pProperty.GetName(), pEffect.GetMemoryUseSize() / 1024)

        GetSceneManager().DeleteEntity(pEffect)

        file.Write(szBuf, strlen(szBuf))

    file.Close()
