# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/baframe.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/baframe.h` (318 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Module  : baframe.h                                                     *
# *
# Purpose : frame handling for engine                                     *
# *

# #ifndef RWFRAME_H  (preprocessor? i barely know her)
RWFRAME_H = True

#
# Includes

from batype import *  # noqa: F403 (it is fine)
from bamemory import *  # noqa: F403 (it is fine)
from bamatrix import *  # noqa: F403 (it is fine)
from batkreg import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Defines

# #if (!defined(RWFRAMESTATICPLUGINSSIZE))
RWFRAMESTATICPLUGINSSIZE = 0
# #endif

RWFRAMEALIGNMENT = lambda _frame: None
(not (((rwFRAMEALIGNMENT)-1) & ((_frame))))

# Type ID
rwFRAME = 0

# dirty flag bits
rwFRAMEPRIVATEHIERARCHYSYNCLTM = 0x01
rwFRAMEPRIVATEHIERARCHYSYNCOBJ = 0x02
rwFRAMEPRIVATESUBTREESYNCLTM = 0x04
rwFRAMEPRIVATESUBTREESYNCOBJ = 0x08
rwFRAMEPRIVATESTATIC = 0x10

#
# Global Types

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwFrame:
    self.object: "RwObject" = None

    self.inDirtyListLink: "RwLLLink" = None

    # Put embedded matrices here to ensure they remain 16-byte aligned
    self.modelling: "RwMatrix" = None
    self.ltm: "RwMatrix" = None

    self.objectList: "RwLinkList" = None
    /* List of objects connected to a frame */

    struct RwFrame *child
    struct RwFrame *next
    struct RwFrame *root
    /* Root of the tree */

    # #if (RWFRAMESTATICPLUGINSSIZE)
    def RWALIGN(self, pluginData, rwFRAMEALIGNMENT): ...
    # #endif /* defined(RWFRAMESTATICPLUGINSIZE)) */

    #@{ 20050513 DDonSS : Threadsafe
    # #if defined USE_THREADSAFE_FRAME
    # #if defined WIN32
    self.criticalSection: "CRITICAL_SECTION" = None
    # #else // defined WIN32
    self.criticalSection: "void" = None
    # #endif // defined WIN32
    # #endif // defined USE_THREADSAFE_FRAME
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rwframe
# \struct RwFrame
# Frame for defining object position and orientation.
# This should be considered an opaque type.
# Use the RwFrame API functions to access.
# typedef struct RwFrame RWALIGN(RwFrame, rwFRAMEALIGNMENT)

#
# \ingroup rwframe
# \ref RwFrameCallBack type represents the function
# called from \ref RwFrameForAllChildren for all child frames linked to a given frame.
# This function should return a pointer to the current frame to indicate success.
# The callback may return NULL to terminate further callbacks on the child frames.
#
# \param  frame   Pointer to the current frame, supplied by
# iterator.
# \param  data  Pointer to developer-defined data structure.
#
# \return Pointer to the current frame, or NULL If not found.
#
# \see RwFrameForAllChildren
#
# typedef RwFrame *(*RwFrameCallBack)(RwFrame *frame, void *data)

RwFrameGetParentMacro = lambda _f: (rwObjectGetParent(_f))
# #if (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ))
RwFrameGetParent = lambda _f: RwFrameGetParentMacro(_f)
# #endif

RwFrameGetMatrixMacro = lambda _f: (&(_f).modelling)
# #if (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ))
RwFrameGetMatrix = lambda _f: RwFrameGetMatrixMacro(_f)
# #endif


# RWPUBLICEND


rwFrameGlobals = struct rwFrameGlobals
@dataclass  # was a struct
class rwFrameGlobals:
    self.frames: "RwFreeList" = None

#
# Globals (across program)

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    frameTKList: "RwPluginRegistry" = None

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLIC

