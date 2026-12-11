# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/opengl/openglpipe.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/opengl/openglpipe.h` (255 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  openglpipe.h
#
# Purpose: OpenGL Pipe Structure
#

# #if !defined( OPENGLPIPE_H )  (preprocessor? i barely know her)
OPENGLPIPE_H = True

# =====================================================================
# Includes
# =====================================================================
from bamesh import *  # noqa: F403 (it is fine)


# =====================================================================
# Defines
# =====================================================================

# =====================================================================
# Module specific type definitions
# =====================================================================

# RWPUBLIC

RxOpenGLResEntryHeader = struct RxOpenGLResEntryHeader
#
# \ingroup worldextensionsopengl
# \struct RxOpenGLResEntryHeader
# This structure contains OpenGL specific resource entry data.
@dataclass  # was a struct
class RxOpenGLResEntryHeader:
    self.serialNumber: "RwUInt16" = None
    /**< The mesh header serial number */
    self.numMeshes: "RwUInt16" = None
    /**< The number of meshes */


RxOpenGLMeshInstanceData = struct RxOpenGLMeshInstanceData
#
# \ingroup worldextensionsopengl
# \struct RxOpenGLMeshInstanceData
# This structure contains the information necessary to describe an instanced
# mesh using OpenGL.
@dataclass  # was a struct
class RxOpenGLMeshInstanceData:
    self.primType: "RwUInt32" = None
    /**< OpenGL primitive type */

    self.vertexDesc: "RwUInt32" = None
    /**< Vertex description - equivalent to
    * \ref RpGeometryFlag or \ref
    * RpWorldFlag */

    self.vertexStride: "RwUInt32" = None
    /**< Stride of the vertex data
    * in bytes */

    self.numVertices: "RwUInt32" = None
    /**< Number of vertices in the mesh */

    self.vertexDataSize: "RwUInt32" = None
    /**< Size of the vertex data in bytes */

    self.sysMemVertexData: "RwUInt8" = None
    /**< Vertex data in system memory,
    * None if not used */

    void *vidMemVertexData; /**< Vertex data in video memory (fast * write-only memory), None if not
    * used */

    self.vidMemDataIsStatic: "RwBool" = None
    /**< If vertex data is in video memory,
    * True if a static block, False if
    * dynamic */

    self.displayList: "RwUInt32" = None
    /**< OpenGL display list name, 0 if
    * there is no display list */

    self.vaoName: "RwUInt32" = None
    /**< Name of the ATI Vertex Array
    * object, or 0 if there is no VAO */

    self.minVertexIdx: "RwUInt32" = None
    /**< Minimum vertex index */

    self.numIndices: "RwUInt32" = None
    /**< Number of indices in the mesh */

    self.indexData: "RxVertexIndex" = None
    /**< Index data array */

    self.remapVertexData: "RwBool" = None
    /**< Vertex data was remapped to reduce
    * vertex array sizes */

    self.material: "RpMaterial" = None
    /**< Pointer to the mesh's material*/

    self.vertexAlpha: "RwBool" = None
    /**< True if there are vertices in self
    * mesh with alpha < 255, False
    * otherwise */

    self.position: "RwUInt8" = None
    /**< \ref RwUInt8 pointer containing
    * the address, or offset, of the
    * start of the position data for
    * self mesh */

    self.normal: "RwUInt8" = None
    /**< \ref RwUInt8 pointer containing
    * the address, or offset, of the
    * start of the normal data for self
    * mesh */

    self.color: "RwUInt8" = None
    /**< \ref RwUInt8 pointer containing
    * the address, or offset, of the
    * start of the color data for self
    * mesh */

    self.texCoord = [None] * rwMAXTEXTURECOORDS  # was RwUInt8[rwMAXTEXTURECOORDS]
    # < Array of \ref RwUInt8 pointers
    # containing the address, or offset,
    # of each texture coordinate set
    # for this mesh


#
# \ingroup worldextensionsopengl
# \ref RxOpenGLAllInOneInstanceCallBack callback function to instance a mesh.
#
# \param object Void pointer to the original object (atomic or world sector).
#
# \param instanceData Pointer to \ref RxOpenGLMeshInstanceData containing
# instance data.
#
# \param instanceDLandVA Constant \ref RwBool, TRUE to (potentially)
# instance both display lists and vertex arrays, or FALSE to instance the
# most suitable type.
#
# \param reinstance Constant \ref RwBool indicating whether an instance or a reinstance
# should occur.
#
# \return RwBool, TRUE if successfully instanced the mesh, FALSE otherwise.
# typedef RwBool (*RxOpenGLAllInOneInstanceCallBack)( void *object, RxOpenGLMeshInstanceData *instanceData, const RwBool instanceDLandVA, const RwBool reinstance )

