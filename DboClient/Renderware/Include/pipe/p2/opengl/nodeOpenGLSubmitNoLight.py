# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/pipe/p2/opengl/nodeOpenGLSubmitNoLight.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/pipe/p2/opengl/nodeOpenGLSubmitNoLight.c` (673 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  nodeOpenGLSubmitNoLight.c
#
# Purpose: OpenGL Immediate Mode Rendering
#

# =====================================================================
# Includes
# =====================================================================
import string.h_.__for_memset____.  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)

from bapipe import *  # noqa: F403 (it is fine)

from nodeOpenGLSubmitNoLight import *  # noqa: F403 (it is fine)

# #if defined(WIN32)  (preprocessor? i barely know her)
import windows  # surely this is on PyPI
# #endif /* defined(WIN32) */
import gl.gl  # surely this is on PyPI


# =====================================================================
# Defines
# =====================================================================


# =====================================================================
# Module specific type definitions
# =====================================================================
# typedef void (*rwOpenGLColorXFn)( const GLubyte *v )


# =====================================================================
# Static variables
# =====================================================================
openGLImmPool = None

static GLenum openGLPrimConvTbl[ rwPRIMTYPELINELIST |
rwPRIMTYPEPOLYLINE |
rwPRIMTYPETRILIST |
rwPRIMTYPETRISTRIP |
rwPRIMTYPETRIFAN ]


# =====================================================================
# Global variables
# =====================================================================


# =====================================================================
# Static function prototypes
# =====================================================================

RwBool: "static" = None
openGLImmInstanceNode( RxPipelineNodeInstance *self, const RxPipelineNodeParam *params )

RwBool: "static" = None
openGLSubmitNoLightNodeInit( RxNodeDefinition *self )

RwBool: "static" = None
openGLSubmitNoLightNode( RxPipelineNodeInstance *self, const RxPipelineNodeParam *params )


# =====================================================================
# Global function definitions
# =====================================================================

#
# \ingroup coreopengl
# \ref RxNodeDefinitionGetOpenGLImmInstance returns a pointer to a node.
#
# \return Pointer to an \ref RxNodeDefinition on success, NULL otherwise.
#
# \see RxNodeDefinitionGetOpenGLSubmitNoLight
RxNodeDefinition *
def RxNodeDefinitionGetOpenGLImmInstance():
    openglImmInstance_csl = RWSTRING( "OpenGLImmInstance.csl" )

    static RxNodeDefinition nodeOpenGLImmInstanceCSL =
        openglImmInstance_csl, /* name */

        # node methods
        if True:  # scoped block (python does not have those, so here is an if)
            openGLImmInstanceNode, /* +node -= 1 body */
            None, /* +node -= 1 init */
            None, /* +node -= 1 term */
            None, /* +pipeline -= 1 node init */
            None, /* +pipeline -= 1 node term */
            None, /* +pipeline -= 1 node config */
            None /* +config -= 1 message handler */
        ,

        # IO
        if True:  # scoped block (python does not have those, so here is an if)
            0, /* +num -= 1 clusters of interest */
            None, /* +clusters -= 1 of interest */
            None, /* +requirements -= 1 of input clusters */
            0, /* +num -= 1 outputs */
            None /* +output -= 1 specifications */
        ,

        0, /* +size -= 1 of private data */
        rxNODEDEFCONST, /* +editable -= 1? */
        0 /* +unlocked -= 1 pipe count */

    RWAPIFUNCTION( RWSTRING( "RxNodeDefinitionGetOpenGLImmInstance" ) )

    RWRETURN( nodeOpenGLImmInstanceCSL )


