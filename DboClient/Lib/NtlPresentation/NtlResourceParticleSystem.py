# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlResourceParticleSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlResourceParticleSystem.cpp` (519 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlResourceParticleSystem.cpp
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	占쏙옙 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ..ntlresourceparticlesystem import *  # noqa: F403 (it is fine)

from NtlResourceEffect import *  # noqa: F403 (it is fine)

from NtlEffectDefine import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

def __init__(self, strName):
    m_nSystemType = RESOURCE_SYSTEMTYPE_PARTICLE

    m_nPointEmitterDataFlag = 0

    m_nParticleBatchMaxCount = 72

    memset(m_EmitterStandard, 0, len(RpPrtStdEmitterStandard))

    memset(m_PrtEmitterEmitter, 0, len(RpPrtAdvPrtEmitterEmitter))

    memset(m_EmitterPrtCol, 0, len(RpPrtStdEmitterPrtColor))
    memset(m_EmitterPrtTexCoords, 0, len(RpPrtStdEmitterPrtTexCoords))
    memset(m_EmitterPrtRotate, 0, len(RpPrtStdEmitterPrt2DRotate))
    memset(m_EmitterPrtSize, 0, len(RpPrtStdEmitterPrtSize))
    memset(m_EmitterPrtMatrix, 0, len(RpPrtStdEmitterPrtMatrix))

    memset(m_EmitterPrtOrbitPoint, 0, len(SNtlPrtStdEmitterPrtOrbitPoint))
    memset(m_EmitterPrtHurricane, 0, len(SNtlPrtStdEmitterPrtHurricane))

    memset(m_EmitterPrtMultiCol, 0, len(RpPrtAdvPrtMultiColorEmitter))
    memset(m_EmitterPrtMultiSize, 0, len(RpPrtAdvPrtMultiSizeEmitter))
    memset(m_EmitterPrtMultiTexCoords, 0, len(RpPrtAdvEmtPrtMultiTexCoords))

    memset(m_EmitterPtList, 0, len(RpPrtAdvPointListEmitter))
    memset(m_EmitterPtrSphere, 0, len(RpPrtAdvSphereEmitter))
    memset(m_EmitterPtrCircle, 0, len(RpPrtAdvCircleEmitter))

    m_fDepthBias = 0.0

def __del__(self):
    Destroy()

#------------------------------------------------------------------
#	FuncName	: Destroy
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Destroy(self) -> None:
    if m_EmitterPtList.pointList != None:
        NTL_ARRAY_DELETE(m_EmitterPtList.pointList)
        m_EmitterPtList.pointList = None
    if m_EmitterPtList.directionList != None:
        NTL_ARRAY_DELETE(m_EmitterPtList.directionList)
        m_EmitterPtList.directionList = None

    if m_EmitterPrtMultiCol.list != None:
        NTL_ARRAY_DELETE(m_EmitterPrtMultiCol.list)
        m_EmitterPrtMultiCol.list = None
    if m_EmitterPrtMultiSize.list != None:
        NTL_ARRAY_DELETE(m_EmitterPrtMultiSize.list)
        m_EmitterPrtMultiSize.list = None
    if m_EmitterPrtMultiTexCoords.list != None:
        NTL_ARRAY_DELETE(m_EmitterPrtMultiTexCoords.list)
        m_EmitterPrtMultiTexCoords.list = None

