# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskin2/win/x86matbl.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskin2/win/x86matbl.c` (893 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  :   x86matbl.c                                                  *
# *
# Purpose :   Intel x86 matrix-blending functions                         *
# *

#
# Includes

from rpplugin import *  # noqa: F403 (it is fine)
from rwcore import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rpskin import *  # noqa: F403 (it is fine)
from skin import *  # noqa: F403 (it is fine)
from x86matbl import *  # noqa: F403 (it is fine)

#
# Local Types

#
# Local (Static) Prototypes

#
# Local Defines

# #if (defined(__VECTORC__))  (preprocessor? i barely know her)
not0 = -1
# #endif /* (defined(__VECTORC__)) */

# #if (!defined(not0))
not0 = not 0
# #endif /* (!defined(not0)) */

# #if (!defined(NOASM))

mat_mxx = 0
mat_mxy = 4
mat_mxz = 8
mat_myx = 16
mat_myy = 20
mat_myz = 24
mat_mzx = 32
mat_mzy = 36
mat_mzz = 40
mat_mwx = 48
mat_mwy = 52
mat_mwz = 56

_rwV3d_nX = 0
_rwV3d_nY = 4
_rwV3d_nZ = 8
sizeof_rwV3d = 12

sizeof_RwMatrixWeights = 16

sizeof_RwUInt32 = 4

sizeof_RwReal = 4

# #else /* !defined(NOASM) */

FLOATASINT = lambda f: (*((const RwInt32 *)&(f)))

MATRIXPROCESSX = lambda m, o, w: None
( ( (m.right.x * o.x) + \ (m.up.x * o.y) + \ (m.at.x * o.z) + \ (m.pos.x) ) * w )

MATRIXPROCESSY = lambda m, o, w: None
( ( (m.right.y * o.x) + \ (m.up.y * o.y) + \ (m.at.y * o.z) + \ (m.pos.y) ) * w )

MATRIXPROCESSZ = lambda m, o, w: None
( ( (m.right.z * o.x) + \ (m.up.z * o.y) + \ (m.at.z * o.z) + \ (m.pos.z) ) * w )

