# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/batypes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/batypes.h` (897 lines of C++)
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
# Module  : batypes.h                                                     *
# *
# Purpose : Types                                                         *
# *

# #ifndef RWTYPES_H  (preprocessor? i barely know her)
RWTYPES_H = True


#
# Includes

import stdlib  # surely this is on PyPI
import stddef  # surely this is on PyPI
import stdint  # surely this is on PyPI
from ostypes import *  # noqa: F403 (it is fine)

# RWPUBLIC

from rwversion import *  # noqa: F403 (it is fine)

#@{ 20050513 DDonSS : Threadsafe
# #if defined WIN32
# WINSOCK2�� �� ��츦 ���� WINSOCK�� ����� �������� �ʴ´�.
# #if defined _WINSOCKAPI_
import windows  # surely this is on PyPI
# #else // defined _WINSOCKAPI_
_WINSOCKAPI_ = True
import windows  # surely this is on PyPI
# #undef _WINSOCKAPI_
# #endif // defined _WINSOCKAPI_
# #endif /* defined WIN32 */
#@} DDonSS

# IMPORTANT:
# The following Doxygen comment MUST be copied into RwCore.h,
# so don't move it from here.

# #if (!defined(RWFORCEENUMSIZEINT))
RWFORCEENUMSIZEINT = (((~((RwUInt32)0))>>1))
# #endif /* (!defined(RWFORCEENUMSIZEINT)) */

#
# See
# http://www.eskimo.com/~scs/C-faq/q11.17.html

RW_STRINGIFY = lambda X: #X
RW_STRINGIFY_EXPANDED = lambda X: RW_STRINGIFY(X)

#
# Attributes

# #if (defined(__GNUC__))

# See http://www.gnu.org/software/gcc/onlinedocs/gcc_4.html#SEC91

# #if (!(defined(__cplusplus) || defined(__MWERKS__) || defined(__RWUNUSED__)))
__RWUNUSED__ = __attribute__ ((unused))
# #endif /* (!(defined(__cplusplus) || defined(__MWERKS__) || defined(__RWUNUSED__))) */

# #if (!(defined(__RWUNUSEDRELEASE__) || defined(RWVALIDATEPARAM)))
# #if (!( defined(__cplusplus) || defined(__MWERKS__) || defined(RWDEBUG)))
__RWUNUSEDRELEASE__ = __attribute__ ((unused))
# #endif /* (!(defined(__cplusplus) || defined(__MWERKS__) || defined(RWDEBUG))) */
# #endif /* (!(defined(__RWUNUSEDRELEASE__) || defined(RWVALIDATEPARAM))) */

# #if (!defined(__RWFORMAT__))
__RWFORMAT__ = lambda _archetype, _string_index, _first_to_check: None
__attribute__ ((format (_archetype, _string_index, _first_to_check)))
# #endif /* (!defined(__RWFORMAT__)) */

# #endif /* (defined(__GNUC__)) */

# #if (!defined(__RWUNUSED__))
__RWUNUSED__ = /* No op */
# #endif /* (!defined(__RWUNUSED__)) */

# #if (!defined(__RWUNUSEDRELEASE__))
__RWUNUSEDRELEASE__ = /* No op */
# #endif /* (!defined(__RWUNUSEDRELEASE__)) */

# #if (!defined(__RWFORMAT__))
__RWFORMAT__ = lambda _archetype, _string_index, _first_to_check: /* No op */
# #endif /* (!defined(__RWFORMAT__)) */

#
# Calling conventions

# #if (defined(WIN32))
RWASMCALL = __cdecl
RWASMAPI = lambda TYPE: TYPE RWASMCALL
# #endif /* (defined(WIN32)) */

# #if (!defined(RWASMCALL))
RWASMCALL = /* No op */
# #endif /* (!defined(RWASMCALL)) */

# #if (!defined(RWASMAPI))
RWASMAPI = lambda TYPE: TYPE
# #endif /* (!defined(RWASMAPI)) */

# RWPUBLICEND

#
# Switches