#------------------------------------------------------------------
#	FuncName	: GetEmitterDataFlag
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetEmitterDataFlag(self) -> "RwInt32":
    #
    # #define rpPRTSTDEMITTERDATAFLAGSTANDARD                     0x00000001
    # #define rpPRTSTDEMITTERDATAFLAGPRTCOLOR                     0x00000002
    # #define rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS                 0x00000004
    # #define rpPRTSTDEMITTERDATAFLAGPRT2DROTATE                  0x00000008
    # #define rpPRTSTDEMITTERDATAFLAGPRTSIZE                      0x00000010
    # #define rpPRTSTDEMITTERDATAFLAGPTANK                        0x00000020
    # #define rpPRTSTDEMITTERDATAFLAGPRTMATRIX                    0x00000040
    #
    # #define rpPRTADVEMITTERDATAFLAGPRTEMITTER                 0x00000100
    # #define rpPRTADVEMITTERDATAFLAGMULTICOLOR                 0x00000200
    # #define rpPRTADVEMITTERDATAFLAGMULTITEXCOORDS             0x00000400
    # #define rpPRTADVEMITTERDATAFLAGMULTITEXCOORDSSTEP         0x00000800
    # #define rpPRTADVEMITTERDATAFLAGMULTISIZE                  0x00001000
    #
    # #define rpPRTADVEMITTERDATAFLAGPOINTLIST                 0x00010000
    # #define rpPRTADVEMITTERDATAFLAGCIRCLE                    0x00020000
    # #define rpPRTADVEMITTERDATAFLAGSPHERE                    0x00030000
    #
    nEmitterDataFlag = rpPRTSTDEMITTERDATAFLAGSTANDARD | rpPRTSTDEMITTERDATAFLAGPTANK
    nEmitterDataFlag |= (m_nEmitterDataFlag | m_nPointEmitterDataFlag)

    if m_strSubSystem.empty():
        nEmitterDataFlag &= ~rpPRTADVEMITTERDATAFLAGPRTEMITTER

    return nEmitterDataFlag

#------------------------------------------------------------------
#	FuncName	: GetParticleDataFlag
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetParticleDataFlag(self) -> "RwInt32":
    nParticleDataFlag = rpPRTSTDPARTICLEDATAFLAGSTANDARD | rpPRTSTDPARTICLEDATAFLAGVELOCITY

    if m_nEmitterDataFlag & rpPRTSTDEMITTERDATAFLAGPRTCOLOR:
        nParticleDataFlag |= rpPRTSTDPARTICLEDATAFLAGCOLOR
    if m_nEmitterDataFlag & rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS:
        nParticleDataFlag |= rpPRTSTDPARTICLEDATAFLAGTEXCOORDS
    if m_nEmitterDataFlag & rpPRTSTDEMITTERDATAFLAGPRT2DROTATE:
        nParticleDataFlag |= rpPRTSTDPARTICLEDATAFLAG2DROTATE
    if m_nEmitterDataFlag & rpPRTSTDEMITTERDATAFLAGPRTSIZE:
        nParticleDataFlag |= rpPRTSTDPARTICLEDATAFLAGSIZE
    if m_nEmitterDataFlag & rpPRTSTDEMITTERDATAFLAGPRTMATRIX:
        nParticleDataFlag |= rpPRTSTDPARTICLEDATAFLAGMATRIX

    if m_nEmitterDataFlag & rpPRTADVEMITTERDATAFLAGPRTEMITTER and not m_strSubSystem.empty():
        nParticleDataFlag |= rpPRTADVPARTICLEDATAFLAGPRTEMITTER
    if m_nEmitterDataFlag & rpPRTADVEMITTERDATAFLAGMULTICOLOR:
        nParticleDataFlag |= rpPRTADVPARTICLEDATAFLAGMULTICOLOR
    if m_nEmitterDataFlag & rpPRTADVEMITTERDATAFLAGMULTITEXCOORDS:
        nParticleDataFlag |= rpPRTADVPARTICLEDATAFLAGMULTITEXCOORDS
    if m_nEmitterDataFlag & rpPRTADVEMITTERDATAFLAGMULTITEXCOORDSSTEP:
        nParticleDataFlag |= rpPRTADVPARTICLEDATAFLAGMULTITEXCOORDSSTEP
    if m_nEmitterDataFlag & rpPRTADVEMITTERDATAFLAGMULTISIZE:
        nParticleDataFlag |= rpPRTADVPARTICLEDATAFLAGMULTISIZE

    return nParticleDataFlag