MATRIXSKIN = lambda v, m, o, w: None
MACRO_START \
{ \
v.x = MATRIXPROCESSX( m, o, w ); \
v.y = MATRIXPROCESSY( m, o, w ); \
v.z = MATRIXPROCESSZ( m, o, w ); \
\
MACRO_STOP

MATRIXPLUSSKIN = lambda v, m, o, w: None
MACRO_START \
{ \
v.x += MATRIXPROCESSX( m, o, w ); \
v.y += MATRIXPROCESSY( m, o, w ); \
v.z += MATRIXPROCESSZ( m, o, w ); \
\
MACRO_STOP

MATRIXNORMALPROCESSX = lambda m, o, w: None
( ( (m.right.x * o.x) + \ (m.up.x * o.y) + \ (m.at.x * o.z) ) * w )

MATRIXNORMALPROCESSY = lambda m, o, w: None
( ( (m.right.y * o.x) + \ (m.up.y * o.y) + \ (m.at.y * o.z) ) * w )

MATRIXNORMALPROCESSZ = lambda m, o, w: None
( ( (m.right.z * o.x) + \ (m.up.z * o.y) + \ (m.at.z * o.z) ) * w )

MATRIXNORMALSKIN = lambda n, m, o, w: None
MACRO_START \
{ \
n.x = MATRIXNORMALPROCESSX( m, o, w ); \
n.y = MATRIXNORMALPROCESSY( m, o, w ); \
n.z = MATRIXNORMALPROCESSZ( m, o, w ); \
\
MACRO_STOP

MATRIXNORMALPLUSSKIN = lambda n, m, o, w: None
MACRO_START \
{ \
n.x += MATRIXNORMALPROCESSX( m, o, w ); \
n.y += MATRIXNORMALPROCESSY( m, o, w ); \
n.z += MATRIXNORMALPROCESSZ( m, o, w ); \
\
MACRO_STOP

# #endif /* !defined(NOASM) */

#
# Globals (across program)

#
# Local (static) Globals

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

# 

#
# _rpSkinPrepareAtomicMatrix
#
# Purpose: Setup matrices for skinning.
#
# On entry: atomic    - Pointer to RpAtomic containing geometry data
# skin      - Pointer to RpSkin containing bones and weights data
# hierarchy - Pointer to RpHAnimHierarchy
# On exit : Pointer to RwMatrix, which is the base of the array of skinning matrices
# or NULL if there is no skinning data.
RwMatrix *
_rpSkinPrepareAtomicMatrix(RpAtomic *atomic, RpSkin *skin, RpHAnimHierarchy *hierarchy)
    matrixArray = None

    RWFUNCTION(RWSTRING("_rpSkinPrepareAtomicMatrix"))
    RWASSERT(atomic)

    if None != hierarchy:
        i: "RwInt32" = None
        skinToBone: "RwMatrix" = None

        matrixArray = _rpSkinGlobals.matrixCache.aligned

        # Get the bone information.
        skinToBone = RpSkinGetSkinToBoneMatrices(skin)
        RWASSERT(None != skinToBone)

        if hierarchy.flags & rpHANIMHIERARCHYNOMATRICES:
            frame: "RwFrame" = None
            ltm: "RwMatrix" = None

            inverseAtomicLTM: "RwMatrix" = None
            temmatrix: "RwMatrix" = None
            i: "RwInt32" = None

            frame = RpAtomicGetFrame(atomic)
            RWASSERT(None != frame)
            ltm = RwFrameGetLTM(frame)
            RWASSERT(None != ltm)

            RwMatrixInvert(inverseAtomicLTM, ltm)

            for i in range(0, hierarchy.numNodes):
                node: "RwFrame" = None
                ltm: "RwMatrix" = None

                node = hierarchy.pNodeInfo[i].pFrame
                RWASSERT(None != node)
                ltm = RwFrameGetLTM(node)
                RWASSERT(None != ltm)

                RwMatrixMultiply( temmatrix, skinToBone[i], ltm )
                RwMatrixMultiply( matrixArray[i], temmatrix, inverseAtomicLTM )
        elif hierarchy.flags & rpHANIMHIERARCHYLOCALSPACEMATRICES:
            for i in range(0, hierarchy.numNodes):
                RwMatrixMultiply( matrixArray[i], skinToBone[i], &(hierarchy.pMatrixArray[i]) )
        else:
            inverseAtomicLTM: "RwMatrix" = None
            temmatrix: "RwMatrix" = None

            RwMatrixInvert(inverseAtomicLTM, RwFrameGetLTM(RpAtomicGetFrame (atomic)))

            for i in range(0, hierarchy.numNodes):
                RwMatrixMultiply( temmatrix, skinToBone[i], &(hierarchy.pMatrixArray[i]) )
                RwMatrixMultiply( matrixArray[i], temmatrix, inverseAtomicLTM )

    RWRETURN(matrixArray)

#
# _rpSkinPrepareAtomicMatrixWorldSpace
#
# Purpose: Setup matrices for skinning.
#
# On entry: atomic    - Pointer to RpAtomic containing geometry data
# skin      - Pointer to RpSkin containing bones and weights data
# hierarchy - Pointer to RpHAnimHierarchy
# On exit : Pointer to RwMatrix, which is the base of the array of skinning matrices
# or NULL if there is no skinning data.
RwMatrix *
_rpSkinPrepareAtomicMatrixWorldSpace(RpAtomic *atomic, RpSkin *skin, RpHAnimHierarchy *hierarchy)
    matrixArray = None

    RWFUNCTION(RWSTRING("_rpSkinPrepareAtomicMatrixWorldSpace"))
    RWASSERT(atomic)

    if None != hierarchy:
        i: "RwInt32" = None
        skinToBone: "RwMatrix" = None

        matrixArray = _rpSkinGlobals.matrixCache.aligned

        # Get the bone information.
        skinToBone = RpSkinGetSkinToBoneMatrices(skin)
        RWASSERT(None != skinToBone)

        if hierarchy.flags & rpHANIMHIERARCHYNOMATRICES:
            for i in range(0, hierarchy.numNodes):
                const RwMatrix *ltm =
                RwFrameGetLTM(hierarchy.pNodeInfo[i].pFrame)

                RWASSERT(None != ltm)

                RwMatrixMultiply( matrixArray[i], skinToBone[i], ltm )
        elif hierarchy.flags & rpHANIMHIERARCHYLOCALSPACEMATRICES:
            const RwMatrix *localToWorld =
            RwFrameGetLTM(RpAtomicGetFrame(atomic))

            temmatrix: "RwMatrix" = None

            for i in range(0, hierarchy.numNodes):
                RwMatrixMultiply( temmatrix, skinToBone[i], &(hierarchy.pMatrixArray[i]) )

                RwMatrixMultiply( matrixArray[i], temmatrix, localToWorld )
        else:
            for i in range(0, hierarchy.numNodes):
                RwMatrixMultiply( matrixArray[i], skinToBone[i], &(hierarchy.pMatrixArray[i]) )

    RWRETURN(matrixArray)

# #if (defined(RWDEBUG) && !defined(NOASM))

void
_rpSkinIntelx86ConfirmConstants(void)
    RWFUNCTION( RWSTRING( "_rpSkinIntelx86ConfirmConstants" ) )

    # checking RwMatrix magic number offsets
    RWASSERT( mat_mxx == offsetof(RwMatrix,right.x) )
    RWASSERT( mat_mxy == offsetof(RwMatrix,right.y) )
    RWASSERT( mat_mxz == offsetof(RwMatrix,right.z) )
    RWASSERT( mat_myx == offsetof(RwMatrix,up.x) )
    RWASSERT( mat_myy == offsetof(RwMatrix,up.y) )
    RWASSERT( mat_myz == offsetof(RwMatrix,up.z) )
    RWASSERT( mat_mzx == offsetof(RwMatrix,at.x) )
    RWASSERT( mat_mzy == offsetof(RwMatrix,at.y) )
    RWASSERT( mat_mzz == offsetof(RwMatrix,at.z) )
    RWASSERT( mat_mwx == offsetof(RwMatrix,pos.x) )
    RWASSERT( mat_mwy == offsetof(RwMatrix,pos.y) )
    RWASSERT( mat_mwz == offsetof(RwMatrix,pos.z) )

    # checking RwV3d magic number offsets
    RWASSERT( _rwV3d_nX == offsetof(RwV3d,x) )
    RWASSERT( _rwV3d_nY == offsetof(RwV3d,y) )
    RWASSERT( _rwV3d_nZ == offsetof(RwV3d,z) )
    RWASSERT( sizeof_rwV3d == len(RwV3d) )

    # checking RwMatrixWeights magic numbers
    RWASSERT( sizeof_RwMatrixWeights == len(RwMatrixWeights) )

    # checking RwUInt32 magic numbers
    RWASSERT( sizeof_RwUInt32 == len(RwUInt32) )

    # checking RwReal magic numbers
    RWASSERT( sizeof_RwReal == len(RwReal) )

    RWRETURNVOID()

# #endif /* !defined(NOASM) && defined(RWDEBUG) */

# #if (!defined(NOASM))

#
# _rpSkinIntelx86MatrixBlend
#
# Assembler encapsulated matrix blending.
# Register usage:
#
# eax         1) pointer to vertices to write to
# 2) pointer to normals to write to
# 3) temporary result storage
#
# ebx         pointer to current skinning RwMatrix
#
# ecx         vertex counter
#
# edx         1) pointer to vertices to read from
# 2) pointer to normals to read from
#
# edi         pointer to current skin weights
#
# esi         1) pointer to index of current skin matrix
# 2) boolean to indicate whether the blending is
# using the first weight or not (to assign rather than add) [0 == not first weight, ~0 == first weight]
#
# Note: Doesn't check whether w0 = 1.0. This might be faster, but difficult
# to implement in the manner used. (Useful because w0+w1+w2+w3 = 1)
#
# Inputs :   pSkin->totalVertices        number of vertices
# pSkin->pMatrixWeightsMap    array of matrix weights
# pSkin->pMatrixIndexMap      array of matrix indices
# pMatrixArray                array of matrices
# pVertices                   array of vertices to write to
# pOriginalVertices           array of vertices to read from
# pNormals                    array of normals to write to
# pOriginalNormals            array of normals to read from
#
# Outputs:   Nothing
#

void
_rpSkinIntelx86MatrixBlend( RwInt32 numVertices __RWUNUSED__, const RwMatrixWeights *matrixWeightsMap __RWUNUSED__, const RwUInt32 *matrixIndexMap __RWUNUSED__, const RwMatrix *matrixArray __RWUNUSED__, RwV3d *vertices __RWUNUSED__, const RwV3d *originalVertices __RWUNUSED__, RwV3d *normals __RWUNUSED__, const RwV3d *originalNormals __RWUNUSED__, RwUInt32 stride __RWUNUSED__ )
    RwInt32 vertexOffset __RWUNUSED__

    RWFUNCTION( RWSTRING( "_rpSkinIntelx86MatrixBlend" ) )

    # #if !defined(__GNUC__)
    __asm
        ecx: "push" = None
        need the counter
        mov ecx, dword ptr [numVertices]
        loop counter for number of vertices

        edi: "push" = None
        data index for weights map
        mov edi, sizeof_RwMatrixWeights ; len(RwMatrixWeights)
        imul edi, ecx
        numVertices: "sizeof_RwMatrixWeights" = None
        sub edi, sizeof_RwMatrixWeights ; sizeof_RwMatrixWeights * (numVertices - 1)
        add edi, dword ptr [matrixWeightsMap]
        offset to last set of RwMatrixWeights

        esi: "push" = None
        data index for index map
        mov esi, sizeof_RwUInt32 ; len(RwUInt32)
        imul esi, ecx ; len(RwUInt32) * numVertices
        sub esi, sizeof_RwUInt32 ; len(RwUInt32) * (numVertices - 1)
        add esi, dword ptr [matrixIndexMap]
        offset to last set of matrix indices

        eax: "push" = None
        we will always need it
        ebx: "push" = None
        for the matrix
        edx: "push" = None
        for vertices and originalVertices

        mov eax, stride
        imul eax, ecx
        numVertices: "stride" = None
        sub eax, stride ; stride * (numVertices - 1)
        mov vertexOffset, eax
        save the independent vertex offset

        mov edx, sizeof_rwV3d ; len(RwV3d)
        imul edx, ecx
        numVertices: "sizeof_rwV3d" = None
        sub edx, sizeof_rwV3d ; sizeof_rwV3d * (numVertices - 1)
        add edx, dword ptr [originalVertices]
        offset to last read vertex

        weight1:
            pass  # TODO(snake): port the rest of this
        edi: "push" = None
        store the current weight map index

        cmp dword ptr [edi], 0
        compare w0 with 0
        nextVertex: "jle" = None
        raise GotoError('nextVertex if w0 <= 0')  # python does not do goto. we are sorry.

        mov ebx, [esi]
        = offset to last set of matrix indices
        and ebx, 255
        mask out everything but the first 8 bits
        shl ebx, 6 ; * 64 (where 64 is sizeofadd ebx, dword ptr [matrixArray] ; offset to the appropriate matrix mov eax, dword ptr [vertexOffset] ; set up eax to point to the offset add eax, dword ptr [vertices] ; of the vertex to write to push esi ; save the matrix index offset mov esi, not0 ; now indicates the first weight call blendPoints ; blend the vertex points mov eax, dword ptr [normals] ; load the normals pointer into eax cmp eax, 0 ; if the pointer is None je short weight2 ; do not do the normal calculations add eax, dword ptr [vertexOffset] ; set up eax to the normal to write to sub edx, dword ptr [originalVertices] ; set up edx to point to the offset add edx, dword ptr [originalNormals] ; of the normals to read from call blendNormals ; blend the vertex normals sub edx, dword ptr [originalNormals] ; reset edx to point to the offset of add edx, dword ptr [originalVertices] ; the vertices to read from weight2: pop esi ; restore the matrix index offset add edi, sizeof_RwReal ; move to the next weight cmp dword ptr [edi], 0 ; compare w1 with 0 jle nextVertex ; goto nextVertex if w1 <= 0 mov ebx, [esi] ; = offset to last set of matrix indices shr ebx, 8 ; right shift the offset by 8 and ebx, 255 ; mask out everything but the first 8 bits shl ebx, 6 ; * 64 (where 64 is sizeofadd ebx, dword ptr [matrixArray] ; offset to the appropriate matrix mov eax, dword ptr [vertexOffset] ; set up eax to point add eax, dword ptr [vertices] ; vertex to write push esi ; save the matrix index offset mov esi, 0 ; now indicates the first weight call blendPoints ; blend the vertex points mov eax, dword ptr [normals] ; load the normals pointer into eax cmp eax, 0 ; if the pointer is None je short weight3 ; do not do the normal calculations add eax, dword ptr [vertexOffset] ; set up eax to the normal to write to sub edx, dword ptr [originalVertices] ; set up edx to point to the offset add edx, dword ptr [originalNormals] ; of the normals to read from call blendNormals ; blend the vertex normals sub edx, dword ptr [originalNormals] ; reset edx to point to the offset of add edx, dword ptr [originalVertices] ; the vertices to read from weight3: pop esi ; restore the matrix index offset add edi, sizeof_RwReal ; move to the next weight cmp dword ptr [edi], 0 ; compare w2 with 0 jle nextVertex ; goto nextVertex if w2 <= 0 mov ebx, [esi] ; = offset to last set of matrix indices shr ebx, 16 ; right shift the offset by 16 and ebx, 255 ; mask out everything but the first 8 bits shl ebx, 6 ; * 64 (where 64 is sizeofadd ebx, dword ptr [matrixArray] ; offset to the appropriate matrix mov eax, dword ptr [vertexOffset] ; set up eax to point add eax, dword ptr [vertices] ; vertex to write push esi ; save the matrix index offset mov esi, 0 ; now indicates the first weight call blendPoints ; blend the vertex points

        mov eax, dword ptr [normals]
        load the normals pointer into eax
        cmp eax, 0
        if the pointer is None
        je short weight4
        do not do the normal calculations

        add eax, dword ptr [vertexOffset]
        set up eax to the normal to write to
        sub edx, dword ptr [originalVertices]
        set up edx to point to the offset
        add edx, dword ptr [originalNormals]
        of the normals to read from

        blendNormals: "call" = None
        blend the vertex normals

        sub edx, dword ptr [originalNormals]
        reset edx to point to the offset of
        add edx, dword ptr [originalVertices]
        the vertices to read from

        weight4:
            pass  # TODO(snake): port the rest of this
        esi: "pop" = None
        restore the matrix index offset

        add edi, sizeof_RwReal
        move to the next weight
        cmp dword ptr [edi], 0
        compare w3 with 0
        jle short nextVertex
        raise GotoError('nextVertex if w3 <= 0')  # python does not do goto. we are sorry.

        mov ebx, [esi]
        = offset to last set of matrix indices
        shr ebx, 24
        right shift the offset by 24
        and ebx, 255
        mask out everything but the first 8 bits
        shl ebx, 6 ; * 64 (where 64 is sizeofadd ebx, dword ptr [matrixArray] ; offset to the appropriate matrix mov eax, dword ptr [vertexOffset] ; set up eax to point add eax, dword ptr [vertices] ; vertex to write push esi ; save the matrix index offset mov esi, 0 ; now indicates the first weight call blendPoints ; blend the vertex points mov eax, dword ptr [normals] ; load the normals pointer into eax cmp eax, 0 ; if the pointer is None je short pre_nextVertex ; do not do the normal calculations add eax, dword ptr [vertexOffset] ; set up eax to the normal to write to sub edx, dword ptr [originalVertices] ; set up edx to point to the offset add edx, dword ptr [originalNormals] ; of the normals to read from call blendNormals ; blend the vertex normals sub edx, dword ptr [originalNormals] ; reset edx to point to the offset of add edx, dword ptr [originalVertices] ; the vertices to read from pre_nextVertex: pop esi ; restore the matrix index offset nextVertex: pop edi ; restore the previous weight map index mov eax, dword ptr [vertexOffset] sub edx, sizeof_rwV3d ; previous RwV3d sub eax, dword ptr [stride] ; reduce the vertex offset mov dword ptr [vertexOffset], eax sub edi, sizeof_RwMatrixWeights ; previous RwMatrixWeights sub esi, sizeof_RwUInt32 ; previous matrix indices dec ecx ; numVertices -= 1 jne weight1 ; move onto the next vertex jmp finishedSkin blendPoints: fld dword ptr [edx + _rwV3d_nX] ; := ufld dword ptr [ebx + mat_mxx] ; := Rfmul st(0), st(1) ; := u(x) * R(x), keep uon the stack fld dword ptr [ebx + mat_mxy] ; := Rfmul st(0), st(2) ; := u(x) * R(y), keep uon the stack fld dword ptr [ebx + mat_mxz] ; := Rfmulp st(3), st(0) ; := u(x) * Rfld dword ptr [edx + _rwV3d_nY] ; := ufld dword ptr [ebx + mat_myx] ; := Ufmul st(0), st(1) ; := u(y) * U(x), keep uon the stack faddp st(3), st(0) ; := u(x) * R(x) + u(y) * Ufld dword ptr [ebx + mat_myy] ; := Ufmul st(0), st(1) ; := u(y) * U(y), keep uon the stack faddp st(2), st(0) ; := u(x) * R(y) + u(y) * Ufld dword ptr [ebx + mat_myz] ; := Ufmulp st(1), st(0) ; := u(y) * Ufaddp st(3), st(0) ; := u(x) * R(z) + u(y) * Ufld dword ptr [edx + _rwV3d_nZ] ; := ufld dword ptr [ebx + mat_mzx] ; := Afmul st(0), st(1) ; := u(z) * A(x), keep uon the stack faddp st(3), st(0) ; := u(x) * R(x) + u(y) * U(x) + u(z) * Afld dword ptr [ebx + mat_mwx] ; := Pfaddp st(3), st(0) ; := u(x) * R(x) + u(y) * U(x) + u(z) * A(x) + Pfld dword ptr [ebx + mat_mzy] ; := Afmul st(0), st(1) ; := u(z) * A(y), keep uon the stack fld dword ptr [edi] ; := weight fmulp st(4), st(0) ; := weight * (u(x) * R(x) + u(y) * U(x) + u(z) * A(x) + P(x)), pop weight faddp st(2), st(0) ; := u(x) * R(y) + u(y) * U(y) + u(z) * Afld dword ptr [ebx + mat_mwy] ; := Pfaddp st(2), st(0) ; := u(x) * R(y) + u(y) * U(y) + u(z) * A(y) + P(y)
        fld dword ptr [ebx + mat_mzz] ; := A(z)
        def st(st=u(z) * A(z) -> "fmulp":
            fld dword ptr [edi]
            := weight
        fmulp st(2), st(0) ; := weight * (u(x) * R(y) + u(y) * U(y) + u(z) * A(y) + P(y)), pop weight
        def st(st=u(x) * R(z) + u(y) * U(z) + u(z) * A(z) -> "faddp":
            fld dword ptr [ebx + mat_mwz] ; := P(z)
        def st(st=u(x) * R(z) + u(y) * U(z) + u(z) * A(z) + P(z) -> "faddp":

            cmp esi, 0 ; compare esi (first weight or not?)
        jne short blendPoints_firstweight

        fld dword ptr [eax + _rwV3d_nX] ; := v(x)
        def st(st=v(x) + weight * (u(x) * R(x) + u(y) * U(x) + u(z) * A(x) + P(x)), pop v(x) -> "faddp":
            fld dword ptr [edi]
            := weight
        fmulp st(3), st(0) ; := weight * ( u(x) * R(z) + u(y) * U(z) + u(z) * A(z) + P(z)), pop weight
        fld dword ptr [eax + _rwV3d_nY] ; := v(y)
        def st(st=v(y) + weight * (u(x) * R(y) + u(y) * U(y) + u(z) * A(y) + P(y)), pop v(y) -> "faddp":

            def st(st) -> "fxch":
                fstp dword ptr [eax + _rwV3d_nX] ; v(x) = st(0)
        fld dword ptr [eax + _rwV3d_nZ] ; := v(z)
        def st(st=v(z) + weight * (u(x) * R(z) + u(y) * U(z) + u(z) * A(z) + P(z)), pop v(z) -> "faddp":
            fstp dword ptr [eax + _rwV3d_nY] ; v(y) = st(1)
        fstp dword ptr [eax + _rwV3d_nZ] ; v(z) = st(2)
        ret

        blendPoints_firstweight:
            pass  # TODO(snake): port the rest of this
        def st(st) -> "fxch":
            fstp dword ptr [eax + _rwV3d_nX] ; v(x) = st(0)
        fld dword ptr [edi]
        := weight
        fmulp st(2), st(0) ; := weight * ( u(x) * R(z) + u(y) * U(z) + u(z) * A(z) + P(z)), pop weight
        fstp dword ptr [eax + _rwV3d_nY] ; v(y) = st(1)
        fstp dword ptr [eax + _rwV3d_nZ] ; v(z) = st(2)
        ret

        blendNormals:
            pass  # TODO(snake): port the rest of this
        fld dword ptr [edx + _rwV3d_nX] ; := u(x)
        fld dword ptr [ebx + mat_mxx] ; := R(x)
        fmul st(0), st(1) ; := u(x) * R(x), keep uon the stack
        fld dword ptr [ebx + mat_mxy] ; := R(y)
        fmul st(0), st(2) ; := u(x) * R(y), keep uon the stack
        fld dword ptr [ebx + mat_mxz] ; := R(z)
        def st(st=u(x) * R(z) -> "fmulp":

            fld dword ptr [edx + _rwV3d_nY] ; := u(y)
        fld dword ptr [ebx + mat_myx] ; := U(x)
        fmul st(0), st(1) ; := u(y) * U(x), keep uon the stack
        def st(st=u(x) * R(x) + u(y) * U(x) -> "faddp":
            fld dword ptr [ebx + mat_myy] ; := U(y)
        fmul st(0), st(1) ; := u(y) * U(y), keep uon the stack
        def st(st=u(x) * R(y) + u(y) * U(y) -> "faddp":
            fld dword ptr [ebx + mat_myz] ; := U(z)
        def st(st=u(y) * U(z) -> "fmulp":
            def st(st=u(x) * R(z) + u(y) * U(z) -> "faddp":

                fld dword ptr [edx + _rwV3d_nZ] ; := u(z)
        fld dword ptr [ebx + mat_mzx] ; := A(x)
        fmul st(0), st(1) ; := u(z) * A(x), keep uon the stack
        def st(st=u(x) * R(x) + u(y) * U(x) + u(z) * A(x) -> "faddp":
            fld dword ptr [ebx + mat_mzy] ; := A(y)
        fmul st(0), st(1) ; := u(z) * A(y), keep uon the stack
        fld dword ptr [edi]
        := weight
        fmulp st(4), st(0) ; := weight * (u(x) * R(x) + u(y) * U(x) + u(z) * A(x)), pop weight
        def st(st=u(x) * R(y) + u(y) * U(y) + u(z) * A(y) -> "faddp":
            fld dword ptr [ebx + mat_mzz] ; := A(z)
        def st(st=u(z) * A(z) -> "fmulp":
            fld dword ptr [edi]
            := weight
        fmulp st(2), st(0) ; := weight * (u(x) * R(y) + u(y) * U(y) + u(z) * A(y)), pop weight
        def st(st=u(x) * R(z) + u(y) * U(z) + u(z) * A(z) -> "faddp":

            cmp esi, 0 ; compare esi (first weight or not?)
        jne short blendNormals_firstweight

        fld dword ptr [eax + _rwV3d_nX] ; := v(x)
        def st(st=v(x) + weight * (u(x) * R(x) + u(y) * U(x) + u(z) * A(x)), pop v(x) -> "faddp":
            fld dword ptr [edi]
            := weight
        fmulp st(3), st(0) ; := weight * (u(x) * R(z) + u(y) * U(z) + u(z) * A(z)), pop weight
        fld dword ptr [eax + _rwV3d_nY] ; := v(y)
        def st(st=v(y) + weight * (u(x) * R(y) + u(y) * U(y) + u(z) * A(y)), pop v(y) -> "faddp":

            def st(st) -> "fxch":
                fstp dword ptr [eax + _rwV3d_nX] ; v(x) = st(0)
        fld dword ptr [eax + _rwV3d_nZ] ; := v(z)
        def st(st=v(z) + weight * (u(x) * R(z) + u(y) * U(z) + u(z) * A(z)), pop v(z) -> "faddp":
            fstp dword ptr [eax + _rwV3d_nY] ; v(y) = st(1)
        fstp dword ptr [eax + _rwV3d_nZ] ; v(z) = st(2)
        ret

        blendNormals_firstweight:
            pass  # TODO(snake): port the rest of this
        def st(st) -> "fxch":
            fstp dword ptr [eax + _rwV3d_nX] ; v(x) = st(0)
        fld dword ptr [edi]
        := weight
        fmulp st(2), st(0) ; := weight * (u(x) * R(z) + u(y) * U(z) + u(z) * A(z)), pop weight
        fstp dword ptr [eax + _rwV3d_nY] ; v(y) = st(1)
        fstp dword ptr [eax + _rwV3d_nZ] ; v(z) = st(2)
        ret

        finishedSkin:
            pass  # TODO(snake): port the rest of this
        edx: "pop" = None
        ebx: "pop" = None
        eax: "pop" = None
        pop the most used register :)

        esi: "pop" = None
        pop the stack index
        edi: "pop" = None
        pop the data index
        ecx: "pop" = None
        pop the counter
    # #endif /* !defined(__GNUC__) */

    RWRETURNVOID()

# #else /* !defined(NOASM) */

#
# _rpSkinGenericMatrixBlend
#
# Purpose: Generic skin matrix blending
#
# Inputs :   pSkin->totalVertices        number of vertices
# pSkin->pMatrixWeightsMap    array of matrix weights
# pSkin->pMatrixIndexMap      array of matrix indices
# pMatrixArray                array of matrices
# pVertices                   array of vertices to write to
# pOriginalVertices           array of vertices to read from
# pNormals                    array of normals to write to
# pOriginalNormals            array of normals to read from
#
# Outputs:   Nothing
#
void
_rpSkinGenericMatrixBlend(RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const RwMatrix *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpSkinGenericMatrixBlend"))

    while True:  # was: for(i = 0; i < numVertices; i++, vertices += stride, normals += stride)  TODO(snake): figure out what this loop does
        matrixIndices = matrixIndexMap[i]
        matrixWeights = &(matrixWeightsMap[i])
        matrix: "RwMatrix" = None

        # Hideously slow matrix operations follow...
        if FLOATASINT(matrixWeights.w0) > 0:
            matrix = matrixArray[matrixIndices & 0xFF]

            MATRIXSKIN( (vertices), matrix, originalVertices[i], matrixWeights.w0 )

            if None != originalNormals:
                MATRIXNORMALSKIN( (normals), matrix, originalNormals[i], matrixWeights.w0 )
        else:
            continue

        if FLOATASINT(matrixWeights.w1) > 0:
            matrix = matrixArray[(matrixIndices >> 8) & 0xFF]

            MATRIXPLUSSKIN( (vertices), matrix, originalVertices[i], matrixWeights.w1 )

            if None != originalNormals:
                MATRIXNORMALPLUSSKIN( (normals), matrix, originalNormals[i], matrixWeights.w1 )
        else:
            continue

        if FLOATASINT(matrixWeights.w2) > 0:
            matrix = matrixArray[(matrixIndices >> 16) & 0xFF]

            MATRIXPLUSSKIN( (vertices), matrix, originalVertices[i], matrixWeights.w2 )

            if None != originalNormals:
                MATRIXNORMALPLUSSKIN( (normals), matrix, originalNormals[i], matrixWeights.w2 )
        else:
            continue

        if FLOATASINT(matrixWeights.w3) > 0:
            matrix = matrixArray[(matrixIndices >> 24) & 0xFF]

            MATRIXPLUSSKIN( (vertices), matrix, originalVertices[i], matrixWeights.w3 )

            if None != originalNormals:
                MATRIXNORMALPLUSSKIN( (normals), matrix, originalNormals[i], matrixWeights.w3 )
        else:
            continue

    RWRETURNVOID()

# #endif /* !defined(NOASM) */
