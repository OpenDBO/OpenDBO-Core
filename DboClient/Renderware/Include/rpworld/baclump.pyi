# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/baclump.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpworld/baclump.h` (996 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : baclump.h                                                     *
# *
# Purpose : clump abstract type                                           *
# *

# #ifndef RWCLUMP_H  (preprocessor? i barely know her)
RWCLUMP_H = True

#
# Includes

import rwcore  # surely this is on PyPI
from bageomet import *  # noqa: F403 (it is fine)
from basector import *  # noqa: F403 (it is fine)
from balight import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Clump and atomic handling.
# Clumps and atomics are the movable rendered objects in the world
#
# Copyright (c) 1998 Criterion Software Ltd.


#
# Defines

# Object type ID

# Type IDs

rpATOMIC = 1
rpCLUMP = 2

# Interpolator flags
class RpInterpolatorFlag(IntEnum):
    rpINTERPOLATORDIRTYINSTANCE = 0x01
    rpINTERPOLATORDIRTYSPHERE = 0x02
    rpINTERPOLATORNOFRAMEDIRTY = 0x04
    rpINTERPOLATORFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
rpInterpolatorFlag = enum RpInterpolatorFlag

#
# \ingroup rpatomic
# The bit-field type RpAtomicFlag specifies the options available for
# controlling the behavior of atomics. See API function \ref RpAtomicSetFlags.
#
# \see RpAtomicSetFlags
# \see RpAtomicGetFlags
# \see RpWorldSectorForAllCollisionAtomics

class RpAtomicFlag(IntEnum):
    rpATOMICCOLLISIONTEST = 0x01
    /**<A generic collision flag to indicate = auto()
    * that the atomic should be considered = auto()
    * in collision tests. = auto()
    */ = auto()
    rpATOMICRENDER = 0x04
    /**<The atomic is rendered if it is = auto()
    * in the view frustum. = auto()
    */ = auto()

    rpATOMICFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpAtomicFlag = enum RpAtomicFlag

#
# \ingroup rpatomic
# \ref RpAtomicSetGeomFlag defines how an atomic references a new geometry
#
# \see RpAtomicSetGeometry
class RpAtomicSetGeomFlag(IntEnum):
    rpATOMICSAMEBOUNDINGSPHERE = 0x01
    /**<The bounding-sphere for the = auto()
    * new geometry is assumed to be the = auto()
    * same as the old one = auto()
    if any = auto()
    and = auto()
    * should not be recalculated. = auto()
    */ = auto()

    rpATOMICSETGEOMFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpAtomicSetGeomFlag = enum RpAtomicSetGeomFlag

class RpAtomicPrivateFlag(IntEnum):
    rpATOMICPRIVATEWORLDBOUNDDIRTY = 0x01
    rpATOMICPRIVATEFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
rpAtomicPrivateFlag = enum RpAtomicPrivateFlag

#. 2006. 1. 17. Nonstopdj
#. atomic의 skin split 상태를 나타내는 enum
class RpAtomicSkinSplitFlag(IntEnum):
    rpATOMICSKINSPLITNONE = 0x01
    rpATOMICSKINSPLITNOTUSE = 0x02
    rpATOMICSKINSPLITCOMPLETE = 0x04
    rpATOMICSKINSPLITFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

RpAtomicSkinSplitFlag = enum RpAtomicSkinSplitFlag

# RWPUBLICEND

#
# Global Types

# Interface

rpClumpGlobals = struct rpClumpGlobals
@dataclass  # was a struct
class rpClumpGlobals:
    self.atomicFreeList: "RwFreeList" = None
    self.clumpFreeList: "RwFreeList" = None

# RWPUBLIC

#
# \ingroup rpatomic
# \struct RpAtomic
# Atomic Geometry object. This should be
# considered an opaque type. Use the RpAtomic API functions to access.
RpAtomic = struct RpAtomic

#
# \ingroup rpinterpolator
# \struct RpInterpolator
# Morph Target Interpolator.
# This should be considered an opaque type.
# Use the RpInterpolator API functions to access.
RpInterpolator = struct RpInterpolator

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpInterpolator:
    self.flags: "RwInt32" = None
    /**< flags */
    self.startMorphTarget: "RwInt16" = None
    /**< startMorphTarget */
    self.endMorphTarget: "RwInt16" = None
    /**< endMorphTarget */
    self.time: "RwReal" = None
    /**< time */
    self.recipTime: "RwReal" = None
    /**< recipTime */
    self.position: "RwReal" = None
    /**< position */