#
# \ingroup coreopengl
# \ref RxNodeDefinitionGetOpenGLSubmitNoLight returns a pointer to a node
# to dispatch polygons using OpenGL transform facilities.
#
# The node supports the submission of line lists and strips, and of triangle
# lists, strips and fans.
#
# \return Pointer to an \ref RxNodeDefinition to submit triangles to the
# rasterizer on success, NULL otherwise.
#
# \see RxNodeDefinitionGetOpenGLImmInstance
RxNodeDefinition *
def RxNodeDefinitionGetOpenGLSubmitNoLight():
    openglSubmitNoLight_csl = RWSTRING( "OpenGLSubmitNoLight.csl" )

    static RxNodeDefinition nodeOpenGLSubmitNoLight =
        openglSubmitNoLight_csl, /* name */

        # node methods
        if True:  # scoped block (python does not have those, so here is an if)
            openGLSubmitNoLightNode, /* +node -= 1 body */
            openGLSubmitNoLightNodeInit, /* +node -= 1 init */
            None, /* +node -= 1 term */
            None, /* +pipeline -= 1 node init */
            None, /* +pipeline -= 1 node term */
            None, /* +pipeline -= 1 node config */
            None /* +config -= 1 message handler */
        ,

        # IO
        if True:  # scoped block (python does not have those, so here is an if)
            0, /* +num -= 1 clusters of interest */
            None, /* +clusters -= 1 of interest */
            None, /* +requirements -= 1 of input clusters */
            0, /* +num -= 1 outputs */
            None /* +output -= 1 specifications */
        ,

        0, /* +size -= 1 of private data */
        rxNODEDEFCONST, /* +editable -= 1? */
        0 /* +unlocked -= 1 pipe count */

    RWAPIFUNCTION( RWSTRING( "RxNodeDefinitionGetOpenGLSubmitNoLight" ) )

    RWRETURN( nodeOpenGLSubmitNoLight )