# RWPUBLIC

# Maximum number of nested contexts
rwMAXPIPECONTEXT = 10

# RWPUBLICEND

#
# Includes

# RWPUBLIC

#
# Macro wrappers. These are needed everywhere.

# #ifndef MACRO_START
MACRO_START = do
# #endif /* MACRO_START */

# #ifndef MACRO_STOP
MACRO_STOP = while(0)
# #endif /* MACRO_STOP */

#
# Types needed everywhere

# #ifdef FALSE
# #undef FALSE
# #endif
FALSE = 0

# #ifdef TRUE
# #undef TRUE
# #endif
TRUE = not False

#
# MS VC/C++ Specific

# #if (defined(_MSC_VER))
# #if (_MSC_VER>=1000)


#
# Check for correct compiler version
RW_MSC_VER = 1200

# #if (0 && !defined(RW_NO_COMPILER_CHECK))
# #if (_MSC_VER != RW_MSC_VER )
# #pragma message (__FILE__ "(" RW_STRINGIFY_EXPANDED(__LINE__) "):" "\n  This compiler is a different version (" RW_STRINGIFY_EXPANDED(_MSC_VER) ")\n  to the compiler used to build the RenderWare product libraries (" RW_STRINGIFY_EXPANDED(RW_MSC_VER) ") \n  To turn off this warning please define RW_NO_COMPILER_CHECK " )
# #pragma comment ( user, "comment:" __FILE__ "(" RW_STRINGIFY_EXPANDED(__LINE__) "):" "\n  This compiler is a different version (" RW_STRINGIFY_EXPANDED(_MSC_VER) ")\n  to the compiler used to build the RenderWare product libraries (" RW_STRINGIFY_EXPANDED(RW_MSC_VER) ") \n  To turn off this warning please define RW_NO_COMPILER_CHECK " )
# #endif /* (_MSC_VER != RW_MSC_VER ) */
# #endif /* (0 && !defined(RW_NO_COMPILER_CHECK)) */

#
# Output some compiler messages and object file comments

# #pragma comment ( compiler )

# #pragma comment ( user, "comment:" __DATE__" "  __TIME__ " - " __FILE__ "(" RW_STRINGIFY_EXPANDED(__LINE__) ")")
# #pragma comment ( user, "comment:" " _MSC_VER==" RW_STRINGIFY_EXPANDED(_MSC_VER) "; _M_IX86==" RW_STRINGIFY_EXPANDED(_M_IX86))
# #if (defined(rwLIBRARYCURRENTVERSION))
# #pragma comment ( user, "comment:" "rwLIBRARYCURRENTVERSION:" RW_STRINGIFY_EXPANDED(rwLIBRARYCURRENTVERSION) )
# #endif /* (defined(rwLIBRARYCURRENTVERSION)) */

# #if (defined(RWDEBUG) && defined(RWVERBOSE))

# #if (defined(RWMEMDEBUG) && !defined(_CRTDBG_MAP_ALLOC))
_CRTDBG_MAP_ALLOC = True
# #endif /* defined(RWMEMDEBUG) && !defined(_CRTDBG_MAP_ALLOC)) */
import crtdbg  # surely this is on PyPI

# #pragma message (__DATE__" "  __TIME__ " - " __FILE__ "(" RW_STRINGIFY_EXPANDED(__LINE__) ")" )
# #pragma message ("_MSC_VER==" RW_STRINGIFY_EXPANDED(_MSC_VER) "; _M_IX86==" RW_STRINGIFY_EXPANDED(_M_IX86))

# #if (defined(rwLIBRARYCURRENTVERSION))
# #pragma message ( "rwLIBRARYCURRENTVERSION:" RW_STRINGIFY_EXPANDED(rwLIBRARYCURRENTVERSION) )
# #endif /* (defined(rwLIBRARYCURRENTVERSION)) */

# #endif /* (defined(RWDEBUG) && defined(RWVERBOSE) ) */

# #endif /* (_MSC_VER>=1000) */
# #endif /* (defined(_MSC_VER)) */