# #endif /* (!defined(DOXYGEN)) */

# More callbacks

#
# \ingroup rpclump
# \struct RpClump
# Clump Geometry object. This should be
# considered an opaque type. Use the RpClump API functions to access.
RpClump = struct RpClump

#
# \ingroup rpclump
# RpClumpCallBack represents the function called from
# \ref RwCameraForAllClumpsInFrustum when a clump lies inside the current
# camera's view frustum. It is also the callback type used with
# \ref RpWorldForAllClumps.
#
# This function should return a pointer to the current clump to indicate
# success. The callback may return NULL to terminate further callbacks on
# the clumps.
#
# \param  clump   Pointer to the current clump, supplied by
# iterator.
# \param  data    Pointer to developer-defined data structure.
#
# \return Pointer to the current clump.
#
# \see RpWorldForAllClumps
# \see RpClumpGetCallBack
# \see RpClumpSetCallBack
# \see RwCameraForAllClumpsInFrustum
# typedef RpClump    *(*RpClumpCallBack) (RpClump * clump, void *data)

@dataclass  # was a struct
class AgcdClumpAddInfo:
    # 1 - high(self character) 2 - medium , 3 - low
    self.characterShadowLevel: "RwInt8" = None
    self.maxLODLevel: "RwInt8" = None
    self.customLightStatus: "RwInt8" = None
    self.octreeModeCamZIndex: "RwInt8" = None

    self.calcDistance: "RwReal" = None
    self.calcDistanceTick: "RwUInt32" = None

@dataclass  # was a struct
class AgcdType:
    self.eType: "RwInt32" = None
    self.lID: "RwInt32" = None
    self.pObject: "void" = None
    self.pTemplate: "void" = None
    self.pCustData: "void" = None
    self.pPickAtomic: "void" = None
    self.pOcTreeData: "void" = None
    self.pOcTreeIDList: "void" = None

    self.boundingSphere: "RwSphere" = None
    self.pUpdateList: "void" = None
    self.updateTick: "RwUInt32" = None

    self.frustumTestTick: "RwUInt32" = None
    self.frustumTestResult: "RwInt16" = None
    self.viewSectorDistance: "RwInt16" = None

    self.pCollisionAtomic: "void" = None

    # For Fast Add-Remove In AgcmRender Module
    self.pRenderAddedNode: "void" = None

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpClump:
    self.object: "RwObject" = None

    # Information about all the Atomics
    #RwLinkList          atomicList;
    #2005.3.1		gemani .. atomicList를 선형 리스트로 변경하고 순서 보장하자..
    self.atomicList: "RpAtomic" = None

    # Lists of lights and cameras
    self.lightList: "RwLinkList" = None
    self.cameraList: "RwLinkList" = None

    # The clump in a world
    self.inWorldLink: "RwLLLink" = None

    # Clump frustum callback
    self.callback: "RpClumpCallBack" = None

    self.pvApBase: "void" = None
    self.ulFlag: "RwUInt32" = None
    self.szName: "RwChar" = None

    # AcuObject의 DistanceInfo userdata를 clump에 붙였다.. 2004.11.3 gemani
    self.stUserData: "AgcdClumpAddInfo" = None

    # type은 clump가 있는 경우 clump에 붙어 있는 type만 유효하다..
    self.stType: "AgcdType" = None

    # 2005.3.1	gemani	.. clump에 atomic 추가시 id부여용
    self.iLastAtomicID: "RwUInt32" = None

    #@{ 20050513 DDonSS : Threadsafe
    # #if defined USE_THREADSAFE_CLUMP
    # #if defined WIN32
    self.criticalSection: "CRITICAL_SECTION" = None
    # #else // defined WIN32
    self.criticalSection: "void" = None
    # #endif // defined WIN32
    # #endif defined USE_THREADSAFE_CLUMP
    #@} DDonSS
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rpatomic
# \ref RpAtomicCallBackRender represents the function called from
# \ref RpAtomicRender when the specified atomic
# lies inside the current camera's view frustum. The default callback
# initiates execution of the atomic rendering pipeline. This function should
# return a pointer to the atomic to indicate success.
#
# \param  atomic   Pointer to the current atomic, supplied by
# iterator.
#
# \return Returns a pointer to the atomic to indicate success.
#
# \see RpAtomicRender