#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    void: "extern" = None
    RwFrameSetRemoveCallback(RwFrameCallBack RemoveCallback, void* pData)

    # Finding what is attached to a frame
    extern RwFrame *
    RwFrameForAllObjects(RwFrame * frame, RwObjectCallBack callBack, void *data)

    # Matrix operations
    extern RwFrame *
    RwFrameTranslate(RwFrame * frame, const RwV3d * v, RwOpCombineType combine)

    extern RwFrame *
    RwFrameRotate(RwFrame * frame, const RwV3d * axis, RwReal angle, RwOpCombineType combine)

    extern RwFrame *
    RwFrameScale(RwFrame * frame, const RwV3d * v, RwOpCombineType combine)

    extern RwFrame *
    RwFrameTransform(RwFrame * frame, const RwMatrix * m, RwOpCombineType combine)

    extern RwFrame *
    RwFrameOrthoNormalize(RwFrame * frame)

    extern RwFrame *
    RwFrameSetIdentity(RwFrame * frame)

    # Cloning
    extern RwFrame *
    RwFrameCloneHierarchy(RwFrame * root)

    # Destruction
    RwBool: "extern" = None
    RwFrameDestroyHierarchy(RwFrame * frame)

    # Building a frame
    extern RwFrame *
    RwFrameForAllChildren(RwFrame * frame, RwFrameCallBack callBack, void *data)

    extern RwFrame *
    RwFrameRemoveChild(RwFrame * child)

    extern RwFrame *
    RwFrameAddChild(RwFrame * parent, RwFrame * child)

    #>@ 2005.3.9 gemani RwFrameAddChild�� RwFrameRemoveChild Unlock ���� �߰�.. effect�� effectbase�� ���� ���ϼ� �ִ�..
    extern RwFrame *
    RwFrameAddChildUnlock(RwFrame * parent, RwFrame * child)
    #@< 2005.3.9 gemani

    extern RwFrame *
    RwFrameAddChildNoUpdate(RwFrame *parent, RwFrame *child)

    # #if ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )
    extern RwFrame *
    RwFrameGetParent(const RwFrame * frame)
    # #endif

    # Getting the root
    extern RwFrame *
    RwFrameGetRoot(const RwFrame * frame)

    # Getting Matrices
    extern RwMatrix *
    RwFrameGetLTM(RwFrame * frame)

    # #if ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )
    extern RwMatrix *
    RwFrameGetMatrix(RwFrame * frame)
    # #endif

    # Elements
    extern RwFrame *
    RwFrameUpdateObjects(RwFrame * frame)

    # Creating destroying frames
    void: "extern" = None
    RwFrameSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    extern RwFrame *
    RwFrameCreate(void)

    RwBool: "extern" = None
    RwFrameDestroy(RwFrame * frame)

    # Finding a frames state
    RwBool: "extern" = None
    RwFrameDirty(const RwFrame * frame)

    # Find the amount of frames in a hierarchy
    RwInt32: "extern" = None
    RwFrameCount(RwFrame * frame)

    # static frame functions
    RwBool: "extern" = None
    _rwFrameSetStaticPluginsSize(RwInt32 size)

    RwBool: "extern" = None
    _rwFrameInit(RwFrame *frame)

    RwBool: "extern" = None
    _rwFrameDeInit(RwFrame *frame)

    # Plugins
    RwInt32: "extern" = None
    RwFrameRegisterPlugin(RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor constructCB, RwPluginObjectDestructor destructCB, RwPluginObjectCopy copyCB)

    RwInt32: "extern" = None
    RwFrameGetPluginOffset(RwUInt32 pluginID)

    RwBool: "extern" = None
    RwFrameValidatePlugins(const RwFrame * frame)

    # Cloning
    extern RwFrame *
    _rwFrameCloneAndLinkClones(RwFrame * root)

    extern
    RwFrame *
    _rwFramePurgeClone(RwFrame *root)

    # RWPUBLICEND

    # Opening and closing
    extern void *
    _rwFrameClose(void *instance, RwInt32 offset, RwInt32 size)

    extern void *
    _rwFrameOpen(void *instance, RwInt32 offset, RwInt32 size)


    g_FrameRemoveCallback: "RwFrameCallBack" = None
    g_pDataClass: "void" = None

    # Getting Matrices
    _rwFrameGetLTM = lambda f: (&(f).ltm)

    # RWPUBLIC
    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif                          /* RWFRAME_H */