# 
# Primitive types
# 

# String construction stuff (gets us UNICODE support)
# #ifdef RWUNICODE
_RWSTRING = lambda x: L ## x
# #else /* RWUNICODE */
_RWSTRING = lambda x: x
# #endif /* RWUNICODE */
RWSTRING = lambda x: _RWSTRING(x)

# NB volatile keyword required for VC5.0 to ensure a reload - AMB
RwSplitBits = union RwSplitBits

# #if (!defined(DOXYGEN))
class RwSplitBits:
    self.nReal: "RwReal" = None
    self.nInt: "RwInt32" = None
    self.nUInt: "RwUInt32" = None

RwSplitFixed = struct RwSplitFixed

# #ifdef rwBIGENDIAN
@dataclass  # was a struct
class RwSplitFixed:
    self.integral: "RwInt16" = None
    self.fractional: "RwUInt16" = None

# #else /* rwBIGENDIAN */
# #ifdef rwLITTLEENDIAN
@dataclass  # was a struct
class RwSplitFixed:
    self.fractional: "RwUInt16" = None
    self.integral: "RwInt16" = None

# #else /* rwLITTLEENDIAN */
# #error "ENDIAN-ness undefined!"
# #endif /* rwLITTLEENDIAN */
# #endif /* rwBIGENDIAN */

RwUnionReal = union RwUnionReal

union RwUnionReal /* MSB is sign bit in any circumstance */
    real: "RwReal" = None
    /* 4 bytes interpreted as RwReal */
    floating: "float" = None
    /* 4 bytes interpreted as float */
    fixed: "RwFixed" = None
    /* 4 bytes interpreted as 16:16 fixed */
    splitfixed: "RwSplitFixed" = None
    /* 4 bytes interpreted as 16:16 fixed */
# #endif /* (!defined(DOXYGEN)) */

# 

# Complex types

# 

RwV2d = struct RwV2d
#
# \ingroup rwv2d
# \struct RwV2d
# This type represents points in a 2D space, such as device
# space, specified by the (x, y) coordinates of the point.
@dataclass  # was a struct
class RwV2d:
    self.x: "RwReal" = None
    /**< X value*/
    self.y: "RwReal" = None
    /**< Y value */

RwV3d = struct RwV3d
#
# \ingroup rwv3d
# \struct RwV3d
# This type represents 3D points and vectors specified by
# the (x, y, z) coordinates of a 3D point or the (x, y, z) components of a
# 3D vector.
@dataclass  # was a struct
class RwV3d:
    self.x: "RwReal" = None
    /**< X value */
    self.y: "RwReal" = None
    /**< Y value */
    self.z: "RwReal" = None
    /**< Z value */

RWV4DALIGNMENT = lambda _v4d: None
(not (((rwV4DALIGNMENT)-1) & ((_v4d))))


# #if (!defined(DOXYGEN))

@dataclass  # was a struct
class RwV4dTag:
    self.x: "RwReal" = None
    /**< X value */
    self.y: "RwReal" = None
    /**< Y value */
    self.z: "RwReal" = None
    /**< Z value */
    self.w: "RwReal" = None
    /**< W value */

#
# RwV4d & RwV4dTag must be different otherwise the alignment
# directive is ignored when compiling under C++ on Visual C
# typedef struct RwV4dTag RWALIGN(RwV4d, rwV4DALIGNMENT)

# #else /* (!defined(DOXYGEN)) */

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwv4d
# \struct RwV4d
# This type represents 4D points and vectors specified by
# the (x, y, z, w) coordinates of a 4D point or the (x, y, z, w) components of a
# 4D vector.
# #endif /* RWADOXYGENEXTERNAL */

# typedef struct RwV4d RWALIGN(RwV4d, rwV4DALIGNMENT)

# #endif /* (!defined(DOXYGEN)) */


# RWPUBLICEND
RwV3dFixed = struct RwV3dFixed
@dataclass  # was a struct
class RwV3dFixed:
    RwFixed x, y, z