#------------------------------------------------------------------
#	FuncName	: CreateParticleClass
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CreateParticleClass(self, pEmitterClass, pParticleClass) -> "RwBool":
    ParamBlock: "RpPrtAdvParamBlock" = None
    if IsPointEmitterDataFlag(rpPRTADVEMITTERDATAFLAGPOINTLIST):
        ParamBlock.pointList.haveDirection = m_EmitterPtList.useDirection
        ParamBlock.pointList.numPoint = m_EmitterPtList.numPoint
    if IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        ParamBlock.colorFrames.numFrames = m_EmitterPrtMultiCol.numCol
    if IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        ParamBlock.sizeFrames.numFrames = m_EmitterPrtMultiSize.numSize
    if IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXCOORDS):
        ParamBlock.texFrames.numFrames = m_EmitterPrtMultiTexCoords.numTex

    pEmitterClass = RpPrtAdvEClassStdCreate(GetEmitterDataFlag(), ParamBlock)
    if None == pEmitterClass:
        return False

    pParticleClass = RpPrtAdvPClassStdCreate(GetParticleDataFlag(), ParamBlock)
    if None == pParticleClass:
        return False
    return True


#------------------------------------------------------------------
#	FuncName	: ResourceDataCopy
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def ResourceDataCopy(self, pEmitterClass, pEmitter) -> "RwBool":
    #
    # #define rpPRTSTDPROPERTYCODEEMITTER                                 0
    # #define rpPRTSTDPROPERTYCODEEMITTERSTANDARD                         1
    # #define rpPRTSTDPROPERTYCODEEMITTERPRTCOLOR                         2
    # #define rpPRTSTDPROPERTYCODEEMITTERPRTTEXCOORDS                     3
    # #define rpPRTSTDPROPERTYCODEEMITTERPRT2DROTATE                      4
    # #define rpPRTSTDPROPERTYCODEEMITTERPRTSIZE                          5
    # #define rpPRTSTDPROPERTYCODEEMITTERPTANK                            6
    # #define rpPRTSTDPROPERTYCODEEMITTERPRTVELOCITY                      7
    # #define rpPRTSTDPROPERTYCODEEMITTERPRTMATRIX                        8
    # #define rpPRTSTDEMITTERPROPERTYCOUNT                                9
    #
    # #define RPPRTADVPROPERTYCODE(_code)                   ((0x01 << 24) | (_code))
    # #define rpPRTADVPROPERTYCODEEMITTERPRTCHAIN              RPPRTADVPROPERTYCODE(0)
    # #define rpPRTADVPROPERTYCODEEMITTERPRTEMITTER            RPPRTADVPROPERTYCODE(1)
    # #define rpPRTADVPROPERTYCODEEMITTERPRTMULTICOLOR         RPPRTADVPROPERTYCODE(2)
    # #define rpPRTADVPROPERTYCODEEMITTERPRTMULTITEXCOORDS     RPPRTADVPROPERTYCODE(3)
    # #define rpPRTADVPROPERTYCODEEMITTERPRTMULTITEXCOORDSSTEP RPPRTADVPROPERTYCODE(4)
    # #define rpPRTADVPROPERTYCODEEMITTERPRTMULTISIZE          RPPRTADVPROPERTYCODE(5)
    # #define rpPRTADVPROPERTYCODEEMITTERPOINTLIST             RPPRTADVPROPERTYCODE(6)
    # #define rpPRTADVPROPERTYCODEEMITTERCIRCLE                RPPRTADVPROPERTYCODE(7)
    # #define rpPRTADVPROPERTYCODEEMITTERSPHERE                RPPRTADVPROPERTYCODE(8)

    nOffset: "RwInt32" = None
    # Color
    if IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        nOffset = RpPrtStdPropTabGetPropOffset(pEmitterClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRTCOLOR)
        emtPrtCol = ((pEmitter) + nOffset)
        memcpy(emtPrtCol, m_EmitterPrtCol, len(RpPrtStdEmitterPrtColor))
    # TexCoords
    if IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS):
        nOffset = RpPrtStdPropTabGetPropOffset(pEmitterClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRTTEXCOORDS)
        emtPrtTexCoords = ((pEmitter) + nOffset)
        memcpy(emtPrtTexCoords, m_EmitterPrtTexCoords, len(RpPrtStdEmitterPrtTexCoords))
    # 2DRotate
    if IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        nOffset = RpPrtStdPropTabGetPropOffset(pEmitterClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRT2DROTATE)
        emtPrt2DRotate = ((pEmitter) + nOffset)
        memcpy(emtPrt2DRotate, m_EmitterPrtRotate, len(RpPrtStdEmitterPrt2DRotate))
    # Size
    if IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        nOffset = RpPrtStdPropTabGetPropOffset(pEmitterClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRTSIZE)
        emtPtrSize = ((pEmitter) + nOffset)
        memcpy(emtPtrSize, m_EmitterPrtSize, len(RpPrtStdEmitterPrtSize))
    # Matrix
    if IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTMATRIX):
        nOffset = RpPrtStdPropTabGetPropOffset(pEmitterClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRTMATRIX)
        emtPtrMatrix = ((pEmitter) + nOffset)
        memcpy(emtPtrMatrix, m_EmitterPrtMatrix, len(RpPrtStdEmitterPrtMatrix))

    # Emitter Emitter
    if IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGPRTEMITTER) and not m_strSubSystem.empty():
        nOffset = RpPrtStdPropTabGetPropOffset(pEmitterClass.propTab, rpPRTADVPROPERTYCODEEMITTERPRTEMITTER)
        subEmitterControl = ((pEmitter) + nOffset)
        memcpy(subEmitterControl, m_PrtEmitterEmitter, len(RpPrtAdvPrtEmitterEmitter))
    # Multi Color
    if IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        nOffset = RpPrtStdPropTabGetPropOffset(pEmitterClass.propTab, rpPRTADVPROPERTYCODEEMITTERPRTMULTICOLOR)
        emtPrtMultiCol = ((pEmitter) + nOffset)
        emtPrtMultiCol.numCol = m_EmitterPrtMultiCol.numCol
        memcpy(emtPrtMultiCol.list, m_EmitterPrtMultiCol.list, len(RpPrtAdvEmtPrtColorItem) * emtPrtMultiCol.numCol)
    # Multi TexCoords
    if IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXCOORDS):
        nOffset = RpPrtStdPropTabGetPropOffset(pEmitterClass.propTab, rpPRTADVPROPERTYCODEEMITTERPRTMULTITEXCOORDS)
        emtPrtMultiTexCoords = ((pEmitter) + nOffset)
        emtPrtMultiTexCoords.numTex = m_EmitterPrtMultiTexCoords.numTex
        memcpy(emtPrtMultiTexCoords.list, m_EmitterPrtMultiTexCoords.list, len(RpPrtAdvEmtPrtTexCoordsItem) * emtPrtMultiTexCoords.numTex)
    # Multi Size
    if IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        nOffset = RpPrtStdPropTabGetPropOffset(pEmitterClass.propTab, rpPRTADVPROPERTYCODEEMITTERPRTMULTISIZE)
        emtPrtMultiSize = ((pEmitter) + nOffset)
        emtPrtMultiSize.numSize = m_EmitterPrtMultiSize.numSize
        memcpy(emtPrtMultiSize.list, m_EmitterPrtMultiSize.list, len(RpPrtAdvEmtPrtSizeItem) * emtPrtMultiSize.numSize)
    match m_nPointEmitterDataFlag:
        case rpPRTADVEMITTERDATAFLAGPOINTLIST:
            nOffset = RpPrtStdPropTabGetPropOffset(pEmitterClass.propTab, rpPRTADVPROPERTYCODEEMITTERPOINTLIST)
            emtPtList = ((pEmitter) + nOffset)
            emtPtList.numPoint = m_EmitterPtList.numPoint
            emtPtList.random = m_EmitterPtList.random
            emtPtList.useDirection = m_EmitterPtList.useDirection
            memcpy(emtPtList.pointList, m_EmitterPtList.pointList, len(RwV3d) * emtPtList.numPoint)
            if emtPtList.useDirection:
                memcpy(emtPtList.directionList, m_EmitterPtList.directionList, len(RwV3d) * emtPtList.numPoint)
        break
        case rpPRTADVEMITTERDATAFLAGCIRCLE:
            nOffset = RpPrtStdPropTabGetPropOffset(pEmitterClass.propTab, rpPRTADVPROPERTYCODEEMITTERCIRCLE)
            emtPtrCircle = ((pEmitter) + nOffset)
            memcpy(emtPtrCircle, m_EmitterPtrCircle, len(RpPrtAdvCircleEmitter))
        break
        case rpPRTADVEMITTERDATAFLAGSPHERE:
            nOffset = RpPrtStdPropTabGetPropOffset(pEmitterClass.propTab, rpPRTADVPROPERTYCODEEMITTERSPHERE)
            emtPtrSphere = ((pEmitter) + nOffset)
            memcpy(emtPtrSphere, m_EmitterPtrSphere, len(RpPrtAdvSphereEmitter))
        break
    return True