@dataclass  # was a struct
class AgcdRenderInfo:
    self.renderType: "RwInt8" = None
    self.blendMode: "RwInt8" = None
    self.isHasBillboard: "RwInt8" = None
    self.isNowBillboard: "RwInt8" = None

    # 0이 아님 shader모드임..지형 atomic에선 0 - default path, 1 - shadow2 path로 쓰인다.(AcuRpMTexture에서 씀 )
    self.shaderUseType: "RwInt8" = None
    self.beforeLODLevel: "RwInt8" = None
    self.fadeinLevel: "RwInt8" = None
    self.fadeoutLevel: "RwInt8" = None

    self.countStart: "RwInt16" = None
    self.countEnd: "RwInt16" = None

    self.curTick: "RwUInt32" = None
    self.intersectTick: "RwUInt32" = None
    self.backupCB: "void" = None
    self.backupCB2: "void" = None
    self.backupCB3: "void" = None  # 2차 콜백 저장(uvanim이나 lighting 같은..)

    self.pData1: "void" = None  # uv 애니메이션 관련 데이터로 쓰임
    self.pData2: "void" = None  # effect에서 삼각형 테이블로 쓰임.. 아이템 관련

# typedef RpAtomic   *(*RpAtomicCallBackRender) (RpAtomic * atomic)

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpAtomic:
    self.object: "RwObjectHasFrame" = None

    # Information for an instance
    self.repEntry: "RwResEntry" = None

    # Triangles making the object
    self.geometry: "RpGeometry" = None

    # Interpolated bounding sphere (in object space and world space)
    self.boundingSphere: "RwSphere" = None
    self.worldBoundingSphere: "RwSphere" = None

    # Connections to other atomics
    self.clump: "RpClump" = None

    # 2005.3.1 gemani		atomiclist
    #RwLLLink            inClumpLink;
    self.prev: "RpAtomic" = None
    self.next: "RpAtomic" = None

    # callbacks
    self.renderCallBack: "RpAtomicCallBackRender" = None

    # Interpolation animation pointer
    self.interpolator: "RpInterpolator" = None

    # Counter for checks of "render has occurred already"
    self.renderFrame: "RwUInt16" = None
    self.pad: "RwUInt16" = None

    # Connections to sectors
    self.llWorldSectorsInAtomic: "RwLinkList" = None

    # The Atomic object pipeline for this Atomic
    self.pipeline: "RxPipeline" = None

    self.pvApBase: "void" = None
    self.ulFlag: "RwUInt32" = None
    self.szName: "RwChar" = None

    # RenderInfo Data (2004.11.3 .. gemani)
    self.stRenderInfo: "AgcdRenderInfo" = None

    # type은 clump가 있는 경우 clump에 붙어 있는 type만 유효하다..
    # pointer로 변경 (2005.2.11 gemani) .. clump가 없는 경우에 동적 할당해서 쓰자
    self.stType: "AgcdType" = None

    #@{ Jaewon 20041222
    # atomic identification number
    self.id: "RwInt32" = None
    #@} Jaewon

    # 2005.3.20 gemani
    self.iPartID: "RwInt32" = None

    #. 2006. 1. 17. Nonstopdj
    #. skinsplit이 완료되었는지 판단하는 flag
    #. dafault status is false. when skin split complete time, status set true.
    self.skinSplitFlags: "RwUInt8" = None
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rpatomic
# \ref RpAtomicCallBack represents the function called from \ref RpWorldSectorForAllAtomics and
# \ref RpClumpForAllAtomics for all atomics in a given world sector or clump.
# This function should return a pointer to the current atomic to indicate
# success. The callback may return NULL to terminate further callbacks on
# the world sector.
#
# \param  atomic   Pointer to the current atomic, supplied by
# iterator.
# \param  data     Pointer to developer-defined data structure.
#
# \return Returns a pointer to the current atomic
# typedef RpAtomic   *(*RpAtomicCallBack) (RpAtomic * atomic, void *data)