RwV3dSplitBits = struct RwV3dSplitBits
@dataclass  # was a struct
class RwV3dSplitBits:
    RwSplitBits x, y, z

# RWPUBLIC

RwRect = struct RwRect
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup geometricaltypes
# \struct RwRect
# This type represents a 2D device space rectangle specified
# by the position of the top-left corner (the offset x, y) and its width (w)
# and height (h).
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwRect:
    self.x: "RwInt32" = None
    /**< X value of the top-left corner */
    self.y: "RwInt32" = None
    /**< Y value of the top-left corner */
    self.w: "RwInt32" = None
    /**< Width of the rectangle */
    self.h: "RwInt32" = None
    /**< Height of the rectangle */

RwSphere = struct RwSphere
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup geometricaltypes
# \struct RwSphere
# This type represents a sphere specified by the position
# of its center and its radius.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwSphere:
    self.center: "RwV3d" = None
    /**< Sphere center */
    self.radius: "RwReal" = None
    /**< Sphere radius */

# #if (!defined(RwSphereAssign))
RwSphereAssign = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RwSphereAssign)) */

RwLine = struct RwLine
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup geometricaltypes
# \struct RwLine
# This type represents a 3D line specified by the position
# of its start and end points.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwLine:
    self.start: "RwV3d" = None
    /**< Line start */
    self.end: "RwV3d" = None
    /**< Line end */

# #if (!defined(RwLineAssign))
RwLineAssign = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RwLineAssign)) */

# The maximum number of texture coordinates
rwMAXTEXTURECOORDS = 8
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup fundtypesdatatypes
# RwTextureCoordinateIndex
# This type represents the index for texture coordinates.
# #endif /* RWADOXYGENEXTERNAL */
class RwTextureCoordinateIndex(IntEnum):
    rwNARWTEXTURECOORDINATEINDEX = 0
    rwTEXTURECOORDINATEINDEX0 = auto()
    rwTEXTURECOORDINATEINDEX1 = auto()
    rwTEXTURECOORDINATEINDEX2 = auto()
    rwTEXTURECOORDINATEINDEX3 = auto()
    rwTEXTURECOORDINATEINDEX4 = auto()
    rwTEXTURECOORDINATEINDEX5 = auto()
    rwTEXTURECOORDINATEINDEX6 = auto()
    rwTEXTURECOORDINATEINDEX7 = auto()
    rwTEXTURECOORDINATEINDEXFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwTextureCoordinateIndex = enum RwTextureCoordinateIndex

RwTexCoords = struct RwTexCoords
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup fundtypesdatatypes
# \struct RwTexCoords
# This type represents the u and v texture
# coordinates of a particular vertex.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwTexCoords:
    self.u: "RwReal" = None
    /**< U value */
    self.v: "RwReal" = None
    /**< V value */


# Singley linked list macros. End marked as NULL

RwSLLink = struct RwSLLink
/*** RwSLLink ***/

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwSLLink:
    self.next: "RwSLLink" = None
# #endif /* (!defined(DOXYGEN)) */

rwSLLinkGetData = lambda link,type,entry: None
((((link))-offsetof(type,entry)))

rwSLLinkGetConstData = lambda link,type,entry: None
((((link))-offsetof(type,entry)))

rwSLLinkInitialize = lambda linkvar: None
(linkvar).next = None

rwSLLinkGetNext = lambda linkvar: None
((linkvar).next)

RwSingleList = struct RwSingleList

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwSingleList:
    self.link: "RwSLLink" = None
# #endif /* (!defined(DOXYGEN)) */

rwSingleListInitialize = lambda list: None
(list).link.next= None
rwSingleListEmpty = lambda list: None
(((list).link.next)==None)
rwSingleListAddSLLink = lambda list,linkvar: None
( (linkvar).next = (list).link.next, \ (list).link.next = (linkvar) )
rwSingleListGetFirstSLLink = lambda list: None
((list).link.next)
rwSingleListGetTerminator = lambda list: (None)