#
# \ingroup worldextensionsopengl
# \ref RxOpenGLAllInOneReinstanceCallBack callback function to reinstance a mesh.
#
# \param object Void pointer to the original object (atomic or world sector).
#
# \param resEntry Pointer to the \ref RwResEntry of the last instance of \e object.
#
# \param meshHeader Pointer to constant \ref RpMeshHeader describing the meshes to reinstance.
#
# \param instanceDLandVA Constant \ref RwBool, TRUE to (potentially) instance both display lists
# and vertex arrays, or FALSE to instance the most suitable type.
#
# \param instanceCB Pointer to \ref RxOpenGLAllInOneInstanceCallBack used to execute
# the reinstancing.
#
# \return RwBool, TRUE if successfully reinstanced the mesh, FALSE otherwise.
# typedef RwBool (*RxOpenGLAllInOneReinstanceCallBack)( void *object, RwResEntry *resEntry, const RpMeshHeader *meshHeader, const RwBool instanceDLandVA, RxOpenGLAllInOneInstanceCallBack instanceCB )

#
# \ingroup worldextensionsopengl
# \ref RxOpenGLAllInOneLightingCallBack callback function to apply lighting
# to an object.
#
# \param object Void pointer to the original object (atomic or world sector).
#
# typedef void (*RxOpenGLAllInOneLightingCallBack)( void *object )

#
# \ingroup worldextensionsopengl
# \ref RxOpenGLAllInOneRenderCallBack callback function to render an object.
#
# \param repEntry Pointer to the \ref RwResEntry of the last instance of \e object.
#
# \param object Void pointer to the original object (atomic or world sector).
#
# \param type Constant \ref RwUInt32 containing rpATOMIC or rwSECTORATOMIC,
# depending on what the \e object is.
#
# \param flags Constant \ref RwUInt32 containing \ref RpGeometryFlag's or \ref RpWorldFlag's,
# depending on what the \e object is.
#
# typedef void (*RxOpenGLAllInOneRenderCallBack)( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags )

# #if defined( __cplusplus )
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined( __cplusplus ) */

    # =====================================================================
    # Extern variables
    # =====================================================================

    # =====================================================================
    # Extern function prototypes
    # =====================================================================

    # instance callbacks
    void: "extern" = None
    RxOpenGLAllInOneSetInstanceCallBack( RxPipelineNode *node, RxOpenGLAllInOneInstanceCallBack instanceCB )

    RxOpenGLAllInOneInstanceCallBack: "extern" = None
    RxOpenGLAllInOneGetInstanceCallBack( RxPipelineNode *node )

    # reinstance callbacks
    void: "extern" = None
    RxOpenGLAllInOneSetReinstanceCallBack( RxPipelineNode *node, RxOpenGLAllInOneReinstanceCallBack reinstanceCB )

    RxOpenGLAllInOneReinstanceCallBack: "extern" = None
    RxOpenGLAllInOneGetReinstanceCallBack( RxPipelineNode *node )

    # lighting callbacks
    void: "extern" = None
    RxOpenGLAllInOneSetLightingCallBack( RxPipelineNode *node, RxOpenGLAllInOneLightingCallBack lightingCB )

    RxOpenGLAllInOneLightingCallBack: "extern" = None
    RxOpenGLAllInOneGetLightingCallBack( RxPipelineNode *node )

    # render callbacks
    void: "extern" = None
    RxOpenGLAllInOneSetRenderCallBack( RxPipelineNode *node, RxOpenGLAllInOneRenderCallBack renderCB )

    RxOpenGLAllInOneRenderCallBack: "extern" = None
    RxOpenGLAllInOneGetRenderCallBack( RxPipelineNode *node )

    # instancing both display lists and vertex arrays
    void: "extern" = None
    RxOpenGLAllInOneSetInstanceDLandVA( RxPipelineNode *node, const RwBool instanceDLandVA )

    RwBool: "extern" = None
    RxOpenGLAllInOneGetInstanceDLandVA( RxPipelineNode *node )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# RWPUBLICEND

# #endif /* !defined( OPENGLPIPE_H ) */