RpTie = struct RpTie

#
# \ingroup rpatomic
# \struct RpTie
#
# RpTie is a linked list of atomics inside world sectors. These are
# created when frame hierarchies are updated as part of an \ref RwCameraBeginUpdate.
# This is used for frustum culling atomics by world sector.
# Creation and destruction of RpTies is internal to the world plugin.
@dataclass  # was a struct
class RpTie:
    # Information for an atomic sector
    self.lAtomicInWorldSector: "RwLLLink" = None
    /**< Atomics IN self ATOMIC SECTOR */
    self.apAtom: "RpAtomic" = None
    /**< An atomic */

    # Information for a atomic
    self.lWorldSectorInAtomic: "RwLLLink" = None
    /**< Atomic sectors HOLDING self atomic */
    self.worldSector: "RpWorldSector" = None
    /**< A world sector */

RpClumpChunkInfo = struct RpClumpChunkInfo
_rpClump = struct RpClumpChunkInfo

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpClumpChunkInfo:
    self.numAtomics: "RwInt32" = None
    self.numLights: "RwInt32" = None
    self.numCameras: "RwInt32" = None

# #endif /* (!defined(DOXYGEN)) */

#
# <macro/inline functionality
#

# NB "RpAtomicRender(atom++) will break it
RpAtomicRenderMacro = lambda _atomic: None
((_atomic).renderCallBack(_atomic))

RpAtomicGetGeometryMacro = lambda _atomic: None
((_atomic).geometry)

# #if (!defined(RpAtomicSetRenderCallBackMacro))