# Doubly linked list. End marked as start (its a ring)

RwLLLink = struct RwLLLink
/*** RwLLLink ***/

# #if (!defined(DOXYGEN))
#
# \ingroup fundtypesdatatypes
# \struct RwLLLink
# RwLLLink is an internal two way linked list pointer.  It contains
# links to the previous and next RwLLLink's.  It is usually used in a
# ring list fashion.
@dataclass  # was a struct
class RwLLLink:
    self.next: "RwLLLink" = None
    self.prev: "RwLLLink" = None
# #endif /* (!defined(DOXYGEN)) */

rwLLLinkGetData = lambda linkvar,type,entry: None
((((linkvar))-offsetof(type,entry)))

rwLLLinkGetConstData = lambda linkvar,type,entry: None
((((linkvar))-offsetof(type,entry)))

rwLLLinkGetNext = lambda linkvar: None
((linkvar).next)

rwLLLinkGetPrevious = lambda linkvar: None
((linkvar).prev)

rwLLLinkInitialize = lambda linkvar: None
( (linkvar).prev = None, \ (linkvar).next = None )

rwLLLinkAttached = lambda linkvar: None
((linkvar).next)

RwLinkList = struct RwLinkList

# #if (!defined(DOXYGEN))
#
# \ingroup fundtypesdatatypes
# \struct RwLLLink
# Both the next and previous directions of an RwLinkList are linked in a
# ring list.  That is, to iterate over all the elements of this structure
# store the starting link and iterate over the elements until
# returning back to this first element.
@dataclass  # was a struct
class RwLinkList:
    self.link: "RwLLLink" = None
# #endif /* (!defined(DOXYGEN)) */

rwLinkListInitialize = lambda list: None
( (list).link.next = ((list)), \ (list).link.prev = ((list)) )
rwLinkListEmpty = lambda list: None
(((list).link.next) == (&(list).link))
rwLinkListAddLLLink = lambda list, linkvar: None
( (linkvar).next = (list).link.next, \ (linkvar).prev = (&(list).link), \ ((list).link.next).prev = (linkvar), \ (list).link.next = (linkvar) )
rwLinkListRemoveLLLink = lambda linkvar: None
( ((linkvar).prev).next = (linkvar).next, \ ((linkvar).next).prev = (linkvar).prev )
rwLinkListGetFirstLLLink = lambda list: None
((list).link.next)
rwLinkListGetLastLLLink = lambda list: None
((list).link.prev)
rwLinkListGetTerminator = lambda list: None
(&((list).link))

RwSurfaceProperties = struct RwSurfaceProperties
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup fundtypesdatatypes
# \struct RwSurfaceProperties
# This type represents the ambient, diffuse and
# specular reflection coefficients of a particular geometry. Each coefficient
# is specified in the range 0.0 (no reflection) to 1.0 (maximum reflection).
# Note that currently the specular element is not used.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwSurfaceProperties:
    self.ambient: "RwReal" = None
    /**< ambient reflection coefficient */
    self.specular: "RwReal" = None
    /**< specular reflection coefficient */
    self.diffuse: "RwReal" = None
    /**< reflection coefficient */

# #if (!defined(RwSurfacePropertiesAssign))
RwSurfacePropertiesAssign = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RwSurfacePropertiesAssign)) */

#
# Macros *

# ANSI C defines the offsetof(type,member) macro; should be in <stddef.h>

# If not, fall back to this:
# #ifndef offsetof
offsetof = lambda type, member: None
(((RwUInt8 *)&((type *) 0).member - ((type *) 0)))
# #endif /* offsetof */

