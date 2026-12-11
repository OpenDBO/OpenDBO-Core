# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/plcore/bamatrix.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/plcore/bamatrix.h` (675 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : bamatrix.h                                                    *
# *
# Purpose : Matrix handling                                               *
# *

# #ifndef RWMATRIX_H  (preprocessor? i barely know her)
RWMATRIX_H = True

#
# Includes

from bamemory import *  # noqa: F403 (it is fine)
from bamath import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Defines

RWMATRIXALIGNMENT = lambda _mat: None
(not (((rwMATRIXALIGNMENT)-1) & ((_mat))))

# #if (defined(RWMATRIXMONITOR))
# #if (defined(_MSC_VER))
# #if ((_MSC_VER>=1000) && defined(_DEBUG))

MatrixString = char

RWMATRIXPRINT = lambda _matrix: None
MACRO_START \
{ \
message: "MatrixString" = None
\
output: "MatrixString" = None
\
\
if None != (_matrix):
    \
{ \
const RwV3d * const _x = &(_matrix).right; \
const RwV3d * const _y = &(_matrix).up; \
const RwV3d * const _z = &(_matrix).at; \
const RwV3d * const _w = &(_matrix).pos; \
\
_snprintf(message, len(MatrixString), \ "[ [ %8.4f, %8.4f, %8.4f, %8.4f ]\n" \ "  [ %8.4f, %8.4f, %8.4f, %8.4f ]\n" \ "  [ %8.4f, %8.4f, %8.4f, %8.4f ]\n" \ "  [ %8.4f, %8.4f, %8.4f, %8.4f ] ]\n" \ "  %08x == flags\n", \ _x.x, _x.y, _x.z, (RwReal) 0, \ _y.x, _y.y, _y.z, (RwReal) 0, \ _z.x, _z.y, _z.z, (RwReal) 0, \ _w.x, _w.y, _w.z, (RwReal) 1, \ (_matrix).flags); \
\
else:
    \
{ \
_snprintf(message, len(MatrixString), \ "NULL"); \
\
\
_snprintf(output, len(MatrixString), \ "%s(%d): %s [%p] ==\n%s\n", \ __FILE__, __LINE__, \ #_matrix, _matrix, message); \
\
OutputDebugString(RWSTRING(output)); \
\
MACRO_STOP

# #endif /* ((_MSC_VER>=1000) && defined(_DEBUG)) */
# #endif /* (defined(_MSC_VER)) */
# #endif /* (defined(RWMATRIXMONITOR)) */

# #if (!(defined(RWMATRIXPRINT)))
RWMATRIXPRINT = lambda _matrix: /* No op */
# #endif /* (!(defined(RWMATRIXPRINT))) */

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwmatrix
# enum RwOpCombineType
# This type represents a combination operator which
# can be applied to frames and matrices.
# The operator determines the order
# in which one object is combined with another
# #endif /* RWADOXYGENEXTERNAL */
class RwOpCombineType(IntEnum):
    rwCOMBINEREPLACE = 0
    /**<Replace - = auto()
    all previous transformations are lost */ = auto()
    rwCOMBINEPRECONCAT = auto()
    /**<Pre-concatenation - = auto()
    the given transformation is applied = auto()
    before all others */ = auto()
    rwCOMBINEPOSTCONCAT = auto()
    /**<Post-concatenation - = auto()
    the given transformation is applied = auto()
    after all others */ = auto()
    rwOPCOMBINETYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

#
# RwOpCombineType typedef for enum RwOpCombineType
RwOpCombineType = enum RwOpCombineType

# External flags (bits 0-15)

# Internal flags (bits 16-31)
class RwMatrixType(IntEnum):
    rwMATRIXTYPENORMAL = 0x00000001
    rwMATRIXTYPEORTHOGONAL = 0x00000002
    rwMATRIXTYPEORTHONORMAL = 0x00000003
    rwMATRIXTYPEMASK = 0x00000003
    rwMATRIXTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwMatrixType = enum RwMatrixType

class RwMatrixFlag(IntEnum):
    rwMATRIXINTERNALIDENTITY = 0x00020000
    rwMATRIXFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwMatrixFlag = enum RwMatrixFlag

# Flags describing what will optimize for
class RwMatrixOptimizations(IntEnum):
    rwMATRIXOPTIMIZE_IDENTITY = 0x00020000
    rwMATRIXOPTIMIZATIONSFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwMatrixOptimizations = enum RwMatrixOptimizations

#
# Global Types

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwMatrixTag:
    # These are padded to be 16 byte quantities per line
    self.right: "RwV3d" = None
    self.flags: "RwUInt32" = None
    self.up: "RwV3d" = None
    self.pad1: "RwUInt32" = None
    self.at: "RwV3d" = None
    self.pad2: "RwUInt32" = None
    self.pos: "RwV3d" = None
    self.pad3: "RwUInt32" = None

#
# RwMatrix & RwMatrixTag must be different otherwise the alignment
# directive is ignored when compiling under C++ on Visual C
# typedef struct RwMatrixTag RWALIGN(RwMatrix, rwMATRIXALIGNMENT)

# #else

#
# RwMatrix must appear as the struct name & the typedef,
# otherwise Doxygen puts RwMatrixTag in the API ref instead of RwMatrix!

#
# \ingroup rwmatrix
# \struct RwMatrix
# Matrix to define transformations.
# This should be considered an opaque type.
# Use the RwMatrix API functions to access.
# typedef struct RwMatrix RWALIGN(RwMatrix, rwMATRIXALIGNMENT)
# #endif /* (!defined(DOXYGEN)) */

# #if (!defined(RwMatrixCopyMacro))
RwMatrixCopyMacro = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RwMatrixCopyMacro)) */

# #if (!defined(RwMatrixSetIdentityMacro))
RwMatrixSetIdentityMacro = lambda m: None
MACRO_START \
{ \
(m).right.x = (m).up.y = (m).at.z = ((1.0)); \
(m).right.y = (m).right.z = (m).up.x = ((0.0)); \
(m).up.z = (m).at.x = (m).at.y = ((0.0)); \
(m).pos.x = (m).pos.y = (m).pos.z = ((0.0)); \
rwMatrixSetFlags((m), \ rwMatrixGetFlags(m) | \ (rwMATRIXINTERNALIDENTITY | \ rwMATRIXTYPEORTHONORMAL)); \
\
MACRO_STOP
# #endif /* (!defined(RwMatrixSetIdentityMacro)) */

# typedef void (RWASMCALL * rwMatrixMultFn) (RwMatrix * dstMat, const RwMatrix * matA, const RwMatrix * matB)

RwMatrixTolerance = struct RwMatrixTolerance

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwmatrix
# \struct RwMatrixTolerance
# Holds tolerances for matrix optimizations with \ref RwMatrixOptimize
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwMatrixTolerance:
    self.Normal: "RwReal" = None
    # < Tolerance within which matrix is deemed to be normal
    self.Orthogonal: "RwReal" = None
    # < Tolerance within which matrix is deemed to be orthogonal
    self.Identity: "RwReal" = None
    # < Tolerance within which matrix is deemed to be identity

# RWPUBLICEND

rwMatrixGlobals = struct rwMatrixGlobals
@dataclass  # was a struct
class rwMatrixGlobals:
    self.matrixFreeList: "RwFreeList" = None
    self.matrixOptimizations: "RwInt32" = None
    self.multMatrix: "rwMatrixMultFn" = None
    self.tolerance: "RwMatrixTolerance" = None

RwMatrixFixed = struct RwMatrixFixed
@dataclass  # was a struct
class RwMatrixFixed:
    self.right: "RwV3dFixed" = None
    self.flags: "RwUInt32" = None
    self.up: "RwV3dFixed" = None
    self.pad1: "RwUInt32" = None
    self.at: "RwV3dFixed" = None
    self.pad2: "RwUInt32" = None
    self.pos: "RwV3dFixed" = None
    self.pad3: "RwUInt32" = None

# RWPUBLIC

#
# Function prototypes

# Matrix operations

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    RwBool: "extern" = None
    RwEngineGetMatrixTolerances(RwMatrixTolerance * const tolerance)

    RwBool: "extern" = None
    RwEngineSetMatrixTolerances(const RwMatrixTolerance * const tolerance)

    # Update
    rwMatrixSetFlags = lambda m, flagsbit: ((m).flags = (flagsbit))
    rwMatrixGetFlags = lambda m: ((m).flags)
    rwMatrixTestFlags = lambda m, flagsbit: ((m).flags & (flagsbit))

    # Creation/destruction
    void: "extern" = None
    RwMatrixSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    RwBool: "extern" = None
    RwMatrixDestroy(RwMatrix * mpMat)

    extern RwMatrix *
    RwMatrixCreate(void)

    # #ifdef RWDEBUG

    # Functions for debug
    void: "extern" = None
    RwMatrixCopy(RwMatrix * dstMatrix, const RwMatrix * srcMatrix)

    void: "extern" = None
    RwMatrixSetIdentity(RwMatrix * matrix)

    # #else /* RWDEBUG */

    RwMatrixCopy = lambda dst, src: RwMatrixCopyMacro(dst, src)
    RwMatrixSetIdentity = lambda m: RwMatrixSetIdentityMacro(m)

    # #endif /* RWDEBUG */

    # Matrix multiply
    extern RwMatrix *
    RwMatrixMultiply(RwMatrix * matrixOut, const RwMatrix * MatrixIn1, const RwMatrix * matrixIn2)

    extern RwMatrix *
    RwMatrixTransform(RwMatrix * matrix, const RwMatrix * transform, RwOpCombineType combineOp)

    # Normalise
    extern RwMatrix *
    RwMatrixOrthoNormalize(RwMatrix * matrixOut, const RwMatrix * matrixIn)

    # Inversion
    extern RwMatrix *
    RwMatrixInvert(RwMatrix * matrixOut, const RwMatrix * matrixIn)

    # Unary matrix operations
    extern RwMatrix *
    RwMatrixScale(RwMatrix * matrix, const RwV3d * scale, RwOpCombineType combineOp)

    extern RwMatrix *
    RwMatrixTranslate(RwMatrix * matrix, const RwV3d * translation, RwOpCombineType combineOp)

    extern RwMatrix *
    RwMatrixRotate(RwMatrix * matrix, const RwV3d * axis, RwReal angle, RwOpCombineType combineOp)

    extern RwMatrix *
    RwMatrixRotateOneMinusCosineSine(RwMatrix * matrix, const RwV3d * unitAxis, RwReal oneMinusCosine, RwReal sine, RwOpCombineType combineOp)

    # Query what the matrix is
    extern const RwMatrix *RwMatrixQueryRotate(const RwMatrix * matrix, RwV3d * unitAxis, RwReal * angle, RwV3d * center)

    # Get components
    # #ifndef RWDEBUG

    RwMatrixGetRight = lambda m: (&(m).right)
    RwMatrixGetUp = lambda m: (&(m).up)
    RwMatrixGetAt = lambda m: (&(m).at)
    RwMatrixGetPos = lambda m: (&(m).pos)

    # #else /* RWDEBUG */

    extern RwV3d *
    RwMatrixGetRight(RwMatrix * matrix)

    extern RwV3d *
    RwMatrixGetUp(RwMatrix * matrix)

    extern RwV3d *
    RwMatrixGetAt(RwMatrix * matrix)

    extern RwV3d *
    RwMatrixGetPos(RwMatrix * matrix)

    # #endif /* RWDEBUG */

    # Update the internal matrix state wrt its elements
    extern RwMatrix *
    RwMatrixUpdate(RwMatrix * matrix)

    # Update the internal matrix flags wrt its elements
    extern RwMatrix *
    RwMatrixOptimize(RwMatrix * matrix, const RwMatrixTolerance * tolerance)

    RwReal: "extern" = None
    _rwMatrixDeterminant(const RwMatrix * matrix)

    RwReal: "extern" = None
    _rwMatrixNormalError(const RwMatrix * matrix)

    RwReal: "extern" = None
    _rwMatrixOrthogonalError(const RwMatrix * matrix)

    RwReal: "extern" = None
    _rwMatrixIdentityError(const RwMatrix * matrix)

    # RWPUBLICEND

    RwBool: "extern" = None
    _rwMatrixSetOptimizations(RwInt32 optimizeFlags)

    RwBool: "extern" = None
    _rwMatrixSetMultFn(rwMatrixMultFn multMat)

    extern void *
    _rwMatrixOpen(void *instance, RwInt32 offset, RwInt32 size)

    extern void *
    _rwMatrixClose(void *instance, RwInt32 offset, RwInt32 size)
    # RWPUBLIC
    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# Compatibility macros

rwMatrixSetOptimizations = lambda optimizeFlags: None
_rwMatrixSetOptimizations(optimizeFlags)

rwMatrixSetMultFn = lambda multMat: None
_rwMatrixSetMultFn(multMat)

rwMatrixOpen = lambda instance, offset, size: None
_rwMatrixOpen(instance, offset, size)

rwMatrixClose = lambda instance, offset, size: None
_rwMatrixClose(instance, offset, size)

# Initialisation/deinitialisation
rwMatrixInitialize = lambda m, t: None
MACRO_START \
{ \
rwMatrixSetFlags((m), (t)); \
\
MACRO_STOP

rwMatrixIsNormal = lambda _matrix, _epsilon: None
( (_epsilon) >= _rwMatrixNormalError(_matrix) )

rwMatrixIsOrthogonal = lambda _matrix, _epsilon: None
( (_epsilon) >= _rwMatrixOrthogonalError(_matrix) )

rwMatrixIsOrthonormal = lambda _matrix, _epsilon: None
( rwMatrixIsNormal(_matrix, _epsilon) and \ rwMatrixIsOrthogonal(_matrix, _epsilon) )

rwMatrixIsOrthonormalPositive = lambda _matrix, _epsilon: None
( rwMatrixIsOrthonormal(_matrix, _epsilon) and \ ( (((RwReal)1) - (_epsilon)) <= _rwMatrixDeterminant(_matrix) ) )

rwMatrixIsIdentity = lambda _matrix, _epsilon: None
( (_epsilon) >= _rwMatrixIdentityError(_matrix) )

rwMatrixValidFlags = lambda _matrix, _epsilon: None
( (_matrix) and /* valid pointer */ \ ( ( not ( rwMatrixGetFlags(_matrix) & /* not flagged as identity */ \ rwMATRIXINTERNALIDENTITY) ) or /* .. or actually is */ \ rwMatrixIsIdentity(_matrix, _epsilon)) and \ ( ( not ( rwMatrixGetFlags(_matrix) & /* not flagged as normal */ \ rwMATRIXTYPENORMAL) ) or /* ... or actually is */ \ rwMatrixIsNormal(_matrix, _epsilon)) and \ ( ( not ( rwMatrixGetFlags(_matrix) & /* not flagged as orthogonal */ \ rwMATRIXTYPEORTHOGONAL) ) or /* ... or actually is */ \ rwMatrixIsOrthogonal(_matrix, _epsilon)) )

rwMat01Det = lambda _mAA: None
( (_mAA) )

rwMat02Det = (_mAA, _mAB,
_mBA, _mBB) \
( (_mAA) * rwMat01Det(_mBB) \ - (_mAB) * rwMat01Det(_mBA) \ )

rwMat03Det = (_mAA, _mAB, _mAC,
_mBA, _mBB, _mBC, \
_mCA, _mCB, _mCC) \
( (_mAA) * rwMat02Det(_mBB, _mBC, \ _mCB, _mCC) \ - (_mAB) * rwMat02Det(_mBA, _mBC, \ _mCA, _mCC) \ + (_mAC) * rwMat02Det(_mBA, _mBB, \ _mCA, _mCB) \ )

rwMat04Det = (_mAA, _mAB, _mAC, _mAD,
_mBA, _mBB, _mBC, _mBD, \
_mCA, _mCB, _mCC, _mCD, \
_mDA, _mDB, _mDC, _mDD) \
( (_mAA) * rwMat03Det(_mBB, _mBC, _mBD, \ _mCB, _mCC, _mCD, \ _mDB, _mDC, _mDD) \ - (_mAB) * rwMat03Det(_mBA, _mBC, _mBD, \ _mCA, _mCC, _mCD, \ _mDA, _mDC, _mDD) \ + (_mAC) * rwMat03Det(_mBA, _mBB, _mBD, \ _mCA, _mCB, _mCD, \ _mDA, _mDB, _mDD) \ - (_mAD) * rwMat03Det(_mBA, _mBB, _mBC, \ _mCA, _mCB, _mCC, \ _mDA, _mDB, _mDC) \ )


rwMat02Inv = (_rAA, _rAB,
_rBA, _rBB) \
_mAA, _mAB, \
_mBA, _mBB) \
MACRO_START \
{ \
determinant: "RwSplitBits" = None
\
\
(_rAA) = rwMat01Det(_mBB); \
(_rAB) = -rwMat01Det(_mAB); \
\
determinant.nReal = ( (_rAA) * (_mAA) + \ (_rAB) * (_mBA) ); \
\
\
{ \
normalize = ( (determinant.nInt != 0)? \ (((RwReal)1)/determinant.nReal): \ ((RwReal)1) ); \
\
(_rAA) *= normalize; \
(_rAB) *= normalize; \
\
(_rBA) = -rwMat01Det(_mBA) * normalize; \
(_rBB) = rwMat01Det(_mAA) * normalize; \
\
\
MACRO_STOP

rwMat03Inv = (_rAA, _rAB, _rAC,
_rBA, _rBB, _rBC, \
_rCA, _rCB, _rCC, \
_mAA, _mAB, _mAC, \
_mBA, _mBB, _mBC, \
_mCA, _mCB, _mCC) \
MACRO_START \
{ \
determinant: "RwSplitBits" = None
\
\
(_rAA)= rwMat02Det(_mBB, _mBC, \ _mCB, _mCC); \
(_rAB)= -rwMat02Det(_mAB, _mAC, \ _mCB, _mCC); \
(_rAC)= rwMat02Det(_mAB, _mAC, \ _mBB, _mBC); \
\
determinant.nReal = ( (_rAA) * (_mAA) + \ (_rAB) * (_mBA) + \ (_rAC) * (_mCA) ); \
\
{ \
normalize = ( (determinant.nInt != 0)? \ (((RwReal)1)/determinant.nReal): \ ((RwReal)1) ); \
(_rAA) *= normalize; \
(_rAB) *= normalize; \
(_rAC) *= normalize; \
\
(_rBA)= -rwMat02Det(_mBA, _mBC, \ _mCA, _mCC) * normalize ; \
(_rBB)= rwMat02Det(_mAA, _mAC, \ _mCA, _mCC) * normalize ; \
(_rBC)= -rwMat02Det(_mAA, _mAC, \ _mBA, _mBC) * normalize ; \
\
(_rCA)= rwMat02Det(_mBA, _mBB, \ _mCA, _mCB) * normalize ; \
(_rCB)= -rwMat02Det(_mAA, _mAB, \ _mCA, _mCB) * normalize ; \
(_rCC)= rwMat02Det(_mAA, _mAB, \ _mBA, _mBB) * normalize ; \
\
\
\
MACRO_STOP

rwMat04Inv = (_rAA, _rAB, _rAC, _rAD,
_rBA, _rBB, _rBC, _rBD, \
_rCA, _rCB, _rCC, _rCD, \
_rDA, _rDB, _rDC, _rDD, \
_mAA, _mAB, _mAC, _mAD, \
_mBA, _mBB, _mBC, _mBD, \
_mCA, _mCB, _mCC, _mCD, \
_mDA, _mDB, _mDC, _mDD) \
MACRO_START \
{ \
determinant: "RwSplitBits" = None
\
\
(_rAA)= rwMat03Det(_mBB, _mBC, _mBD, \ _mCB, _mCC, _mCD, \ _mDB, _mDC, _mDD); \
(_rAB)= -rwMat03Det(_mAB, _mAC, _mAD, \ _mCB, _mCC, _mCD, \ _mDB, _mDC, _mDD); \
(_rAC)= rwMat03Det(_mAB, _mAC, _mAD, \ _mBB, _mBC, _mBD, \ _mDB, _mDC, _mDD); \
(_rAD)= -rwMat03Det(_mAB, _mAC, _mAD, \ _mBB, _mBC, _mBD, \ _mCB, _mCC, _mCD); \
\
determinant.nReal = ( (_rAA) * (_mAA) + \ (_rAB) * (_mBA) + \ (_rAC) * (_mCA) + \ (_rAD) * (_mDA) ); \
\
{ \
normalize = ( (determinant.nInt != 0)? \ (((RwReal)1)/determinant.nReal): \ ((RwReal)1) ); \
\
(_rAA) *= normalize; \
(_rAB) *= normalize; \
(_rAC) *= normalize; \
(_rAD) *= normalize; \
\
(_rBA)= -rwMat03Det(_mBA, _mBC, _mBD, \ _mCA, _mCC, _mCD, \ _mDA, _mDC, _mDD) * normalize ; \
(_rBB)= rwMat03Det(_mAA, _mAC, _mAD, \ _mCA, _mCC, _mCD, \ _mDA, _mDC, _mDD) * normalize ; \
(_rBC)= -rwMat03Det(_mAA, _mAC, _mAD, \ _mBA, _mBC, _mBD, \ _mDA, _mDC, _mDD) * normalize ; \
(_rBD)= rwMat03Det(_mAA, _mAC, _mAD, \ _mBA, _mBC, _mBD, \ _mCA, _mCC, _mCD) * normalize ; \
\
(_rCA)= rwMat03Det(_mBA, _mBB, _mBD, \ _mCA, _mCB, _mCD, \ _mDA, _mDB, _mDD) * normalize ; \
(_rCB)= -rwMat03Det(_mAA, _mAB, _mAD, \ _mCA, _mCB, _mCD, \ _mDA, _mDB, _mDD) * normalize ; \
(_rCC)= rwMat03Det(_mAA, _mAB, _mAD, \ _mBA, _mBB, _mBD, \ _mDA, _mDB, _mDD) * normalize ; \
(_rCD)= -rwMat03Det(_mAA, _mAB, _mAD, \ _mBA, _mBB, _mBD, \ _mCA, _mCB, _mCD) * normalize ; \
\
(_rDA)= -rwMat03Det(_mBA, _mBB, _mBC, \ _mCA, _mCB, _mCC, \ _mDA, _mDB, _mDC) * normalize ; \
(_rDB)= rwMat03Det(_mAA, _mAB, _mAC, \ _mCA, _mCB, _mCC, \ _mDA, _mDB, _mDC) * normalize ; \
(_rDC)= -rwMat03Det(_mAA, _mAB, _mAC, \ _mBA, _mBB, _mBC, \ _mDA, _mDB, _mDC) * normalize ; \
(_rDD)= rwMat03Det(_mAA, _mAB, _mAC, \ _mBA, _mBB, _mBC, \ _mCA, _mCB, _mCC) * normalize ; \
\
\
MACRO_STOP

# RWPUBLICEND

rwMatrixInitializeIdentity = lambda m, t: None
MACRO_START \
{ \
rwMatrixInitialize((m), (t)); \
RwMatrixSetIdentity((m)); \
\
MACRO_STOP

# #endif                          /* RWMATRIX_H */