#------------------------------------------------------------------
#	FuncName	: Load
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Load(self, pFile) -> "RwBool":
    CNtlResourceComponentSystem.Load(pFile)

    fread(m_nPointEmitterDataFlag, len(RwUInt32), 1, pFile)

    fread(m_nParticleBatchMaxCount, len(RwInt32), 1, pFile)

    CNtlResourceComponentSystem.Load(pFile, m_strSubSystem)

    CNtlResourceComponentSystem.Load(pFile, m_strTextureName)

    # NOTE: RpPrtStdEmitterStandard has pointers (RwTexture*, RwMatrix*) which are
    # 8 bytes on x64 vs 4 bytes on x86. Read each field individually to stay compatible
    # with x86-saved .eff files.
    if True:  # scoped block (python does not have those, so here is an if)
        RwInt32 __seed; fread(__seed, len(RwInt32), 1, pFile); m_EmitterStandard.seed = __seed
        RwInt32 __maxPrt; fread(__maxPrt, len(RwInt32), 1, pFile); m_EmitterStandard.maxPrt = __maxPrt
        fread(m_EmitterStandard.currTime, len(RwReal), 2, pFile)  # currTime, prevTime
        fread(m_EmitterStandard.force, len(RwV3d), 1, pFile)
        fread(m_EmitterStandard.emtPos, len(RwV3d), 1, pFile)
        fread(m_EmitterStandard.emtSize, len(RwV3d), 1, pFile)
        fread(m_EmitterStandard.emtEmitGap, len(RwReal), 1, pFile)
        fread(m_EmitterStandard.emtEmitGapBias, len(RwReal), 1, pFile)
        fread(m_EmitterStandard.emtPrevEmitTime, len(RwReal), 1, pFile)
        fread(m_EmitterStandard.emtEmitTime, len(RwReal), 1, pFile)
        RwInt32 __emtPrtEmit; fread(__emtPrtEmit, len(RwInt32), 1, pFile); m_EmitterStandard.emtPrtEmit = __emtPrtEmit
        RwInt32 __emtPrtEmitBias; fread(__emtPrtEmitBias, len(RwInt32), 1, pFile); m_EmitterStandard.emtPrtEmitBias = __emtPrtEmitBias
        fread(m_EmitterStandard.prtInitVel, len(RwReal), 2, pFile)  # prtInitVel, prtInitVelBias
        fread(m_EmitterStandard.prtLife, len(RwReal), 2, pFile)  # prtLife, prtLifeBias
        fread(m_EmitterStandard.prtInitDir, len(RwV3d), 2, pFile)  # prtInitDir, prtInitDirBias
        fread(m_EmitterStandard.prtSize, len(RwV2d), 1, pFile)
        fread(m_EmitterStandard.prtColor, len(RwRGBA), 1, pFile)
        fread(m_EmitterStandard.prtDelta2DRotate, len(RwReal), 1, pFile)
        fread(m_EmitterStandard.prtUV, len(RwTexCoords), 4, pFile)
        # Skip the x86 pointer fields (2 * 4 bytes) that were saved in the file
        __dummy = [None] * 2  # was RwUInt32[2]
        fread(__dummy, len(RwUInt32), 2, pFile)

    if IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        fread(m_EmitterPrtCol, len(RpPrtStdEmitterPrtColor), 1, pFile)

    if IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS):
        fread(m_EmitterPrtTexCoords, len(RpPrtStdEmitterPrtTexCoords), 1, pFile)
    if IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        fread(m_EmitterPrtRotate, len(RpPrtStdEmitterPrt2DRotate), 1, pFile)
    if IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        fread(m_EmitterPrtSize, len(RpPrtStdEmitterPrtSize), 1, pFile)
    if IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTMATRIX):
        fread(m_EmitterPrtMatrix, len(RpPrtStdEmitterPrtMatrix), 1, pFile)
    if IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTHURRICANE):
        fread(m_EmitterPrtHurricane, len(SNtlPrtStdEmitterPrtHurricane), 1, pFile)

    if IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTORBITPOINT):
        fread(m_EmitterPrtOrbitPoint, len(SNtlPrtStdEmitterPrtOrbitPoint), 1, pFile)


    if IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGPRTEMITTER):
        # NOTE: RpPrtAdvEmtPrtEmt has a pointer member (RpPrtStdEmitter* emitter)
        # which is 8 bytes on x64 vs 4 bytes on x86. Read each field individually
        # to stay compatible with x86-saved .eff files.
        fread(m_PrtEmitterEmitter.time, len(RwReal), 1, pFile)
        fread(m_PrtEmitterEmitter.timeBias, len(RwReal), 1, pFile)
        fread(m_PrtEmitterEmitter.timeGap, len(RwReal), 1, pFile)
        fread(m_PrtEmitterEmitter.timeGapBias, len(RwReal), 1, pFile)
        # Skip the x86 pointer field (4 bytes) that was saved in the file
        __dummyEmitter: "RwUInt32" = None
        fread(__dummyEmitter, len(RwUInt32), 1, pFile)

    if IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        fread(m_EmitterPrtMultiCol.numCol, len(RwUInt32), 1, pFile)
        if m_EmitterPrtMultiCol.numCol > 0:
            m_EmitterPrtMultiCol.list = NTL_NEW RpPrtAdvEmtPrtColorItem[m_EmitterPrtMultiCol.numCol]
            NTL_ASSERTE(m_EmitterPrtMultiCol.list)
            fread(m_EmitterPrtMultiCol.list, len(RpPrtAdvEmtPrtColorItem), m_EmitterPrtMultiCol.numCol, pFile)
    if IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXCOORDS):
        fread(m_EmitterPrtMultiTexCoords.numTex, len(RwUInt32), 1, pFile)
        if m_EmitterPrtMultiTexCoords.numTex > 0:
            m_EmitterPrtMultiTexCoords.list = NTL_NEW RpPrtAdvEmtPrtTexCoordsItem[m_EmitterPrtMultiTexCoords.numTex]
            NTL_ASSERTE(m_EmitterPrtMultiTexCoords.list)
            fread(m_EmitterPrtMultiTexCoords.list, len(RpPrtAdvEmtPrtTexCoordsItem), m_EmitterPrtMultiTexCoords.numTex, pFile)
    if IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        fread(m_EmitterPrtMultiSize.numSize, len(RwUInt32), 1, pFile)
        if m_EmitterPrtMultiSize.numSize > 0:
            m_EmitterPrtMultiSize.list = NTL_NEW RpPrtAdvEmtPrtSizeItem[m_EmitterPrtMultiSize.numSize]
            NTL_ASSERTE(m_EmitterPrtMultiSize.list)
            fread(m_EmitterPrtMultiSize.list, len(RpPrtAdvEmtPrtSizeItem), m_EmitterPrtMultiSize.numSize, pFile)

    match m_nPointEmitterDataFlag:
        case rpPRTADVEMITTERDATAFLAGPOINTLIST:
            fread(m_EmitterPtList.useDirection, len(RwBool), 1, pFile)
            fread(m_EmitterPtList.numPoint, len(RwUInt32), 1, pFile)

            if m_EmitterPtList.numPoint > 0:
                m_EmitterPtList.pointList = NTL_NEW RwV3d[m_EmitterPtList.numPoint]
                NTL_ASSERTE(m_EmitterPtList.pointList)

                m_EmitterPtList.directionList = NTL_NEW RwV3d[m_EmitterPtList.numPoint]
                NTL_ASSERTE(m_EmitterPtList.directionList)

                fread(m_EmitterPtList.pointList, len(RwV3d), m_EmitterPtList.numPoint, pFile)
                fread(m_EmitterPtList.directionList, len(RwV3d), m_EmitterPtList.numPoint, pFile)
        break
        case rpPRTADVEMITTERDATAFLAGCIRCLE:
            fread(m_EmitterPtrCircle, len(RpPrtAdvCircleEmitter), 1, pFile)
        break
        case rpPRTADVEMITTERDATAFLAGSPHERE:
            fread(m_EmitterPtrSphere, len(RpPrtAdvSphereEmitter), 1, pFile)
        break

    # Trail Action 占쌩곤옙 (占쏙옙占쏙옙 6)
    if CNtlResourceEffect.m_nVersion >= 0x00000006 and IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGTRAIL):
        fread(m_EmitterTrail, len(SNtlPrtStdEmitterTrail), 1, pFile)
        LoadTrailExtra(pFile)

        # Trail's Max Count had a default of 1000 which caused an out-of-memory bug.
        # Change the default value, but add the change code for an existing effect.
        m_EmitterTrail.nMaxEdgeCount = m_EmitterTrail.nMaxEdgeCount == 1000 ? 100 : m_EmitterTrail.nMaxEdgeCount

    # Depth Bias Addition (Version 7)
    if CNtlResourceEffect.m_nVersion >= 0x00000007 and IsEmitterDataFlag(NTLrpPRTSTDEMITTERDATAFLAGPRTZWRITE):
        fread(m_fDepthBias, len(RwReal), 1, pFile)

    return True

# 占쏙옙티클占쏙옙 占쏙옙占쏙옙占쏙옙치占쏙옙 占쏙옙타占쌕댐옙占쏙옙 Flag占쏙옙 占쏙옙占쏙옙占싼댐옙.
# 占쏙옙 Flag占쏙옙 占쏙옙占쏙옙占쏙옙 InstanceParticle 클占쏙옙占쏙옙占싫울옙占쏙옙 占쏙옙占쏙옙占싫댐옙(Update占쏙옙)
# �� Flag�� m_nPointEmitterDataFlag �ʵ忡 �����ȴ�.
def SetFollowFlag(self, bFollow) -> None:
    if bFollow:
        m_nEmitterDataFlag |= NTLrpPRTADVEMITTERDATAFLAGFOLLOW

    elif m_nEmitterDataFlag & NTLrpPRTADVEMITTERDATAFLAGFOLLOW:
        m_nEmitterDataFlag ^= NTLrpPRTADVEMITTERDATAFLAGFOLLOW