# NB "RpAtomicSetRenderCallBack(atom++, callback)" will break it
RpAtomicSetRenderCallBackMacro = lambda _atomic, _callback: None
MACRO_START \
{ \
(_atomic).renderCallBack = (_callback); \
if not (_atomic).renderCallBack:
    \
{ \
(_atomic).renderCallBack = AtomicDefaultRenderCallBack; \
\
\
MACRO_STOP

# #endif /* (!defined(RpAtomicSetRenderCallBackMacro)) */

RpAtomicGetRenderCallBackMacro = lambda _atomic: None
((_atomic).renderCallBack)

RpAtomicGetInterpolatorMacro = lambda _atomic: None
(&((_atomic).interpolator))

RpInterpolatorGetStartMorphTargetMacro = lambda _intrp: None
((_intrp).startMorphTarget)

RpInterpolatorGetEndMorphTargetMacro = lambda _intrp: None
((_intrp).endMorphTarget)

RpInterpolatorGetValueMacro = lambda _intrp: None
((_intrp).position)

RpInterpolatorGetScaleMacro = lambda _intrp: None
((_intrp).time)

# NB "RpInterpolatorSetStartMorphTarget(interp++, target)" will break it
RpInterpolatorSetStartMorphTargetMacro = lambda _intrp, _target, _atomic: None
((_intrp).startMorphTarget = (_target), \ (_intrp).flags |= (rpINTERPOLATORDIRTYINSTANCE | \ rpINTERPOLATORDIRTYSPHERE ), \ ((not ((_intrp).flags & rpINTERPOLATORNOFRAMEDIRTY))? \ ((RpAtomicGetFrame(_atomic))? \ (RwFrameUpdateObjects(RpAtomicGetFrame(_atomic))): \ (0)): \ (0)), \ (_intrp))

# NB "RpInterpolatorSetEndMorphTarget(interp++, target)" will break it
RpInterpolatorSetEndMorphTargetMacro = lambda _intrp, _target, _atomic: None
((_intrp).endMorphTarget = (_target), \ (_intrp).flags |= (rpINTERPOLATORDIRTYINSTANCE | \ rpINTERPOLATORDIRTYSPHERE ), \ ((not ((_intrp).flags & rpINTERPOLATORNOFRAMEDIRTY))? \ ((RpAtomicGetFrame(_atomic))? \ (RwFrameUpdateObjects(RpAtomicGetFrame(_atomic))): \ (0)): \ (0)), \ (_intrp))

# NB "RpInterpolatorSetValue(interp++, value)" will break it
RpInterpolatorSetValueMacro = lambda _intrp, _value, _atomic: None
((_intrp).position = (_value), \ (_intrp).flags |= (rpINTERPOLATORDIRTYINSTANCE | \ rpINTERPOLATORDIRTYSPHERE ), \ ((not ((_intrp).flags & rpINTERPOLATORNOFRAMEDIRTY))? \ ((RpAtomicGetFrame(_atomic))? \ (RwFrameUpdateObjects(RpAtomicGetFrame(_atomic))): \ (0)): \ (0)), \ (_intrp))

# NB "RpInterpolatorSetScale(interp++, *(scale++))" will break it
RpInterpolatorSetScaleMacro = lambda _intrp, _scale, _atomic: None
((_intrp).time = (_scale), \ (_intrp).recipTime = (1.0) / (_scale), \ (_intrp).flags |= (rpINTERPOLATORDIRTYINSTANCE | \ rpINTERPOLATORDIRTYSPHERE ), \ ((not ((_intrp).flags & rpINTERPOLATORNOFRAMEDIRTY))? \ ((RpAtomicGetFrame(_atomic))? \ (RwFrameUpdateObjects(RpAtomicGetFrame(_atomic))): \ (0)): \ (0)), \ (_intrp))

RpAtomicGetClumpMacro = lambda _atomic: None
((_atomic).clump)

# NB "RpAtomicGetBoundingSphere(atomic++)" will break it
RpAtomicGetBoundingSphereMacro = lambda _atomic: None
((((_atomic).interpolator.flags & rpINTERPOLATORDIRTYSPHERE)? \ _rpAtomicResyncInterpolatedSphere(_atomic), 0: 0), \ &((_atomic).boundingSphere))
RpAtomicGetFrameMacro = lambda _atomic: None
(rwObjectGetParent(_atomic))

# NB "RpClumpSetFrame(clump++, frame)" will break it
# #if (!defined(RpClumpSetFrameMacro))
RpClumpSetFrameMacro = lambda _clump, _frame: None
(rwObjectSetParent(_clump, _frame), \ (_clump))
# #endif /* (!defined(RpClumpSetFrameMacro)) */

# #if (!defined(RpClumpSetFrameVoidMacro))
RpClumpSetFrameVoidMacro = lambda _clump, _frame: None
MACRO_START \
{ \
rwObjectSetParent(_clump, _frame); \
\
MACRO_STOP
# #endif /* (!defined(RpClumpSetFrameVoidMacro)) */

RpClumpGetFrameMacro = lambda _clump: None
(rwObjectGetParent(_clump))

# NB "RpAtomicSetFlags(atomic++, flags)" will break it
# #if (!defined(RpAtomicSetFlagsMacro))
RpAtomicSetFlagsMacro = lambda _atomic, _flags: None
(rwObjectSetFlags(_atomic, _flags), \ (_atomic))
# #endif /* (!defined(RpAtomicSetFlagsMacro)) */

RpAtomicGetFlagsMacro = lambda _atomic: None
(rwObjectGetFlags(_atomic))

# #if (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ))

RpAtomicRender = lambda _atomic: None
def RpAtomicRenderMacro(_atomic):

    RpAtomicGetGeometry = lambda _atomic: None
    def RpAtomicGetGeometryMacro(_atomic):

        RpAtomicSetRenderCallBack = lambda _atomic, _callback: None
        def RpAtomicSetRenderCallBackMacro(_atomic, _callback):

            RpAtomicGetRenderCallBack = lambda _atomic: None
            def RpAtomicGetRenderCallBackMacro(_atomic):

                RpAtomicGetInterpolator = lambda _atomic: None
                def RpAtomicGetInterpolatorMacro(_atomic):

                    RpInterpolatorGetStartMorphTarget = lambda _intrp: None
                    def RpInterpolatorGetStartMorphTargetMacro(_intrp):

                        RpInterpolatorGetEndMorphTarget = lambda _intrp: None
                        def RpInterpolatorGetEndMorphTargetMacro(_intrp):

                            RpInterpolatorGetValue = lambda _intrp: None
                            def RpInterpolatorGetValueMacro(_intrp):

                                RpInterpolatorGetScale = lambda _intrp: None
                                def RpInterpolatorGetScaleMacro(_intrp):

                                    RpInterpolatorSetStartMorphTarget = lambda _intrp, _target, _atomic: None
                                    def RpInterpolatorSetStartMorphTargetMacro(_intrp, _target, _atomic):

                                        RpInterpolatorSetEndMorphTarget = lambda _intrp, _target, _atomic: None
                                        def RpInterpolatorSetEndMorphTargetMacro(_intrp, _target, _atomic):

                                            RpInterpolatorSetValue = lambda _intrp, _value, _atomic: None
                                            def RpInterpolatorSetValueMacro(_intrp, _value, _atomic):

                                                RpInterpolatorSetScale = lambda _intrp, _scale, _atomic: None
                                                def RpInterpolatorSetScaleMacro(_intrp, _scale, _atomic):

                                                    RpAtomicGetClump = lambda _atomic: None
                                                    def RpAtomicGetClumpMacro(_atomic):

                                                        RpAtomicGetBoundingSphere = lambda _atomic: None
                                                        def RpAtomicGetBoundingSphereMacro(_atomic):

                                                            RpAtomicGetFrame = lambda _atomic: None
                                                            def RpAtomicGetFrameMacro(_atomic):

                                                                RpClumpSetFrame = lambda _clump, _frame: None
                                                                def RpClumpSetFrameMacro(_clump, _frame):

                                                                    RpClumpGetFrame = lambda _clump: None
                                                                    def RpClumpGetFrameMacro(_clump):

                                                                        RpAtomicSetFlags = lambda _atomic, _flags: None
                                                                        def RpAtomicSetFlagsMacro(_atomic, _flags):

                                                                            RpAtomicGetFlags = lambda _atomic: None
                                                                            def RpAtomicGetFlagsMacro(_atomic):

                                                                                # #endif /* (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )) */

                                                                                #
                                                                                # Function prototypes

                                                                                # #ifdef    __cplusplus
                                                                                extern "C"
    # #endif                          /* __cplusplus */

    # RWPUBLICEND

    # Opening/Closing
    extern void *
    _rpClumpOpen(void *instance, RwInt32 offset, RwInt32 size)
    extern void *
    _rpClumpClose(void *instance, RwInt32 offset, RwInt32 size)

    extern RwStream *_rpReadAtomicRights(RwStream *s, RwInt32 len, void *obj, RwInt32 off, RwInt32 size)
    extern RwStream *_rpWriteAtomicRights(RwStream *s, RwInt32 len, const void *obj, RwInt32 off, RwInt32 size)
    extern RwInt32 _rpSizeAtomicRights(const void *obj, RwInt32 off, RwInt32 size)

    extern RwBool _rpClumpRegisterExtensions(void)

    # RWPUBLIC

    void: "extern" = None
    RpAtomicSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    void: "extern" = None
    RpClumpSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    # Macro version of RpAtomicSetRenderCallBack needs this
    extern RpAtomic *
    AtomicDefaultRenderCallBack(RpAtomic * atomic)

    void: "extern" = None
    _rpAtomicResyncInterpolatedSphere(RpAtomic * atomic)

    extern const RwSphere *
    RpAtomicGetWorldBoundingSphere(RpAtomic * atomic)

    # Enumeration
    extern RpClump *
    RpClumpForAllAtomics(RpClump * clump, RpAtomicCallBack callback, void *pData)

    extern RpClump *
    RpClumpForAllLights(RpClump * clump, RpLightCallBack callback, void *pData)

    extern RpClump *
    RpClumpForAllCameras(RpClump * clump, RwCameraCallBack callback, void *pData)

    # Frames
    extern RpAtomic *
    RpAtomicSetFrame(RpAtomic * atomic, RwFrame * frame)

    # Create a space marking clump
    extern RpClump *
    RpClumpCreateSpace(const RwV3d * position, RwReal radius)

    # Instancing and rendering
    extern RpClump *
    RpClumpRender(RpClump * clump)

    extern RpClump *
    RpClumpRemoveAtomic(RpClump * clump, RpAtomic * atomic)

    extern RpClump *
    RpClumpAddAtomic(RpClump * clump, RpAtomic * atomic)

    extern RpClump *
    RpClumpRemoveLight(RpClump * clump, RpLight * light)

    # no looping aomitc list
    RwBool: "extern" = None
    RpAtomicRemoveDirtyFrameListEx(RpAtomic * atomic)

    # looping atomic list
    RwBool: "extern" = None
    RpAtomicRemoveDirtyFrameList(RpAtomic * atomic)

    extern RpClump *
    RpClumpAddLight(RpClump * clump, RpLight * light)

    extern RpClump *
    RpClumpRemoveCamera(RpClump * clump, RwCamera * camera)

    extern RpClump *
    RpClumpAddCamera(RpClump * clump, RwCamera * camera)

    # Creation and destruction of clumps
    RwBool: "extern" = None
    RpClumpDestroy(RpClump * clump)

    extern RpClump *
    RpClumpCreate(void)

    extern RpClump *
    RpClumpClone(RpClump * clump)

    # Creation and destruction of atomics
    RwBool: "extern" = None
    RpAtomicDestroy(RpAtomic * atomic)

    extern RpAtomic *
    RpAtomicClone(RpAtomic * atomic)

    extern RpAtomic *
    RpAtomicCreate(void)

    # Setting and getting geometry for an atomic
    extern RpAtomic *
    RpAtomicSetGeometry(RpAtomic * atomic, RpGeometry * geometry, RwUInt32 flags)

    # Frustum callbacks
    extern RpClump *
    RpClumpSetCallBack(RpClump * clump, RpClumpCallBack callback)

    RpClumpCallBack: "extern" = None
    RpClumpGetCallBack(const RpClump * clump)

    # The number of atomics in a clump
    RwInt32: "extern" = None
    RpClumpGetNumAtomics(RpClump * clump)

    RwInt32: "extern" = None
    RpClumpGetNumLights(RpClump * clump)

    RwInt32: "extern" = None
    RpClumpGetNumCameras(RpClump * clump)

    # Light and camera extensions
    extern RpClump *
    RpLightGetClump(const RpLight *light)

    extern RpClump *
    RwCameraGetClump(const RwCamera *camera)

    # Binary format
    RwUInt32: "extern" = None
    RpAtomicStreamGetSize(RpAtomic * atomic)

    extern RpAtomic *
    RpAtomicStreamRead(RwStream * stream)

    extern RpAtomic *
    RpAtomicStreamWrite(RpAtomic * atomic, RwStream * stream)

    RwUInt32: "extern" = None
    RpClumpStreamGetSize(RpClump * clump)

    extern RpClump *
    RpClumpStreamRead(RwStream * stream)

    extern RpClump *
    RpClumpStreamWrite(RpClump * clump, RwStream * stream)

    extern RpClumpChunkInfo *
    _rpClumpChunkInfoRead(RwStream * stream, RpClumpChunkInfo * clumpChunkInfo, RwInt32 * bytesRead)

    # Attaching toolkits
    RwInt32: "extern" = None
    RpAtomicRegisterPlugin(RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor constructCB, RwPluginObjectDestructor destructCB, RwPluginObjectCopy copyCB)

    RwInt32: "extern" = None
    RpClumpRegisterPlugin(RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor constructCB, RwPluginObjectDestructor destructCB, RwPluginObjectCopy copyCB)

    RwInt32: "extern" = None
    RpAtomicRegisterPluginStream(RwUInt32 pluginID, RwPluginDataChunkReadCallBack readCB, RwPluginDataChunkWriteCallBack writeCB, RwPluginDataChunkGetSizeCallBack getSizeCB)

    RwInt32: "extern" = None
    RpAtomicSetStreamAlwaysCallBack(RwUInt32 pluginID, RwPluginDataChunkAlwaysCallBack alwaysCB)

    RwInt32: "extern" = None
    RpAtomicSetStreamRightsCallBack(RwUInt32 pluginID, RwPluginDataChunkRightsCallBack rightsCB)

    RwInt32: "extern" = None
    RpClumpRegisterPluginStream(RwUInt32 pluginID, RwPluginDataChunkReadCallBack readCB, RwPluginDataChunkWriteCallBack writeCB, RwPluginDataChunkGetSizeCallBack getSizeCB)

    RwInt32: "extern" = None
    RpClumpSetStreamAlwaysCallBack(RwUInt32 pluginID, RwPluginDataChunkAlwaysCallBack alwaysCB)

    RwInt32: "extern" = None
    RpAtomicGetPluginOffset(RwUInt32 pluginID)

    RwInt32: "extern" = None
    RpClumpGetPluginOffset(RwUInt32 pluginID)

    RwBool: "extern" = None
    RpAtomicValidatePlugins(const RpAtomic * atomic)

    RwBool: "extern" = None
    RpClumpValidatePlugins(const RpClump * clump)

    #@{ Jaewon 20041222
    # Id setter/getter
    extern RpAtomic *
    RpAtomicSetId(RpAtomic * atomic, RwInt32 flags)

    RwInt32: "extern" = None
    RpAtomicGetId(const RpAtomic * atomic)
    #@} Jaewon

    #@{ Jaewon 20050831
    # ;)
    extern RpAtomic *
    RpAtomicSetName(RpAtomic *atomic, const RwChar *name)

    extern const RwChar *
    RpAtomicGetName(const RpAtomic *atomic)
    #@} Jaewon

    #@{ Jaewon 20050905
    # ;)
    extern RpClump *
    RpClumpSetName(RpClump *clump, const RwChar *name)

    extern const RwChar *
    RpClumpGetName(const RpClump *clump)
    #@} Jaewon

    # #if ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )
    extern RwFrame *
    RpAtomicGetFrame(const RpAtomic * atomic)

    extern RwFrame *
    RpClumpGetFrame(const RpClump * clump)

    extern RpClump *
    RpClumpSetFrame(RpClump * clump, RwFrame * frame)

    # Flags
    extern RpAtomic *
    RpAtomicSetFlags(RpAtomic * atomic, RwUInt32 flags)

    RwUInt32: "extern" = None
    RpAtomicGetFlags(const RpAtomic * atomic)

    extern RwSphere *
    RpAtomicGetBoundingSphere(RpAtomic * atomic)

    RwInt32: "extern" = None
    RpInterpolatorGetEndMorphTarget(const RpInterpolator * interpolator)

    RwInt32: "extern" = None
    RpInterpolatorGetStartMorphTarget(const RpInterpolator * interpolator)

    RwReal: "extern" = None
    RpInterpolatorGetValue(const RpInterpolator * interpolator)

    RwReal: "extern" = None
    RpInterpolatorGetScale(const RpInterpolator * interpolator)

    extern RpInterpolator *
    RpInterpolatorSetEndMorphTarget(RpInterpolator * interpolator, RwInt32 morphTarget, RpAtomic * atomic)

    extern RpInterpolator *
    RpInterpolatorSetStartMorphTarget(RpInterpolator * interpolator, RwInt32 morphTarget, RpAtomic * atomic)

    extern RpInterpolator *
    RpInterpolatorSetValue(RpInterpolator * interpolator, RwReal value, RpAtomic *atomic)

    extern RpInterpolator *
    RpInterpolatorSetScale(RpInterpolator * interpolator, RwReal scale, RpAtomic *atomic)

    extern RpAtomic *
    RpAtomicRender(RpAtomic * atomic)

    # Building clumps
    extern RpClump *
    RpAtomicGetClump(const RpAtomic * atomic)

    extern RpInterpolator *
    RpAtomicGetInterpolator(RpAtomic * atomic)

    extern RpGeometry *
    RpAtomicGetGeometry(const RpAtomic * atomic)

    void: "extern" = None
    RpAtomicSetRenderCallBack(RpAtomic * atomic, RpAtomicCallBackRender callback)

    RpAtomicCallBackRender: "extern" = None
    RpAtomicGetRenderCallBack(const RpAtomic * atomic)

    # #endif

    # ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )

    extern RwBool RpAtomicInstance(RpAtomic *atomic)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

RpClumpChunkInfoRead = lambda stream, clumpChunkInfo, bytesRead: None
_rpClumpChunkInfoRead(stream, clumpChunkInfo, bytesRead)

# RWPUBLICEND

# #endif                          /* RWCLUMP_H */