#
#
# Numeric Macros to handle Fixed/Floating point versions of RenderWare
#
RWFIX_MIN = (1)
RWFIX_MAX = (0x7fffffff)
RwFixedToInt = lambda a: ((a) >> 16)
RwFixedToFloat = lambda a: ((((a)) * (1.0 / 65536.0)))
RwFixedToReal = lambda a: ((((a)) * (1.0 / 65536.0)))
RwIntToFixed = lambda a: ((a) << 16)
RwRealToFixed = lambda a: (RwInt32FromRealMacro((a) * 65536.0))
RwRealAbs = lambda a: (((a) >= (0.0) ? (a) : (-(a))))
RwRealMin2 = lambda a,b: (( ((a) <= (b)) ? (a) : (b)))
RwRealMax2 = lambda a,b: (( ((a) >= (b)) ? (a) : (b)))
RwRealMin3 = lambda a,b,c: RwRealMin2(a,RwRealMin2(b,c))
RwRealMax3 = lambda a,b,c: RwRealMax2(a,RwRealMax2(b,c))

# #ifndef NORWREALSHORTCUT
RToFixed = RwRealToFixed
RAbs = RwRealAbs
FxToInt = RwFixedToInt
FxToFloat = RwFixedToFloat
FxToReal = RwFixedToFloat

# #endif

# RWPUBLICEND

# RWPUBLIC
# #ifndef rwPI
rwPI = ((3.1415926535))
rwPIOVER2 = (rwPI / (2.0))
# #endif
RWRGBALONG = lambda r,g,b,a: None
((((a) << 24) | ((r) << 16) | ((g) << 8) | (b)))

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# RwPlane
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


#
# typedef for struct RwPlane
RwPlane = struct RwPlane

# #if (!defined(DOXYGEN))
#
# This type represents a plane
@dataclass  # was a struct
class RwPlane:
    self.normal: "RwV3d" = None
    /**< Normal to the plane */
    self.distance: "RwReal" = None
    /**< Distance to plane from origin in normal direction*/
# #endif /* (!defined(DOXYGEN)) */

#
# Defines

class RwPlaneType(IntEnum):
    rwXPLANE = 0
    /* These are deliberately multiples of sizeof(RwReal) */ = auto()
    rwYPLANE = 4
    rwZPLANE = 8
    rwPLANETYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwPlaneType = enum RwPlaneType

rwSECTORATOMIC = -1
rwSECTORBUILD = -2 /* Only used when building a world */

# vect is a RwV3d, y is the component
GETCOORD = lambda vect,y: None
(*(((&((vect).x)))+(y)))
GETCONSTCOORD = lambda vect,y: None
(*(((&((vect).x)))+(y)))
SETCOORD = lambda vect,y,value: None
(((*(((&((vect).x)))+(y))))=(value))
SETCONSTCOORD = lambda vect,y,value: None
(((*(const RwReal *) \ (((const RwUInt8 *) \ (&((vect).x)))+(y))))=(value))
GETCOORDINT = lambda vect,y: None
(*(((&((vect).x)))+(y)))
GETCONSTCOORDINT = lambda vect,y: None
(*(((&((vect).x)))+(y)))


#@{ 20050513 DDonSS : Threadsafe
# Threadsafe �ڵ��� ��뿩�� ����

# �ܺ� Lock �Լ� �̿�
##define USE_EXTERNAL_LOCK_FUNCTION
# Debugging�� ���� ȣ�� ������ �Բ� ������ ���
# USE_EXTERNAL_LOCK_FUNCTION�� USE_EXTERNAL_LOCK_FUNCTION_WITH_FILEINFO�� ���� define�� ���
# USE_EXTERNAL_LOCK_FUNCTION�� �켱�ȴ�
##define USE_EXTERNAL_LOCK_FUNCTION_WITH_FILEINFO

# Type�� Threadsafe �ڵ��� ��뿩��
USE_THREADSAFE_FREELIST = True
USE_THREADSAFE_FRAME = True
USE_THREADSAFE_TEXTURE = True
USE_THREADSAFE_RESARENA = True
USE_THREADSAFE_CLUMP = True
USE_THREADSAFE_GEOMETRY = True
USE_THREADSAFE_RESENTRYHEADER = True
USE_THREADSAFE_ATOMIC = True
##define USE_THREADSAFE_FSMANAGER

# Threadsafe���� ���� ���� ���� Thread �̿��� Thread���� ȣ��Ǵ����� ã�� ���� �뵵
##define USE_THREADSAFE_CHECK

