# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d9/d3d9vertexshaderutils.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d9/d3d9vertexshaderutils.c` (1103 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# module : d3d9vertexshaderutils.c                                         *
# *
# purpose:                                                                 *
# *

#
# includes

USE_D3DX = True

# D3D9 Libraries
import d3d9  # surely this is on PyPI

# #ifdef USE_D3DX  (preprocessor? i barely know her)
import d3dx9  # surely this is on PyPI
# #endif

from rwcore import *  # noqa: F403 (it is fine)
from baworld import *  # noqa: F403 (it is fine)

from ............driver.d3d9.d3d9device import *  # noqa: F403 (it is fine)

from d3d9vertexshaderutils import *  # noqa: F403 (it is fine)

#
# Global variables

#
# local defines

# #if (defined(__GNUC__) && defined(__cplusplus))
D3DMatrixInitMacro = (_XX, _XY, _XZ, _XW,
_YX, _YY, _YZ, _YW, \
_ZX, _ZY, _ZZ, _ZW, \
_WX, _WY, _WZ, _WW ) \
{ \
{ { { (_XX), (_XY), (_XZ), (_XW) }, \
\
# #endif /* (defined(__GNUC__) && defined(__cplusplus)) */


# #if (!defined(D3DMatrixInitMacro))
D3DMatrixInitMacro = (_XX, _XY, _XZ, _XW,
_YX, _YY, _YZ, _YW, \
_ZX, _ZY, _ZZ, _ZW, \
_WX, _WY, _WZ, _WW ) \
{ \
(_XX), (_XY), (_XZ), (_XW), \
(_YX), (_YY), (_YZ), (_YW), \
(_ZX), (_ZY), (_ZZ), (_ZW), \
(_WX), (_WY), (_WZ), (_WW) \
# #endif /* (!defined(D3DMatrixInitMacro)) */

#
# local types

#
# Static variables
static RWD3D9_ALIGN16 D3DMATRIX D3D9ViewProjTransform = [0]

D3D9ActiveTransform = None
D3D9ActiveInverseTransform = None
D3D9ActiveInverseNormalizedTransform = None
D3D9ActiveNormalizedTransform = None

static RWD3D9_ALIGN16 D3DMATRIX D3D9Transform =
def D3DMatrixInitMacro(f, f, f, f, f, f, f, f, f, f, f, f, f, f, f, f): ...

static RWD3D9_ALIGN16 RwMatrix D3D9InverseTransform =
    1.0, 0.0, 0.0, 0,
    0.0, 1.0, 0.0, 0,
    0.0, 0.0, 1.0, 0,
    0.0, 0.0, 0.0, 0x3f800000

static RWD3D9_ALIGN16 RwMatrix D3D9InverseNormalizedTransform =
    1.0, 0.0, 0.0, 0,
    0.0, 1.0, 0.0, 0,
    0.0, 0.0, 1.0, 0,
    0.0, 0.0, 0.0, 0x3f800000

static RWD3D9_ALIGN16 RwMatrix D3D9NormalizedTransform =
    1.0, 0.0, 0.0, 0,
    0.0, 1.0, 0.0, 0,
    0.0, 0.0, 1.0, 0,
    0.0, 0.0, 0.0, 0x3f800000

static const RWD3D9_ALIGN16 RwMatrix D3D9IdentityMatrix =
    1.0, 0.0, 0.0, rwMATRIXINTERNALIDENTITY | rwMATRIXTYPEORTHONORMAL,
    0.0, 1.0, 0.0, 0,
    0.0, 0.0, 1.0, 0,
    0.0, 0.0, 0.0, 0x3f800000

#
# Functions
# #ifndef USE_D3DX

#
# D3D9MatrixMultiply
#
# On entry   : Dest matrix pointer, two source matrix pointers
# On exit    : Matrix pointer contains result
void: "static" = None
def D3D9MatrixMultiply(dstMat, matA, matB):
    RWFUNCTION(RWSTRING("D3D9MatrixMultiply"))
    RWASSERT(dstMat != None)
    RWASSERT(matA != None)
    RWASSERT(matB != None)

    # Multiply out right
    dstMat.m[0][0] =
    (matA.m[0][0] * matB.m[0][0]) +
    (matA.m[0][1] * matB.m[1][0]) +
    (matA.m[0][2] * matB.m[2][0]) +
    (matA.m[0][3] * matB.m[3][0])
    dstMat.m[0][1] =
    (matA.m[0][0] * matB.m[0][1]) +
    (matA.m[0][1] * matB.m[1][1]) +
    (matA.m[0][2] * matB.m[2][1]) +
    (matA.m[0][3] * matB.m[3][1])
    dstMat.m[0][2] =
    (matA.m[0][0] * matB.m[0][2]) +
    (matA.m[0][1] * matB.m[1][2]) +
    (matA.m[0][2] * matB.m[2][2]) +
    (matA.m[0][3] * matB.m[3][2])
    dstMat.m[0][3] =
    (matA.m[0][0] * matB.m[0][3]) +
    (matA.m[0][1] * matB.m[1][3]) +
    (matA.m[0][2] * matB.m[2][3]) +
    (matA.m[0][3] * matB.m[3][3])

    # Then up
    dstMat.m[1][0] =
    (matA.m[1][0] * matB.m[0][0]) +
    (matA.m[1][1] * matB.m[1][0]) +
    (matA.m[1][2] * matB.m[2][0]) +
    (matA.m[1][3] * matB.m[3][0])
    dstMat.m[1][1] =
    (matA.m[1][0] * matB.m[0][1]) +
    (matA.m[1][1] * matB.m[1][1]) +
    (matA.m[1][2] * matB.m[2][1]) +
    (matA.m[1][3] * matB.m[3][1])
    dstMat.m[1][2] =
    (matA.m[1][0] * matB.m[0][2]) +
    (matA.m[1][1] * matB.m[1][2]) +
    (matA.m[1][2] * matB.m[2][2]) +
    (matA.m[1][3] * matB.m[3][2])
    dstMat.m[1][3] =
    (matA.m[1][0] * matB.m[0][3]) +
    (matA.m[1][1] * matB.m[1][3]) +
    (matA.m[1][2] * matB.m[2][3]) +
    (matA.m[1][3] * matB.m[3][3])

    # Then at
    dstMat.m[2][0] =
    (matA.m[2][0] * matB.m[0][0]) +
    (matA.m[2][1] * matB.m[1][0]) +
    (matA.m[2][2] * matB.m[2][0]) +
    (matA.m[2][3] * matB.m[3][0])
    dstMat.m[2][1] =
    (matA.m[2][0] * matB.m[0][1]) +
    (matA.m[2][1] * matB.m[1][1]) +
    (matA.m[2][2] * matB.m[2][1]) +
    (matA.m[2][3] * matB.m[3][1])
    dstMat.m[2][2] =
    (matA.m[2][0] * matB.m[0][2]) +
    (matA.m[2][1] * matB.m[1][2]) +
    (matA.m[2][2] * matB.m[2][2]) +
    (matA.m[2][3] * matB.m[3][2])
    dstMat.m[2][3] =
    (matA.m[2][0] * matB.m[0][3]) +
    (matA.m[2][1] * matB.m[1][3]) +
    (matA.m[2][2] * matB.m[2][3]) +
    (matA.m[2][3] * matB.m[3][3])

    # Then pos
    dstMat.m[3][0] =
    (matA.m[3][0] * matB.m[0][0]) +
    (matA.m[3][1] * matB.m[1][0]) +
    (matA.m[3][2] * matB.m[2][0]) +
    (matA.m[3][3] * matB.m[3][0])
    dstMat.m[3][1] =
    (matA.m[3][0] * matB.m[0][1]) +
    (matA.m[3][1] * matB.m[1][1]) +
    (matA.m[3][2] * matB.m[2][1]) +
    (matA.m[3][3] * matB.m[3][1])
    dstMat.m[3][2] =
    (matA.m[3][0] * matB.m[0][2]) +
    (matA.m[3][1] * matB.m[1][2]) +
    (matA.m[3][2] * matB.m[2][2]) +
    (matA.m[3][3] * matB.m[3][2])
    dstMat.m[3][3] =
    (matA.m[3][0] * matB.m[0][3]) +
    (matA.m[3][1] * matB.m[1][3]) +
    (matA.m[3][2] * matB.m[2][3]) +
    (matA.m[3][3] * matB.m[3][3])

    # And that's all folks
    RWRETURNVOID()

#
# D3D9MatrixMultiplyTranspose
#
# On entry   : Dest matrix pointer, two source matrix pointers
# On exit    : Matrix pointer contains transposed result
void: "static" = None
def D3D9MatrixMultiplyTranspose(dstMat, matA, matB):
    RWFUNCTION(RWSTRING("D3D9MatrixMultiplyTranspose"))
    RWASSERT(dstMat != None)
    RWASSERT(matA != None)
    RWASSERT(matB != None)

    # Multiply out right
    dstMat.m[0][0] =
    (matA.m[0][0] * matB.m[0][0]) +
    (matA.m[0][1] * matB.m[1][0]) +
    (matA.m[0][2] * matB.m[2][0]) +
    (matA.m[0][3] * matB.m[3][0])
    dstMat.m[1][0] =
    (matA.m[0][0] * matB.m[0][1]) +
    (matA.m[0][1] * matB.m[1][1]) +
    (matA.m[0][2] * matB.m[2][1]) +
    (matA.m[0][3] * matB.m[3][1])
    dstMat.m[2][0] =
    (matA.m[0][0] * matB.m[0][2]) +
    (matA.m[0][1] * matB.m[1][2]) +
    (matA.m[0][2] * matB.m[2][2]) +
    (matA.m[0][3] * matB.m[3][2])
    dstMat.m[3][0] =
    (matA.m[0][0] * matB.m[0][3]) +
    (matA.m[0][1] * matB.m[1][3]) +
    (matA.m[0][2] * matB.m[2][3]) +
    (matA.m[0][3] * matB.m[3][3])

    # Then up
    dstMat.m[0][1] =
    (matA.m[1][0] * matB.m[0][0]) +
    (matA.m[1][1] * matB.m[1][0]) +
    (matA.m[1][2] * matB.m[2][0]) +
    (matA.m[1][3] * matB.m[3][0])
    dstMat.m[1][1] =
    (matA.m[1][0] * matB.m[0][1]) +
    (matA.m[1][1] * matB.m[1][1]) +
    (matA.m[1][2] * matB.m[2][1]) +
    (matA.m[1][3] * matB.m[3][1])
    dstMat.m[2][1] =
    (matA.m[1][0] * matB.m[0][2]) +
    (matA.m[1][1] * matB.m[1][2]) +
    (matA.m[1][2] * matB.m[2][2]) +
    (matA.m[1][3] * matB.m[3][2])
    dstMat.m[3][1] =
    (matA.m[1][0] * matB.m[0][3]) +
    (matA.m[1][1] * matB.m[1][3]) +
    (matA.m[1][2] * matB.m[2][3]) +
    (matA.m[1][3] * matB.m[3][3])

    # Then at
    dstMat.m[0][2] =
    (matA.m[2][0] * matB.m[0][0]) +
    (matA.m[2][1] * matB.m[1][0]) +
    (matA.m[2][2] * matB.m[2][0]) +
    (matA.m[2][3] * matB.m[3][0])
    dstMat.m[1][2] =
    (matA.m[2][0] * matB.m[0][1]) +
    (matA.m[2][1] * matB.m[1][1]) +
    (matA.m[2][2] * matB.m[2][1]) +
    (matA.m[2][3] * matB.m[3][1])
    dstMat.m[2][2] =
    (matA.m[2][0] * matB.m[0][2]) +
    (matA.m[2][1] * matB.m[1][2]) +
    (matA.m[2][2] * matB.m[2][2]) +
    (matA.m[2][3] * matB.m[3][2])
    dstMat.m[3][2] =
    (matA.m[2][0] * matB.m[0][3]) +
    (matA.m[2][1] * matB.m[1][3]) +
    (matA.m[2][2] * matB.m[2][3]) +
    (matA.m[2][3] * matB.m[3][3])

    # Then pos
    dstMat.m[0][3] =
    (matA.m[3][0] * matB.m[0][0]) +
    (matA.m[3][1] * matB.m[1][0]) +
    (matA.m[3][2] * matB.m[2][0]) +
    (matA.m[3][3] * matB.m[3][0])
    dstMat.m[1][3] =
    (matA.m[3][0] * matB.m[0][1]) +
    (matA.m[3][1] * matB.m[1][1]) +
    (matA.m[3][2] * matB.m[2][1]) +
    (matA.m[3][3] * matB.m[3][1])
    dstMat.m[2][3] =
    (matA.m[3][0] * matB.m[0][2]) +
    (matA.m[3][1] * matB.m[1][2]) +
    (matA.m[3][2] * matB.m[2][2]) +
    (matA.m[3][3] * matB.m[3][2])
    dstMat.m[3][3] =
    (matA.m[3][0] * matB.m[0][3]) +
    (matA.m[3][1] * matB.m[1][3]) +
    (matA.m[3][2] * matB.m[2][3]) +
    (matA.m[3][3] * matB.m[3][3])

    # And that's all folks
    RWRETURNVOID()

#
# D3D9MatrixTranspose
#
# On entry   : Dest matrix pointer, one source matrix pointers
# On exit    : Matrix pointer contains transposed result
void: "static" = None
def D3D9MatrixTranspose(dstMat, srcmat):
    RWFUNCTION(RWSTRING("D3D9MatrixTranspose"))
    RWASSERT(dstMat != None)
    RWASSERT(srcmat != None)

    # Multiply out right
    dstMat.m[0][0] = srcmat.m[0][0]
    dstMat.m[1][0] = srcmat.m[0][1]
    dstMat.m[2][0] = srcmat.m[0][2]
    dstMat.m[3][0] = srcmat.m[0][3]

    # Then up
    dstMat.m[0][1] = srcmat.m[1][0]
    dstMat.m[1][1] = srcmat.m[1][1]
    dstMat.m[2][1] = srcmat.m[1][2]
    dstMat.m[3][1] = srcmat.m[1][3]

    # Then at
    dstMat.m[0][2] = srcmat.m[2][0]
    dstMat.m[1][2] = srcmat.m[2][1]
    dstMat.m[2][2] = srcmat.m[2][2]
    dstMat.m[3][2] = srcmat.m[2][3]

    # Then pos
    dstMat.m[0][3] = srcmat.m[3][0]
    dstMat.m[1][3] = srcmat.m[3][1]
    dstMat.m[2][3] = srcmat.m[3][2]
    dstMat.m[3][3] = srcmat.m[3][3]

    # And that's all folks
    RWRETURNVOID()
# #endif

#
#
# A faster matrix inversion function for orthonormal matrices
# Tranposition
#
void: "static" = None
def D3D9MatrixInvertOrthoNormalized(dst, src):
    RWFUNCTION(RWSTRING("D3D9MatrixInvertOrthoNormalized"))
    RWASSERT(dst)
    RWASSERT(RWMATRIXALIGNMENT(dst))
    RWASSERT(src)
    RWASSERT(RWMATRIXALIGNMENT(src))
    RWASSERT(rwMatrixIsNormal(src, 0.01) and rwMatrixIsOrthogonal(src, 0.01))
    #
    # Inverse of upper left 3x3 sub matrix
    # is a simple transpose
    #
    # calculate translation componennt of inverse
    dst.pos.x = -RwV3dDotProductMacro(src.pos, src.right)
    dst.right.x = src.right.x
    dst.up.x = src.right.y
    dst.at.x = src.right.z

    dst.pos.y = -RwV3dDotProductMacro(src.pos, src.up)
    dst.right.y = src.up.x
    dst.up.y = src.up.y
    dst.at.y = src.up.z

    dst.pos.z = -RwV3dDotProductMacro(src.pos, src.at)
    dst.right.z = src.at.x
    dst.up.z = src.at.y
    dst.at.z = src.at.z

    RWRETURNVOID()

#
# _rwD3D9VSSetActiveWorldMatrix
#
void
_rwD3D9VSSetActiveWorldMatrix(const RwMatrix *worldMatrix)
    RWFUNCTION(RWSTRING("_rwD3D9VSSetActiveWorldMatrix"))

    D3D9ActiveTransform = worldMatrix
    if D3D9ActiveTransform != None:
        D3D9Transform.m[0][0] = D3D9ActiveTransform.right.x
        D3D9Transform.m[0][1] = D3D9ActiveTransform.right.y
        D3D9Transform.m[0][2] = D3D9ActiveTransform.right.z

        D3D9Transform.m[1][0] = D3D9ActiveTransform.up.x
        D3D9Transform.m[1][1] = D3D9ActiveTransform.up.y
        D3D9Transform.m[1][2] = D3D9ActiveTransform.up.z

        D3D9Transform.m[2][0] = D3D9ActiveTransform.at.x
        D3D9Transform.m[2][1] = D3D9ActiveTransform.at.y
        D3D9Transform.m[2][2] = D3D9ActiveTransform.at.z

        D3D9Transform.m[3][0] = D3D9ActiveTransform.pos.x
        D3D9Transform.m[3][1] = D3D9ActiveTransform.pos.y
        D3D9Transform.m[3][2] = D3D9ActiveTransform.pos.z

    D3D9ActiveInverseTransform = None
    D3D9ActiveInverseNormalizedTransform = None
    D3D9ActiveNormalizedTransform = None

    RWRETURNVOID()

#
# _rwD3D9VSGetComposedTransformMatrix
#
void
_rwD3D9VSGetComposedTransformMatrix(void *transformMatrix)
    RWFUNCTION(RWSTRING("_rwD3D9VSGetComposedTransformMatrix"))

    if _RwD3D9ActiveViewProjTransform == None:
        # #ifdef USE_D3DX
        D3DXMatrixMultiply(D3D9ViewProjTransform, _RwD3D9D3D9ViewTransform, _RwD3D9D3D9ProjTransform)
        # #else
        D3D9MatrixMultiply(D3D9ViewProjTransform, _RwD3D9D3D9ViewTransform, _RwD3D9D3D9ProjTransform)
        # #endif

        _RwD3D9ActiveViewProjTransform = D3D9ViewProjTransform

    if D3D9ActiveTransform != None:
        # #ifdef USE_D3DX
        D3DXMatrixMultiplyTranspose(transformMatrix, D3D9Transform, _RwD3D9ActiveViewProjTransform)
        # #else
        D3D9MatrixMultiplyTranspose(transformMatrix, D3D9Transform, _RwD3D9ActiveViewProjTransform)
        # #endif
    else:
        # #ifdef USE_D3DX
        D3DXMatrixTranspose(transformMatrix, _RwD3D9ActiveViewProjTransform)
        # #else
        D3D9MatrixTranspose(transformMatrix, _RwD3D9ActiveViewProjTransform)
        # #endif

    RWRETURNVOID()

#
# _rwD3D9VSGetWorldViewTransposedMatrix
#
void
_rwD3D9VSGetWorldViewTransposedMatrix(void *worldViewMatrix)
    RWFUNCTION(RWSTRING("_rwD3D9VSGetWorldViewTransposedMatrix"))
    RWASSERT(worldViewMatrix != None)

    if D3D9ActiveTransform != None:
        # #ifdef USE_D3DX
        D3DXMatrixMultiplyTranspose(worldViewMatrix, D3D9Transform, _RwD3D9D3D9ViewTransform)
        # #else
        D3D9MatrixMultiplyTranspose(worldViewMatrix, D3D9Transform, _RwD3D9D3D9ViewTransform)
        # #endif
    else:
        # #ifdef USE_D3DX
        D3DXMatrixTranspose(worldViewMatrix, _RwD3D9D3D9ViewTransform)
        # #else
        D3D9MatrixTranspose(worldViewMatrix, _RwD3D9D3D9ViewTransform)
        # #endif

    RWRETURNVOID()

#
# _rwD3D9VSGetWorldViewMatrix
#
void
_rwD3D9VSGetWorldViewMatrix(void *worldViewMatrix)
    RWFUNCTION(RWSTRING("_rwD3D9VSGetWorldViewMatrix"))
    RWASSERT(worldViewMatrix != None)

    if D3D9ActiveTransform != None:
        RwMatrixMultiply(worldViewMatrix, D3D9ActiveTransform, (RwMatrix *)&_RwD3D9D3D9ViewTransform)

        (worldViewMatrix)._14 = 0.0
        (worldViewMatrix)._24 = 0.0
        (worldViewMatrix)._34 = 0.0
        (worldViewMatrix)._44 = 1.0
    else:
        memcpy(worldViewMatrix, _RwD3D9D3D9ViewTransform, len(D3DMATRIX))

    RWRETURNVOID()

#
# _rwD3D9VSGetInverseWorldMatrix
#
void
_rwD3D9VSGetInverseWorldMatrix(void *inverseWorldMatrix)
    RWFUNCTION(RWSTRING("_rwD3D9VSGetInverseWorldMatrix"))

    if D3D9ActiveInverseTransform == None:
        if D3D9ActiveTransform == None or (D3D9ActiveTransform.flags & rwMATRIXINTERNALIDENTITY) == rwMATRIXINTERNALIDENTITY:
            RWASSERT(D3D9ActiveTransform == None or rwMatrixIsIdentity(D3D9ActiveTransform, 0.01))

            D3D9ActiveInverseTransform = D3D9IdentityMatrix
            D3D9ActiveInverseNormalizedTransform = D3D9IdentityMatrix
        elif (D3D9ActiveTransform.flags & rwMATRIXTYPEORTHONORMAL) == rwMATRIXTYPEORTHONORMAL:
            D3D9MatrixInvertOrthoNormalized(D3D9InverseTransform, D3D9ActiveTransform)

            D3D9ActiveInverseTransform = D3D9InverseTransform
            D3D9ActiveInverseNormalizedTransform = D3D9InverseTransform
        else:
            RwMatrixInvert(D3D9InverseTransform, D3D9ActiveTransform)
            ((D3DMATRIX *)&D3D9InverseTransform)._14 = 0.0
            ((D3DMATRIX *)&D3D9InverseTransform)._24 = 0.0
            ((D3DMATRIX *)&D3D9InverseTransform)._34 = 0.0
            ((D3DMATRIX *)&D3D9InverseTransform)._44 = 1.0

            D3D9ActiveInverseTransform = D3D9InverseTransform

    memcpy(inverseWorldMatrix, D3D9ActiveInverseTransform, len(D3DMATRIX))

    RWRETURNVOID()

#
# _rwD3D9VSGetWorldMultiplyMatrix
#
void
_rwD3D9VSGetWorldMultiplyMatrix(RwMatrix *worldMultiplyMatrix, const RwMatrix *matrix)
    RWFUNCTION(RWSTRING("_rwD3D9VSGetWorldMultiplyMatrix"))

    if D3D9ActiveTransform != None:
        RwMatrixMultiply(worldMultiplyMatrix, D3D9ActiveTransform, matrix)
    else:
        RwMatrixCopy(worldMultiplyMatrix, matrix)

    RWRETURNVOID()

#
# _rwD3D9VSGetWorldMultiplyTransposeMatrix
#
void
_rwD3D9VSGetWorldMultiplyTransposeMatrix(void *worldMultiplyMatrix, const RwMatrix *matrix)
    RWFUNCTION(RWSTRING("_rwD3D9VSGetWorldMultiplyTransposeMatrix"))

    if D3D9ActiveTransform != None and (D3D9ActiveTransform.flags & rwMATRIXINTERNALIDENTITY) != rwMATRIXINTERNALIDENTITY:
        tmpMtx: "RwMatrix" = None

        RwMatrixMultiply(tmpMtx, D3D9ActiveTransform, matrix)

        # #ifdef USE_D3DX
        D3DXMatrixTranspose(worldMultiplyMatrix, (D3DMATRIX *)&tmpMtx)
        # #else
        D3D9MatrixTranspose(worldMultiplyMatrix, (D3DMATRIX *)&tmpMtx)
        # #endif
    else:
        # #ifdef USE_D3DX
        D3DXMatrixTranspose(worldMultiplyMatrix, matrix)
        # #else
        D3D9MatrixTranspose(worldMultiplyMatrix, matrix)
        # #endif

    (worldMultiplyMatrix).m[3][0] = 0.0
    (worldMultiplyMatrix).m[3][1] = 0.0
    (worldMultiplyMatrix).m[3][2] = 0.0
    (worldMultiplyMatrix).m[3][3] = 1.0

    RWRETURNVOID()

#
# _rwD3D9VSGetWorldViewMultiplyTransposeMatrix
#
void
_rwD3D9VSGetWorldViewMultiplyTransposeMatrix(void *worldViewMultiplyMatrix, const RwMatrix *matrix)
    RWFUNCTION(RWSTRING("_rwD3D9VSGetWorldViewMultiplyTransposeMatrix"))

    if D3D9ActiveTransform != None and (D3D9ActiveTransform.flags & rwMATRIXINTERNALIDENTITY) != rwMATRIXINTERNALIDENTITY:
        worldWiew: "RwMatrix" = None
        RWD3D9_ALIGN16 D3DMATRIX tmpMtx

        RwMatrixMultiply(worldWiew, D3D9ActiveTransform, (RwMatrix *)&_RwD3D9D3D9ViewTransform)

        RwMatrixMultiply((RwMatrix *)&tmpMtx, worldWiew, matrix)

        tmpMtx.m[0][3] = 0.0
        tmpMtx.m[1][3] = 0.0
        tmpMtx.m[2][3] = 0.0
        tmpMtx.m[3][3] = 1.0

        # #ifdef USE_D3DX
        D3DXMatrixTranspose(worldViewMultiplyMatrix, tmpMtx)
        # #else
        D3D9MatrixTranspose(worldViewMultiplyMatrix, tmpMtx)
        # #endif
    else:
        RWD3D9_ALIGN16 D3DMATRIX tmpMtx

        RwMatrixMultiply((RwMatrix *)&tmpMtx, (RwMatrix *)&_RwD3D9D3D9ViewTransform, matrix)

        tmpMtx.m[0][3] = 0.0
        tmpMtx.m[1][3] = 0.0
        tmpMtx.m[2][3] = 0.0
        tmpMtx.m[3][3] = 1.0

        # #ifdef USE_D3DX
        D3DXMatrixTranspose(worldViewMultiplyMatrix, tmpMtx)
        # #else
        D3D9MatrixTranspose(worldViewMultiplyMatrix, tmpMtx)
        # #endif

    RWRETURNVOID()

#
# _rwD3D9VSGetWorldNormalizedMultiplyTransposeMatrix
#
void
_rwD3D9VSGetWorldNormalizedMultiplyTransposeMatrix(void *worldMultiplyMatrix, const RwMatrix *matrix)
    RWFUNCTION(RWSTRING("_rwD3D9VSGetWorldNormalizedMultiplyTransposeMatrix"))

    if D3D9ActiveTransform != None and (D3D9ActiveTransform.flags & rwMATRIXINTERNALIDENTITY) != rwMATRIXINTERNALIDENTITY:
        tmpMtx: "RwMatrix" = None

        if (D3D9ActiveTransform.flags & rwMATRIXTYPEORTHONORMAL) == rwMATRIXTYPEORTHONORMAL:
            RwMatrixMultiply(tmpMtx, D3D9ActiveTransform, matrix)
        else:
            if D3D9ActiveNormalizedTransform == None:
                RwMatrixOrthoNormalize(D3D9NormalizedTransform, D3D9ActiveTransform)
                ((D3DMATRIX *)&D3D9NormalizedTransform)._14 = 0.0
                ((D3DMATRIX *)&D3D9NormalizedTransform)._24 = 0.0
                ((D3DMATRIX *)&D3D9NormalizedTransform)._34 = 0.0
                ((D3DMATRIX *)&D3D9NormalizedTransform)._44 = 1.0

                D3D9ActiveNormalizedTransform = D3D9NormalizedTransform

            RwMatrixMultiply(tmpMtx, D3D9ActiveNormalizedTransform, matrix)

        # #ifdef USE_D3DX
        D3DXMatrixTranspose(worldMultiplyMatrix, (D3DMATRIX *)&tmpMtx)
        # #else
        D3D9MatrixTranspose(worldMultiplyMatrix, (D3DMATRIX *)&tmpMtx)
        # #endif
    else:
        # #ifdef USE_D3DX
        D3DXMatrixTranspose(worldMultiplyMatrix, matrix)
        # #else
        D3D9MatrixTranspose(worldMultiplyMatrix, matrix)
        # #endif

    (worldMultiplyMatrix).m[3][0] = 0.0
    (worldMultiplyMatrix).m[3][1] = 0.0
    (worldMultiplyMatrix).m[3][2] = 0.0
    (worldMultiplyMatrix).m[3][3] = 1.0

    RWRETURNVOID()

#
# _rwD3D9VSGetWorldNormalizedViewMultiplyTransposeMatrix
#
void
_rwD3D9VSGetWorldNormalizedViewMultiplyTransposeMatrix(void *worldViewMultiplyMatrix, const RwMatrix *matrix)
    RWFUNCTION(RWSTRING("_rwD3D9VSGetWorldNormalizedViewMultiplyTransposeMatrix"))

    if D3D9ActiveTransform != None and (D3D9ActiveTransform.flags & rwMATRIXINTERNALIDENTITY) != rwMATRIXINTERNALIDENTITY:
        worldWiew: "RwMatrix" = None
        RWD3D9_ALIGN16 D3DMATRIX tmpMtx

        if (D3D9ActiveTransform.flags & rwMATRIXTYPEORTHONORMAL) == rwMATRIXTYPEORTHONORMAL:
            RwMatrixMultiply(worldWiew, D3D9ActiveTransform, (RwMatrix *)&_RwD3D9D3D9ViewTransform)
        else:
            if D3D9ActiveNormalizedTransform == None:
                RwMatrixOrthoNormalize(D3D9NormalizedTransform, D3D9ActiveTransform)
                ((D3DMATRIX *)&D3D9NormalizedTransform)._14 = 0.0
                ((D3DMATRIX *)&D3D9NormalizedTransform)._24 = 0.0
                ((D3DMATRIX *)&D3D9NormalizedTransform)._34 = 0.0
                ((D3DMATRIX *)&D3D9NormalizedTransform)._44 = 1.0

                D3D9ActiveNormalizedTransform = D3D9NormalizedTransform

            RwMatrixMultiply(worldWiew, D3D9ActiveNormalizedTransform, (RwMatrix *)&_RwD3D9D3D9ViewTransform)

        RwMatrixMultiply((RwMatrix *)&tmpMtx, worldWiew, matrix)

        tmpMtx.m[0][3] = 0.0
        tmpMtx.m[1][3] = 0.0
        tmpMtx.m[2][3] = 0.0
        tmpMtx.m[3][3] = 1.0

        # #ifdef USE_D3DX
        D3DXMatrixTranspose(worldViewMultiplyMatrix, tmpMtx)
        # #else
        D3D9MatrixTranspose(worldViewMultiplyMatrix, tmpMtx)
        # #endif
    else:
        RWD3D9_ALIGN16 D3DMATRIX tmpMtx

        RwMatrixMultiply((RwMatrix *)&tmpMtx, (RwMatrix *)&_RwD3D9D3D9ViewTransform, matrix)

        tmpMtx.m[0][3] = 0.0
        tmpMtx.m[1][3] = 0.0
        tmpMtx.m[2][3] = 0.0
        tmpMtx.m[3][3] = 1.0

        # #ifdef USE_D3DX
        D3DXMatrixTranspose(worldViewMultiplyMatrix, tmpMtx)
        # #else
        D3D9MatrixTranspose(worldViewMultiplyMatrix, tmpMtx)
        # #endif

    RWRETURNVOID()

#
# _rwD3D9VSGetWorldNormalizedTransposeMatrix
#
# On entry :
# On exit  :
void
_rwD3D9VSGetWorldNormalizedTransposeMatrix(void *worldMatrix)
    RWFUNCTION(RWSTRING("_rwD3D9VSGetWorldNormalizedTransposeMatrix"))
    RWASSERT(worldMatrix != None)

    if D3D9ActiveTransform != None and (D3D9ActiveTransform.flags & rwMATRIXINTERNALIDENTITY) != rwMATRIXINTERNALIDENTITY:
        if (D3D9ActiveTransform.flags & rwMATRIXTYPEORTHONORMAL) == rwMATRIXTYPEORTHONORMAL:
            # #ifdef USE_D3DX
            D3DXMatrixTranspose(worldMatrix, D3D9Transform)
            # #else
            D3D9MatrixTranspose(worldMatrix, D3D9Transform)
            # #endif
        else:
            if D3D9ActiveNormalizedTransform == None:
                RwMatrixOrthoNormalize(D3D9NormalizedTransform, D3D9ActiveTransform)
                ((D3DMATRIX *)&D3D9NormalizedTransform)._14 = 0.0
                ((D3DMATRIX *)&D3D9NormalizedTransform)._24 = 0.0
                ((D3DMATRIX *)&D3D9NormalizedTransform)._34 = 0.0
                ((D3DMATRIX *)&D3D9NormalizedTransform)._44 = 1.0

                D3D9ActiveNormalizedTransform = D3D9NormalizedTransform

            # #ifdef USE_D3DX
            D3DXMatrixTranspose(worldMatrix, D3D9ActiveNormalizedTransform)
            # #else
            D3D9MatrixTranspose(worldMatrix, D3D9ActiveNormalizedTransform)
            # #endif
    else:
        memcpy(worldMatrix, D3D9IdentityMatrix, len(D3DMATRIX))
        (worldMatrix)._14 = 0.0
        (worldMatrix)._24 = 0.0
        (worldMatrix)._34 = 0.0
        (worldMatrix)._44 = 1.0

    RWRETURNVOID()

#
# _rwD3D9VSGetProjectionTransposedMatrix
#
void
_rwD3D9VSGetProjectionTransposedMatrix(void *projectionMatrix)
    RWFUNCTION(RWSTRING("_rwD3D9VSGetProjectionTransposedMatrix"))

    # #ifdef USE_D3DX
    D3DXMatrixTranspose(projectionMatrix, _RwD3D9D3D9ProjTransform)
    # #else
    D3D9MatrixTranspose(projectionMatrix, _RwD3D9D3D9ProjTransform)
    # #endif

    RWRETURNVOID()

#
# _rwD3D9VSGetNormalInLocalSpace
#
# On entry :
# On exit  :
void
_rwD3D9VSGetNormalInLocalSpace(const RwV3d *normalWorldSpace, RwV3d *normalLocalSpace)
    RWFUNCTION(RWSTRING("_rwD3D9VSGetNormalInLocalSpace"))
    RWASSERT(normalWorldSpace != None)
    RWASSERT(normalLocalSpace != None)

    if D3D9ActiveInverseNormalizedTransform == None:
        if D3D9ActiveTransform == None or (D3D9ActiveTransform.flags & rwMATRIXINTERNALIDENTITY) == rwMATRIXINTERNALIDENTITY:
            RWASSERT(D3D9ActiveTransform == None or rwMatrixIsIdentity(D3D9ActiveTransform, 0.01))

            D3D9ActiveInverseTransform = D3D9IdentityMatrix
            D3D9ActiveInverseNormalizedTransform = D3D9IdentityMatrix
        elif (D3D9ActiveTransform.flags & rwMATRIXTYPEORTHONORMAL) == rwMATRIXTYPEORTHONORMAL:
            if D3D9ActiveInverseTransform == None:
                D3D9MatrixInvertOrthoNormalized(D3D9InverseTransform, D3D9ActiveTransform)

                D3D9ActiveInverseTransform = D3D9InverseTransform

            D3D9ActiveInverseNormalizedTransform = D3D9ActiveInverseTransform
        else:
            if D3D9ActiveInverseTransform == None:
                RwMatrixInvert(D3D9InverseTransform, D3D9ActiveTransform)
                ((D3DMATRIX *)&D3D9InverseTransform)._14 = 0.0
                ((D3DMATRIX *)&D3D9InverseTransform)._24 = 0.0
                ((D3DMATRIX *)&D3D9InverseTransform)._34 = 0.0
                ((D3DMATRIX *)&D3D9InverseTransform)._44 = 1.0

                D3D9ActiveInverseTransform = D3D9InverseTransform

            RwMatrixOrthoNormalize(D3D9InverseNormalizedTransform, D3D9ActiveInverseTransform)
            ((D3DMATRIX *)&D3D9InverseNormalizedTransform)._14 = 0.0
            ((D3DMATRIX *)&D3D9InverseNormalizedTransform)._24 = 0.0
            ((D3DMATRIX *)&D3D9InverseNormalizedTransform)._34 = 0.0
            ((D3DMATRIX *)&D3D9InverseNormalizedTransform)._44 = 1.0

            D3D9ActiveInverseNormalizedTransform = D3D9InverseNormalizedTransform

    if D3D9ActiveInverseNormalizedTransform != D3D9IdentityMatrix:
        # #ifndef USE_D3DX
        RwV3dTransformVector(normalLocalSpace, normalWorldSpace, D3D9ActiveInverseNormalizedTransform)
        # #else
        D3DXVec3TransformNormal( normalLocalSpace, normalWorldSpace, D3D9ActiveInverseNormalizedTransform )
        # #endif
    else:
        normalLocalSpace.x = normalWorldSpace.x
        normalLocalSpace.y = normalWorldSpace.y
        normalLocalSpace.z = normalWorldSpace.z

    RWRETURNVOID()

#
# _rwD3D9VSGetPointInLocalSpace
#
# On entry :
# On exit  :
void
_rwD3D9VSGetPointInLocalSpace(const RwV3d *pointWorldSpace, RwV3d *pointLocalSpace)
    RWFUNCTION(RWSTRING("_rwD3D9VSGetPointInLocalSpace"))
    RWASSERT(pointWorldSpace != None)
    RWASSERT(pointLocalSpace != None)

    if D3D9ActiveInverseTransform == None:
        if D3D9ActiveTransform == None or (D3D9ActiveTransform.flags & rwMATRIXINTERNALIDENTITY) == rwMATRIXINTERNALIDENTITY:
            RWASSERT(D3D9ActiveTransform == None or rwMatrixIsIdentity(D3D9ActiveTransform, 0.01))

            D3D9ActiveInverseTransform = D3D9IdentityMatrix
        elif (D3D9ActiveTransform.flags & rwMATRIXTYPEORTHONORMAL) == rwMATRIXTYPEORTHONORMAL:
            D3D9MatrixInvertOrthoNormalized(D3D9InverseTransform, D3D9ActiveTransform)

            D3D9ActiveInverseTransform = D3D9InverseTransform
        else:
            RwMatrixInvert(D3D9InverseTransform, D3D9ActiveTransform)
            ((D3DMATRIX *)&D3D9InverseTransform)._14 = 0.0
            ((D3DMATRIX *)&D3D9InverseTransform)._24 = 0.0
            ((D3DMATRIX *)&D3D9InverseTransform)._34 = 0.0
            ((D3DMATRIX *)&D3D9InverseTransform)._44 = 1.0

            D3D9ActiveInverseTransform = D3D9InverseTransform

    if D3D9ActiveInverseTransform != D3D9IdentityMatrix:
        # #ifndef USE_D3DX
        RwV3dTransformPoint(pointLocalSpace, pointWorldSpace, D3D9ActiveInverseTransform)
        # #else
        D3DXVec3TransformCoord(pointLocalSpace, pointWorldSpace, D3D9ActiveInverseTransform )
        # #endif
    else:
        pointLocalSpace.x = pointWorldSpace.x
        pointLocalSpace.y = pointWorldSpace.y
        pointLocalSpace.z = pointWorldSpace.z

    RWRETURNVOID()

#
# _rwD3D9VSGetRadiusInLocalSpace
#
# On entry :
# On exit  :
void
_rwD3D9VSGetRadiusInLocalSpace(RwReal radiusWorldSpace, RwReal *radiusLocalSpace)
    RWFUNCTION(RWSTRING("_rwD3D9VSGetRadiusInLocalSpace"))
    RWASSERT(radiusLocalSpace != None)

    if D3D9ActiveTransform != None and (D3D9ActiveTransform.flags & rwMATRIXTYPEORTHONORMAL) != rwMATRIXTYPEORTHONORMAL:
        radiusVector: "RwV3d" = None
        RwReal squareLength, invlength

        if D3D9ActiveInverseTransform == None:
            RwMatrixInvert(D3D9InverseTransform, D3D9ActiveTransform)
            ((D3DMATRIX *)&D3D9InverseTransform)._14 = 0.0
            ((D3DMATRIX *)&D3D9InverseTransform)._24 = 0.0
            ((D3DMATRIX *)&D3D9InverseTransform)._34 = 0.0
            ((D3DMATRIX *)&D3D9InverseTransform)._44 = 1.0

            D3D9ActiveInverseTransform = D3D9InverseTransform

        radiusVector.z = radiusVector.y = radiusVector.x = 0.57735026918962576450914878050196

        # #ifndef USE_D3DX
        RwV3dTransformVector(radiusVector, radiusVector, D3D9ActiveInverseTransform)
        # #else
        D3DXVec3TransformNormal((D3DXVECTOR3 *)&radiusVector, (D3DXVECTOR3 *)&radiusVector, D3D9ActiveInverseTransform )
        # #endif

        squareLength = RwV3dDotProductMacro(radiusVector, radiusVector)
        rwInvSqrtMacro(invlength, squareLength)
        *radiusLocalSpace = radiusWorldSpace * invlength
    else:
        *radiusLocalSpace = radiusWorldSpace

    RWRETURNVOID()