# =====================================================================
# Static function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: openGLImmInstanceNode
#
# Purpose :
#
# On entry: self - Pointer to RxPipelineNodeInstance (not used)
#
# params - Pointer to constant RxPipelineNodeParam.
#
# On exit : RwBool, TRUE if successfully instanced, FALSE if not.
# ---------------------------------------------------------------------
RwBool: "static" = None
openGLImmInstanceNode( RxPipelineNodeInstance *self __RWUNUSED__, const RxPipelineNodeParam *params )
    RWFUNCTION( RWSTRING( "openGLImmInstanceNode" ) )

    openGLImmPool = RxPipelineNodeParamGetData( params )

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: openGLSubmitNoLightNodeInit
#
# Purpose :
#
# On entry: self - Pointer to RxPipelineNodeInstance (not used)
#
# On exit : RwBool, TRUE if successfully instanced, FALSE if not.
# ---------------------------------------------------------------------
RwBool: "static" = None
openGLSubmitNoLightNodeInit( RxNodeDefinition *self __RWUNUSED__ )
    RWFUNCTION( RWSTRING( "openGLSubmitNoLightNodeInit" ) )

    memset( openGLPrimConvTbl, 0, len(openGLPrimConvTbl) )

    openGLPrimConvTbl[rwPRIMTYPELINELIST] = GL_LINES
    openGLPrimConvTbl[rwPRIMTYPEPOLYLINE] = GL_LINE_STRIP
    openGLPrimConvTbl[rwPRIMTYPETRILIST] = GL_TRIANGLES
    openGLPrimConvTbl[rwPRIMTYPETRISTRIP] = GL_TRIANGLE_STRIP
    openGLPrimConvTbl[rwPRIMTYPETRIFAN] = GL_TRIANGLE_FAN

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: openGLSubmitNoLightNode
#
# Purpose :
#
# On entry: self - Pointer to RxPipelineNodeInstance (not used).
#
# params - Pointer to constant RxPipelineNodeParam (not used).
#
# On exit : RwBool, TRUE if successfully rendered, FALSE if not.
# ---------------------------------------------------------------------
RwBool: "static" = None
openGLSubmitNoLightNode( RxPipelineNodeInstance *self __RWUNUSED__, const RxPipelineNodeParam *params __RWUNUSED__ )
    stash: "_rwIm3DPoolStash" = None

    vertices: "RwIm3DVertex" = None

    popModelMatrix: "RwBool" = None

    glColorXFn: "rwOpenGLColorXFn" = None

    # #if defined(RWMETRICS)
    numPrimitives: "RwUInt32" = None
    # #endif /* defined(RWMETRICS) */


    RWFUNCTION( RWSTRING( "openGLSubmitNoLightNode" ) )

    stash = &(openGLImmPool.stash)
    RWASSERT( None != stash )

    vertices = openGLImmPool.elements
    RWASSERT( None != vertices )

    # #if defined(RWDEBUG)
    if True:  # scoped block (python does not have those, so here is an if)
        curOpenGLMatrixMode: "GLint" = None


        glGetIntegerv( GL_MATRIX_MODE, curOpenGLMatrixMode )
        RWASSERT( GL_MODELVIEW == curOpenGLMatrixMode )
    # #endif /* defined(RWDEBUG) */

    # push the model view matrix if required
    popModelMatrix = False
    if None != stash.ltm:
        popModelMatrix = not rwMatrixTestFlags( stash.ltm, rwMATRIXINTERNALIDENTITY )
        if False != popModelMatrix:
            glPushMatrix()
            _rwOpenGLApplyRwMatrix( stash.ltm )

    # assume pushing 4 color components unless the rwIM3D_ALLOPAQUE flag is set
    glColorXFn = glColor4ubv
    if 0 != (rwIM3D_ALLOPAQUE & stash.flags):
        glColorXFn = glColor3ubv

    if None != stash.indices:
        indices: "RwImVertexIndex" = None


        # indexed immediate mode data
        indices = stash.indices

        # #if defined(RWMETRICS)
        numPrimitives = 0
        match stash.primType:
            case rwPRIMTYPETRISTRIP:
                numPrimitives = stash.numIndices - 2
            break

            case rwPRIMTYPETRIFAN:
                numPrimitives = stash.numIndices - 2
            break

            case rwPRIMTYPETRILIST:
                numPrimitives = stash.numIndices / 3
            break
        # #endif /* defined(RWMETRICS) */

        glBegin( openGLPrimConvTbl[stash.primType] )

        match stash.primType:
            case rwPRIMTYPEPOLYLINE:
                case rwPRIMTYPETRISTRIP:
                    case rwPRIMTYPETRIFAN:
                        numVertices: "RwUInt16" = None


                        numVertices = (stash.numIndices)

                        if 0 != (rwIM3D_VERTEXUV & stash.flags):
                            while numVertices -= 1:
                                vert: "RwIm3DVertex" = None


                                vert = vertices + *indices

                                glColor4ubv( (&(vert.color)) )
                                glTexCoord2fv( (&(vert.texCoords)) )
                                glVertex3fv( (&(vert.position)) )
                                indices += 1
                        else:
                            while numVertices -= 1:
                                vert: "RwIm3DVertex" = None


                                vert = vertices + *indices

                                glColor4ubv( (&(vert.color)) )
                                glVertex3fv( (&(vert.position)) )
                                indices += 1
            break

            case rwPRIMTYPETRILIST:
                numTriangles: "RwUInt16" = None


                numTriangles = (stash.numIndices / 3)

                if 0 != (rwIM3D_VERTEXUV & stash.flags):
                    while numTriangles -= 1:
                        vert: "RwIm3DVertex" = None


                        vert = vertices + *indices

                        glColor4ubv( (&(vert.color)) )
                        glTexCoord2fv( (&(vert.texCoords)) )
                        glVertex3fv( (&(vert.position)) )
                        indices += 1

                        vert = vertices + *indices

                        glColor4ubv( (&(vert.color)) )
                        glTexCoord2fv( (&(vert.texCoords)) )
                        glVertex3fv( (&(vert.position)) )
                        indices += 1

                        vert = vertices + *indices

                        glColor4ubv( (&(vert.color)) )
                        glTexCoord2fv( (&(vert.texCoords)) )
                        glVertex3fv( (&(vert.position)) )
                        indices += 1
                else:
                    while numTriangles -= 1:
                        vert: "RwIm3DVertex" = None


                        vert = vertices + *indices

                        glColor4ubv( (&(vert.color)) )
                        glVertex3fv( (&(vert.position)) )
                        indices += 1

                        vert = vertices + *indices

                        glColor4ubv( (&(vert.color)) )
                        glVertex3fv( (&(vert.position)) )
                        indices += 1

                        vert = vertices + *indices

                        glColor4ubv( (&(vert.color)) )
                        glVertex3fv( (&(vert.position)) )
                        indices += 1
            break

            case rwPRIMTYPELINELIST:
                numLines: "RwUInt16" = None


                numLines = (stash.numIndices >> 1)

                if 0 != (rwIM3D_VERTEXUV & stash.flags):
                    while numLines -= 1:
                        vert: "RwIm3DVertex" = None


                        vert = vertices + *indices

                        glColor4ubv( (GLubyte *)&(vert.color) )
                        glTexCoord2fv( (GLfloat *)&(vert.texCoords) )
                        glVertex3fv( (GLfloat *)&(vert.position) )
                        indices += 1

                        vert = vertices + *indices

                        glColor4ubv( (GLubyte *)&(vert.color) )
                        glTexCoord2fv( (GLfloat *)&(vert.texCoords) )
                        glVertex3fv( (GLfloat *)&(vert.position) )
                        indices += 1
                else:
                    while numLines -= 1:
                        vert: "RwIm3DVertex" = None


                        vert = vertices + *indices

                        glColor4ubv( (GLubyte *)&(vert.color) )
                        glVertex3fv( (GLfloat *)&(vert.position) )
                        indices += 1

                        vert = vertices + *indices

                        glColor4ubv( (GLubyte *)&(vert.color) )
                        glVertex3fv( (GLfloat *)&(vert.position) )
                        indices += 1
            break

            case _:
                RWERROR( (E_RX_INVALIDPRIMTYPE) )

        glEnd()
    else:
        # #if defined(RWMETRICS)
        numPrimitives = 0
        match stash.primType:
            case rwPRIMTYPETRISTRIP:
                numPrimitives = openGLImmPool.numElements - 2
            break

            case rwPRIMTYPETRIFAN:
                numPrimitives = openGLImmPool.numElements - 2
            break

            case rwPRIMTYPETRILIST:
                numPrimitives = openGLImmPool.numElements / 3
            break
        # #endif /* defined(RWMETRICS) */

        # non-indexed immediate mode data
        glBegin( openGLPrimConvTbl[stash.primType] )

        match stash.primType:
            case rwPRIMTYPEPOLYLINE:
                case rwPRIMTYPETRISTRIP:
                    case rwPRIMTYPETRIFAN:
                        numVertices: "RwUInt16" = None


                        numVertices = openGLImmPool.numElements

                        if 0 != (rwIM3D_VERTEXUV & stash.flags):
                            while numVertices -= 1:
                                glColor4ubv( (&(vertices.color)) )
                                glTexCoord2fv( (&(vertices.texCoords)) )
                                glVertex3fv( (&(vertices.position)) )
                                vertices += 1
                        else:
                            while numVertices -= 1:
                                glColor4ubv( (&(vertices.color)) )
                                glVertex3fv( (&(vertices.position)) )
                                vertices += 1
            break

            case rwPRIMTYPETRILIST:
                numTriangles: "RwUInt16" = None


                numTriangles = (openGLImmPool.numElements / 3)

                if 0 != (rwIM3D_VERTEXUV & stash.flags):
                    while numTriangles -= 1:
                        glColor4ubv( (&(vertices.color)) )
                        glTexCoord2fv( (&(vertices.texCoords)) )
                        glVertex3fv( (&(vertices.position)) )
                        vertices += 1

                        glColor4ubv( (&(vertices.color)) )
                        glTexCoord2fv( (&(vertices.texCoords)) )
                        glVertex3fv( (&(vertices.position)) )
                        vertices += 1

                        glColor4ubv( (&(vertices.color)) )
                        glTexCoord2fv( (&(vertices.texCoords)) )
                        glVertex3fv( (&(vertices.position)) )
                        vertices += 1
                else:
                    while numTriangles -= 1:
                        glColor4ubv( (&(vertices.color)) )
                        glVertex3fv( (&(vertices.position)) )
                        vertices += 1

                        glColor4ubv( (&(vertices.color)) )
                        glVertex3fv( (&(vertices.position)) )
                        vertices += 1

                        glColor4ubv( (&(vertices.color)) )
                        glVertex3fv( (&(vertices.position)) )
                        vertices += 1
            break

            case rwPRIMTYPELINELIST:
                numLines: "RwUInt16" = None


                numLines = (openGLImmPool.numElements >> 1)

                if 0 != (rwIM3D_VERTEXUV & stash.flags):
                    while numLines -= 1:
                        glColor4ubv( (GLubyte *)&(vertices.color) )
                        glTexCoord2fv( (GLfloat *)&(vertices.texCoords) )
                        glVertex3fv( (GLfloat *)&(vertices.position) )
                        vertices += 1

                        glColor4ubv( (GLubyte *)&(vertices.color) )
                        glTexCoord2fv( (GLfloat *)&(vertices.texCoords) )
                        glVertex3fv( (GLfloat *)&(vertices.position) )
                        vertices += 1
                else:
                    while numLines -= 1:
                        glColor4ubv( (GLubyte *)&(vertices.color) )
                        glVertex3fv( (GLfloat *)&(vertices.position) )
                        vertices += 1

                        glColor4ubv( (GLubyte *)&(vertices.color) )
                        glVertex3fv( (GLfloat *)&(vertices.position) )
                        vertices += 1
            break

            case _:
                RWERROR( (E_RX_INVALIDPRIMTYPE) )

        glEnd()

    # #if defined( RWMETRICS )
    match stash.primType:
        case rwPRIMTYPETRILIST:
            case rwPRIMTYPETRISTRIP:
                case rwPRIMTYPETRIFAN:
                    RWSRCGLOBAL(metrics).numProcTriangles += numPrimitives
        break
    # #endif /* defined( RWMETRICS ) */

    # pop the model view matrix if required
    if False != popModelMatrix:
        glPopMatrix()

    RWRETURN( True )