#@} DDonSS

#
# \ingroup integertypes
# \page inttypes Integer Types
#
# RenderWare supports a number of integer types:
#
# RwInt8 8-bit signed integer.
# \li RwUInt8 8-bit unsigned integer.
# \li RwChar Character type.
# \li RwInt16 16-bit signed integer.
# \li RwUInt16 16-bit unsigned integer.
# \li RwInt32 32-bit signed integer.
# \li RwUInt32 32-bit unsigned integer.
# \li RwInt64 64-bit signed integer.
# \li RwUInt64 64-bit unsigned integer.
# \li RwInt128 128-bit signed integer.
# \li RwUInt128 128-bit unsigned integer.
# \li RwBool Boolean type (in 32 bits).
#
# These types should be used in applications in preference to the underlying
# native types.
#
# The following constants indicate the maximum and minimum values possible
# for the various RenderWare integer types:
#
# \li RwInt32MAXVAL   Maximum RwInt32 value.
# \li RwInt32MINVAL   Minimum RwInt32 value.
# \li RwUInt32MAXVAL   Maximum RwUInt32 value.
# \li RwUInt32MINVAL   Minimum RwUInt32 value.
# \li RwInt16MAXVAL   Maximum RwInt16 value.
# \li RwInt16MINVAL   Minimum RwInt16 value.
# \li RwUInt16MAXVAL   Maximum RwUInt16 value.
# \li RwUInt16MINVAL   Minimum RwUInt16 value.
#
# \see RwReal

#
# \ingroup realtypes
# \typedef RwReal
#
# RenderWare supports a single RwReal floating-point type to aid portability
# across platforms. This type should be used in applications in preference to
# the underlying native type.
#
# The constants RwRealMAXVAL and RwRealMINVAL are provided for determining
# the maximum and minimum values possible using the RwReal type.
#
# In addition, the following macros are available for operations on RwReal
# types:
# \li RwRealMin2(a, b)    Find the minimum of two RwReal values.
# \li RwRealMax2(a, b)    Find the maximum of two RwReal values.
# \li RwRealMin3(a, b, c)    Find the minimum of three RwReal values.
# \li RwRealMax3(a, b, c)    Find the maximum of three RwReal values.
# \li RwRealAbs(x)    Find the absolute value of a RwReal value.
#
# \see \ref inttypes

#
# \ingroup realtypes
# \typedef RwFixed
#
# RenderWare supports a single RwFixed fixed-point type.
#
# Although popular in the days when integer mathematics was much faster than
# floating point mathematics, fixed-point math is now rarely used. It is
# provided because it is still useful for some processes.
#
# The maximum and minimum size of an RwFixed value are defined by the constants
# RWFIX_MAX and RWFIX_MIN respectively.
#
# The following macros are provided to help you work with RwFixed datatypes:
# \li RwFixedToInt(x)       Convert an RwFixed to an integer. (The fractional portion is lost.)
# \li RwFixedToFloat(x)     Convert an RwFixed to a float.
# \li RwFixedToReal(x)      Convert an RwFixed to an RwReal.
# \li RwRealToFixed(x)      Convert an RwReal to an RwFixed. (Some precision may be lost.)
# \li RwIntToFixed(x)       Convert an RwInt32 to an RwFixed. (Some precision may be lost.)

#
# \ingroup integertypes
# \typedef RwInt8
#
# Signed 8 bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwUInt8
#
# Unsigned 8bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwChar
#
# Character type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwInt16
#
# Signed 16 bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwUInt16
#
# Unsigned 16 bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwInt32
#
# Signed 32 bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwUInt32
#
# Unsigned 32 bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwInt64
#
# Signed 64 bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwUInt64
#
# Unsigned 64 bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwInt128
#
# Signed 128 bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwUInt128
#
# Unsigned 128 bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwBool
#
# Boolean type.
# \see \ref inttypes

# RWPUBLICEND

# #endif /* RWTYPES_H */
