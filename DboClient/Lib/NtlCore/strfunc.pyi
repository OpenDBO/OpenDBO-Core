# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/strfunc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/strfunc.h` (127 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     strfunc.h
#
# Abstract : Definition of enum strfunc_func
#
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd. or
# Canon Inc. to assist in its use or modification.
#
# Criterion Software ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 2000 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

# #ifndef __strfunc_H__  (preprocessor? i barely know her)
__strfunc_H__ = True

class RWS:  # namespace (namespaces are just classes if you squint)
    #
    #
    # \ingroup Stream
    #
    # RenderWare Studio Stream Functions- Remote function calls, this table defines the Id's of the functions
    # that can be called by the RenderWare Studio Workspace via the network link.
    #

    class strfunc_func(IntEnum):
        strfunc_VersionNumber = -1
        /**<  Used to identify the version number = auto()
        of this interface DWORD 0x0100 Revision 1.00 */ = auto()

        strfunc_Reset = 0
        /**<  Reset = auto()
        sent at start of stream = auto()
        used to purge system = auto()
        during a connect.*/ = auto()

        strfunc_Reserved1 = 1
        /**<  Reserved */ = auto()
        strfunc_Reserved2 = 2
        /**<  Reserved */ = auto()

        strfunc_SetDirectorsCameraMatrix = 3
        /**<  Positions Camera at new position defined by = auto()
        gfCameraMsg */ = auto()

        strfunc_CreateEntity = 4
        /**<  Create an entity = auto()
        typically calls ClassFactory::MakeNew */ = auto()
        strfunc_UpdateEntityAttributes = 5
        /**<  Update entity attributes = auto()
        typically calls = auto()
        CAttributeHandler::HandleAttributes */ = auto()

        strfunc_SetFrozenMode = 6
        /**<  Pause Game */ = auto()
        strfunc_SetRunningMode = 7
        /**<  Unpause Game */ = auto()

        strfunc_EnableDirectorsCamera = 8
        /**<  Enable the Directors Camera */ = auto()
        strfunc_DisableDirectorsCamera = 9
        /**<  Disble the Directors Camera */ = auto()

        strfunc_TextComment = 10
        /**<  Send a text message - useful for debugging streams */ = auto()

        strfunc_StartSystem = 11
        /**<  Start system = auto()
        during loading system is halted */ = auto()
        strfunc_StopSystem = 12
        /**<  Stop system */ = auto()

        strfunc_DeleteEntity = 13
        /**<  Delete one entity */ = auto()
        strfunc_DeleteAllEntities = 14
        /**<  Delete all entities = auto()
        sent prior to resending = auto()
        the entities to reset the scene */ = auto()

        strfunc_UnLoadAsset = 15
        /**<  Delete an asset */ = auto()

        strfunc_Shutdown = 16
        /**<  Shut down console */ = auto()
        strfunc_CloseConnection = 17
        /**<  Close connection to server */ = auto()
        strfunc_SendTestEvent = 18
        /**<  Send a test event message = auto()
        i.e. uses SendMsg */ = auto()

        strfunc_Reserved3 = 19
        /**<  Reserved */ = auto()

        strfunc_Reserved3b = 20
        /**<  Reserved */ = auto()

        strfunc_LoadAsset = 21
        /**<  Specifies a resource to be loaded via the = auto()
        current device = auto()
        equivalent to load file by reference.*/ = auto()

        strfunc_LoadEmbeddedAsset = 22
        /**<  UpLoad a resource = auto()
        same as strfunc_LoadResources = auto()
        but contains the actual data to be uploaded = auto()
        equivalent = auto()
        to load file by value.*/ = auto()

        strfunc_Reserved4 = 23
        /**<  Reserved */ = auto()

        strfunc_GetEntityMatrix = 24
        /**<  Workspace request for an entities transformation matrix = auto()
        to be sent to the editor. Note there is a special case = auto()
        where the Id is 0 meaning the current camera. */ = auto()

        strfunc_CustomData = 25
        /**<  A chunk containing custom data. */ = auto()

        strfunc_FunctionProfiler = 26
        /**<  Used by the function profiler for sending commands to = auto()
        the console.*/ = auto()

        strfunc_ResetEntity = 27
        /**<  Reset an entity. The chunk data consists of the full = auto()
        attribute packet for the entity = auto()
        as if it were = auto()
        being created for the first time. */ = auto()

        strFunc_PlacementNew = 28
        /**<  A chunk containing data refering to placement new = auto()
        information */ = auto()

        strfunc_Initialize = 29
        /**<  Initialise the framework for the start of a game. */ = auto()

        strfunc_UpdateAsset = 30
        /**<  Update resource = auto()
        typically calls = auto()
        CResourceHandler::Update */ = auto()

        strfunc_DynamicSequence = 31 /**< Sequence data provide from the workspace
        contains = auto()
        a sequence control data block for 'live update' of = auto()
        entities on the console. */ = auto()

    ChunkHeaderSize = 12
    class strfuncsend_func(IntEnum):  # Outgoing commands
        strfuncsend_NamedData = 0 /**< A command to send arbitrary data to workspace
        along with a string identifying the data type. */ = auto()
#namespace RWS

# #endif /*__strfunc_func_H__*/
