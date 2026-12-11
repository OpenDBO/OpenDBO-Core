# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/plcore/bamath.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/plcore/bamath.h` (543 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : rwmath.h                                                      *
# *
# Purpose : Abstraction API for math functions                            *
# *

# #ifndef RWMATH_H  (preprocessor? i barely know her)
RWMATH_H = True

#
# Includes

# RWPUBLIC

#
# Defines

# #if (!defined(RwInt32FromRealMacro))
RwInt32FromRealMacro = lambda x: None
((x))
# #endif /* (!defined(RwInt32FromRealMacro)) */

# #if (!defined(RwFastRealToUInt32))
RwFastRealToUInt32 = lambda _x: None
(RwInt32FromRealMacro(((_x))))
# #endif /* (!defined(RwFastRealToUInt32)) */

#
# Ensure inclusion of prototypes for single precison maths functions
# e.g. from
# /usr/local/sce/ee/gcc/ee/include/math.h
# /Program Files/Intel/Compiler4.0/include/mathf.h

# #if (defined(__ICL))

# #if (defined(RWVERBOSE))

#
# See
# http://www.eskimo.com/~scs/C-faq/q11.17.html

_STRINGIFY = lambda X: #X
_STRINGIFY_EXP = lambda X: _STRINGIFY(X)

# #pragma message ("Intel Compiler Version " _STRINGIFY_EXP(__ICL) ":" __FILE__ "(" _STRINGIFY_EXP(__LINE__) ")\n")
# #pragma comment ( user, "comment:" "Intel Compiler Version " _STRINGIFY_EXP(__ICL) ":" __FILE__ "(" _STRINGIFY_EXP(__LINE__) ")\n")

# #endif /* (defined(RWVERBOSE)) */

# #if (400 <= __ICL)
# #if (defined(__cplusplus))
_INC_MATH = True
# #endif /* (defined(__cplusplus)) */
import mathf  # surely this is on PyPI
# #else /* (400 < __ICL) */
# #undef RW_USE_SPF
# #endif /* (400 < __ICL) */

# #endif /* (defined(__ICL)) */

import math  # surely this is on PyPI

_RW_C1 = ( (float) 4.1666667908e-02 )
_RW_C2 = ( (float)-1.3888889225e-03 )
_RW_C3 = ( (float) 2.4801587642e-05 )
_RW_C4 = ( (float)-2.7557314297e-07 )
_RW_C5 = ( (float) 2.0875723372e-09 )
_RW_C6 = ( (float)-1.1359647598e-11 )
_RW_S1 = ( (float)-1.6666667163e-01 )
_RW_S2 = ( (float) 8.3333337680e-03 )
_RW_S3 = ( (float)-1.9841270114e-04 )
_RW_S4 = ( (float) 2.7557314297e-06 )
_RW_S5 = ( (float)-2.5050759689e-08 )
_RW_S6 = ( (float) 1.5896910177e-10 )
_RW_one = ( (float) 1.0000000000e+00 )
_RW_pS0 = ( (float) 1.6666667163e-01 )
_RW_pS1 = ( (float)-3.2556581497e-01 )
_RW_pS2 = ( (float) 2.0121252537e-01 )
_RW_pS3 = ( (float)-4.0055535734e-02 )
_RW_pS4 = ( (float) 7.9153501429e-04 )
_RW_pS5 = ( (float) 3.4793309169e-05 )
_RW_pi = ( (float) 3.1415925026e+00 )
_RW_pi_tol = ( (float) 0.0312500000e+00 )
_RW_pio2_hi = ( (float) 1.5707962513e+00 )
_RW_pio2_lo = ( (float) 7.5497894159e-08 )
_RW_qS1 = ( (float)-2.4033949375e+00 )
_RW_qS2 = ( (float) 2.0209457874e+00 )
_RW_qS3 = ( (float)-6.8828397989e-01 )
_RW_qS4 = ( (float) 7.7038154006e-02 )

RwCosMinusPiToPiMacro = lambda result, x: None
MACRO_START \
{ \
z = x * x
\
r = ( z * (_RW_C1 + \ z * (_RW_C2 + \ z * (_RW_C3 + \ z * (_RW_C4 + \ z * (_RW_C5 + \ z * _RW_C6)))))); \
result = (_RW_one - ((float) 0.5 * z - (z * r ))); \
\
MACRO_STOP

RwSinMinusPiToPiMacro = lambda result, x: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    \
{ \
z = x * x
\
v = z * x
\
r = ( _RW_S2 + \ z * (_RW_S3 + \ z * (_RW_S4 + \ z * (_RW_S5 + \ z * _RW_S6))) ); \
result = x + v * (_RW_S1 + z * r); \
\
while 0:

    _rwIEEEFloatShapeType = union _rwIEEEFloatShapeType

# #if (!defined(DOXYGEN))
class _rwIEEEFloatShapeType:
    self.value: "float" = None
    self.word: "int" = None
# #endif /* (!defined(DOXYGEN)) */

_RW_GET_FLOAT_WORD = lambda i,d: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    { \
gf_u: "_rwIEEEFloatShapeType" = None
\
gf_u.value = (d); \
(i) = gf_u.word; \
while 0:

    # Set a float from a 32 bit int.

    _RW_SET_FLOAT_WORD = lambda d,i: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { \
sf_u: "_rwIEEEFloatShapeType" = None
\
sf_u.word = (i); \
(d) = sf_u.value; \
while 0:

    RwIEEEACosfMacro = lambda result, x: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        \
{ \
float z, p, q, r, w, s, c, df
\
int hx, ix
\
\
_RW_GET_FLOAT_WORD(hx, x); \
ix = hx & 0x7fffffff
\
if ix >= 0x3f800000:
    \
{ /* |x|>=1 */ \
if hx > 0:
    \
{ \
# acos(1) = 0
\
result = (0.0); \
\
else:
    \
{ \
# acos(-1)= _RW_pi
\
result = (_RW_pi + (float) 2.0 * _RW_pio2_lo); \
\
\
\
elif ix < 0x3f000000:
    \
{ /* |x| < 0.5 */ \
if ix <= 0x23000000:
    \
{ \
# if |x|<2**-57
\
result = (_RW_pio2_hi + _RW_pio2_lo); \
\
else:
    \
{ \
z = x * x
\
p = z * (_RW_pS0 + \ z * (_RW_pS1 + \ z * (_RW_pS2 + \ z * (_RW_pS3 + \ z * (_RW_pS4 + z * _RW_pS5))))); \
q = _RW_one + z * (_RW_qS1 + \ z * (_RW_qS2 + \ z * (_RW_qS3 + z * _RW_qS4))); \
r = p / q
\
result = (_RW_pio2_hi - (x - (_RW_pio2_lo - x * r))); \
\
\
\
elif hx < 0:
    \
{ /* x < -0.5 */ \
z = (_RW_one + x) * (float) 0.5; \
p = z * (_RW_pS0 + \ z * (_RW_pS1 + \ z * (_RW_pS2 + \ z * (_RW_pS3 + \ z * (_RW_pS4 + z * _RW_pS5))))); \
q = _RW_one + z * (_RW_qS1 + \ z * (_RW_qS2 + z * (_RW_qS3 + z * _RW_qS4))); \
rwSqrtMacro(s, z); \
r = p / q
\
w = r * s - _RW_pio2_lo
\
result = (_RW_pi - (float) 2.0 * (s + w)); \
\
else:
    \
{ /* x > 0.5 */ \
idf: "int" = None
\
\
z = (_RW_one - x) * (float) 0.5; \
rwSqrtMacro(s, z); \
df = s
\
_RW_GET_FLOAT_WORD(idf, df); \
_RW_SET_FLOAT_WORD(df, idf & 0xfffff000); \
c = (z - df * df) / (s + df); \
p = z * (_RW_pS0 + \ z * (_RW_pS1 + \ z * (_RW_pS2 + \ z * (_RW_pS3 + \ z * (_RW_pS4 + z * _RW_pS5))))); \
q = _RW_one + z * (_RW_qS1 + \ z * (_RW_qS2 + z * (_RW_qS3 + z * _RW_qS4))); \
r = p / q
\
w = r * s + c
\
result = ((float) 2.0 * (df + w)); \
\
\
while 0:

    # #if (defined(PSP_OSTYPES_H))
    #
    # PSP versions of these SPF macros are defined
    # in the PSP version of ostypes.h (above)...
    RwACos = lambda _x: _rwPspACos(_x)
    RwACosh = lambda _x: _rwPspACosh(_x)
    RwASin = lambda _x: _rwPspASin(_x)
    RwASinh = lambda _x: _rwPspASinh(_x)
    RwATan2 = lambda _x, _y: _rwPspATan2(_x, _y)
    RwATan = lambda _x: _rwPspATan(_x)
    RwATanh = lambda _x: _rwPspATanh(_x)
    RwCabs = lambda : _rwPspCabs()
    RwCbrt = lambda _x: _rwPspCbrt(_x)
    RwCeil = lambda _x: _rwPspCeil(_x)
    RwCopysign = lambda _x, _y: _rwPspCopysign(_x, _y)
    RwCos = lambda _x: _rwPspCos(_x)
    RwCosh = lambda _x: _rwPspCosh(_x)
    RwDrem = lambda _x, _y: _rwPspDrem(_x, _y)
    RwErfc = lambda _x: _rwPspErfc(_x)
    RwErf = lambda _x: _rwPspErf(_x)
    RwExp = lambda _x: _rwPspExp(_x)
    RwExpm1 = lambda _x: _rwPspExpm1(_x)
    RwFinite = lambda _x: _rwPspFinite(_x)
    RwIlogb = lambda _x: _rwPspIlogb(_x)
    RwIsinf = lambda _x: _rwPspIsinf(_x)
    RwIsnan = lambda _x: _rwPspIsnan(_x)
    RwFabs = lambda _x: _rwPspFabs(_x)
    RwFloor = lambda _x: _rwPspFloor(_x)
    RwFmod = lambda _x, _y: _rwPspFmod(_x, _y)
    RwFrexp = lambda _x, _iptr: _rwPspFrexp(_x, _iptr)
    RwGamma = lambda _x: _rwPspGamma(_x)
    RwGammaf_ = lambda _x, _iptr: _rwPspGammaf_(_x, _iptr)
    RwHypot = lambda _x, _y: _rwPspHypot(_x, _y)
    RwInfinity = lambda : _rwPspInfinity()
    RwJ0 = lambda _x: _rwPspJ0(_x)
    RwJ1 = lambda _x: _rwPspJ1(_x)
    RwJn = lambda _i, _x: _rwPspJn(_i, _x)
    RwLdexp = lambda _x, _i: _rwPspLdexp(_x, _i)
    RwLgamma = lambda _x: _rwPspLgamma(_x)
    RwLgammaf_ = lambda _x, _iptr: _rwPspLgammaf_(_x, _iptr)
    RwLog10 = lambda _x: _rwPspLog10(_x)
    RwLog1p = lambda _x: _rwPspLog1p(_x)
    RwLog = lambda _x: _rwPspLog(_x)
    RwModf = lambda _x, _y: _rwPspModf(_x, _y)
    RwNan = lambda : _rwPspNan()
    RwNextafter = lambda _x, _y: _rwPspNextafter(_x, _y)
    RwPow = lambda _x, _y: _rwPspPow(_x, _y)
    RwRemainder = lambda _x, _y: _rwPspRemainder(_x, _y)
    RwRint = lambda _x: _rwPspRint(_x)
    RwScalbn = lambda _x, _i: _rwPspScalbn(_x, _i)
    RwSin = lambda _x: _rwPspSin(_x)
    RwSinh = lambda _x: _rwPspSinh(_x)
    RwTan = lambda _x: _rwPspTan(_x)
    RwTanh = lambda _x: _rwPspTanh(_x)
    RwY0 = lambda _x: _rwPspY0(_x)
    RwY1 = lambda _x: _rwPspY1(_x)
    RwYn = lambda _i, _x: _rwPspYn(_i, _x)

    rwSqrt = lambda _result, _x: rwSqrtMacro(_result, _x)

    # #else /* (defined(PSP_OSTYPES_H)) */

    # #if (defined(RW_USE_SPF))

    RwACos = lambda _x: acosf(_x)
    RwACosh = lambda _x: acoshf(_x)
    RwASin = lambda _x: asinf(_x)
    RwASinh = lambda _x: asinhf(_x)

    # #if (!defined(__ICL))
    #
    # No SPF version in
    # Program Files/Intel/compilerXXX/include/mathf.h
    # of atan2()
    RwATan2 = lambda _x, _y: atan2f(_x, _y)
    # #endif /* (!defined(__ICL)) */

    RwATan = lambda _x: atanf(_x)
    RwATanh = lambda _x: atanhf(_x)
    RwCabs = lambda : cabsf()
    RwCbrt = lambda _x: cbrtf(_x)
    RwCeil = lambda _x: ceilf(_x)
    RwCopysign = lambda _x, _y: copysignf(_x, _y)
    RwCos = lambda _x: cosf(_x)
    RwCosh = lambda _x: coshf(_x)
    RwDrem = lambda _x, _y: dremf(_x, _y)
    RwErfc = lambda _x: erfcf(_x)
    RwErf = lambda _x: erff(_x)
    RwExp = lambda _x: expf(_x)
    RwExpm1 = lambda _x: expm1f(_x)
    RwFinite = lambda _x: finitef(_x)
    RwIlogb = lambda _x: ilogbf(_x)
    RwIsinf = lambda _x: isinff(_x)
    RwIsnan = lambda _x: isnanf(_x)
    RwFabs = lambda _x: fabsf(_x)
    RwFloor = lambda _x: floorf(_x)
    RwFmod = lambda _x, _y: fmodf(_x, _y)
    RwFrexp = lambda _x, _iptr: frexpf(_x, _iptr)
    RwGamma = lambda _x: gammaf(_x)
    RwGammaf_ = lambda _x, _iptr: gammaf_r(_x, _iptr)
    RwHypot = lambda _x, _y: hypotf(_x, _y)
    RwInfinity = lambda : infinityf()
    RwJ0 = lambda _x: j0f(_x)
    RwJ1 = lambda _x: j1f(_x)
    RwJn = lambda _i, _x: jnf(_i, _x)
    RwLdexp = lambda _x, _i: ldexpf(_x, _i)
    RwLgamma = lambda _x: lgammaf(_x)
    RwLgammaf_ = lambda _x, _iptr: lgammaf_r(_x, _iptr)
    RwLog10 = lambda _x: log10f(_x)
    RwLog1p = lambda _x: log1pf(_x)
    RwLog = lambda _x: logf(_x)
    RwModf = lambda _x, _y: modff(_x, _y)
    RwNan = lambda : nanf()
    RwNextafter = lambda _x, _y: nextafterf(_x, _y)
    RwPow = lambda _x, _y: powf(_x, _y)
    RwRemainder = lambda _x, _y: remainderf(_x, _y)
    RwRint = lambda _x: rintf(_x)
    RwScalbn = lambda _x, _i: scalbnf(_x, _i)
    RwSin = lambda _x: sinf(_x)
    RwSinh = lambda _x: sinhf(_x)
    # rwSqrtMacro/rwInvSqrtMacro are overloaded in drvmodel.h
    # (if they are at all) and wrapped as func/macro below
    RwTan = lambda _x: tanf(_x)
    RwTanh = lambda _x: tanhf(_x)
    RwY0 = lambda _x: y0f(_x)
    RwY1 = lambda _x: y1f(_x)
    RwYn = lambda _i, _x: ynf(_i, _x)

    # #endif /* (defined(RW_USE_SPF)) */

    # #if (!defined(RwACos))
    RwACos = lambda _x: acos(_x)
    # #endif /* (!defined(RwACos)) */
    # #if (!defined(RwACosh))
    RwACosh = lambda _x: acosh(_x)
    # #endif /* (!defined(RwACosh)) */
    # #if (!defined(RwASin))
    RwASin = lambda _x: asin(_x)
    # #endif /* (!defined(RwASin)) */
    # #if (!defined(RwASinh))
    RwASinh = lambda _x: asinh(_x)
    # #endif /* (!defined(RwASinh)) */
    # #if (!defined(RwATan2))
    RwATan2 = lambda _x, _y: atan2(_x, _y)
    # #endif /* (!defined(RwATan2)) */
    # #if (!defined(RwATan))
    RwATan = lambda _x: atan(_x)
    # #endif /* (!defined(RwATan)) */
    # #if (!defined(RwATanh))
    RwATanh = lambda _x: atanh(_x)
    # #endif /* (!defined(RwATanh)) */
    # #if (!defined(RwCabs))
    RwCabs = lambda : cabs()
    # #endif /* (!defined(RwCabs)) */
    # #if (!defined(RwCbrt))
    RwCbrt = lambda _x: cbrt(_x)
    # #endif /* (!defined(RwCbrt)) */
    # #if (!defined(RwCeil))
    RwCeil = lambda _x: ceil(_x)
    # #endif /* (!defined(RwCeil)) */
    # #if (!defined(RwCopysign))
    RwCopysign = lambda _x, _y: copysign(_x, _y)
    # #endif /* (!defined(RwCopysign)) */
    # #if (!defined(RwCos))
    RwCos = lambda _x: cos(_x)
    # #endif /* (!defined(RwCos)) */
    # #if (!defined(RwCosh))
    RwCosh = lambda _x: cosh(_x)
    # #endif /* (!defined(RwCosh)) */
    # #if (!defined(RwDrem))
    RwDrem = lambda _x, _y: drem(_x, _y)
    # #endif /* (!defined(RwDrem)) */
    # #if (!defined(RwErfc))
    RwErfc = lambda _x: erfc(_x)
    # #endif /* (!defined(RwErfc)) */
    # #if (!defined(RwEr))
    RwEr = lambda _x: erf(_x)
    # #endif /* (!defined(RwEr)) */
    # #if (!defined(RwExp))
    RwExp = lambda _x: exp(_x)
    # #endif /* (!defined(RwExp)) */
    # #if (!defined(RwExpm1))
    RwExpm1 = lambda _x: expm1(_x)
    # #endif /* (!defined(RwExpm1)) */
    # #if (!defined(RwFinite))
    RwFinite = lambda _x: finite(_x)
    # #endif /* (!defined(RwFinite)) */
    # #if (!defined(RwIlogb))
    RwIlogb = lambda _x: ilogb(_x)
    # #endif /* (!defined(RwIlogb)) */
    # #if (!defined(RwIsin))
    RwIsin = lambda _x: isinf(_x)
    # #endif /* (!defined(RwIsin)) */
    # #if (!defined(RwIsnan))
    RwIsnan = lambda _x: isnan(_x)
    # #endif /* (!defined(RwIsnan)) */
    # #if (!defined(RwFabs))
    RwFabs = lambda _x: fabs(_x)
    # #endif /* (!defined(RwFabs)) */
    # #if (!defined(RwFloor))
    RwFloor = lambda _x: floor(_x)
    # #endif /* (!defined(RwFloor)) */
    # #if (!defined(RwFmod))
    RwFmod = lambda _x, _y: fmod(_x, _y)
    # #endif /* (!defined(RwFmod)) */
    # #if (!defined(RwFrexp))
    RwFrexp = lambda _x, _iptr: frexp(_x, _iptr)
    # #endif /* (!defined(RwFrexp)) */
    # #if (!defined(RwGamma))
    RwGamma = lambda _x: gamma(_x)
    # #endif /* (!defined(RwGamma)) */
    # #if (!defined(RwGammaf_))
    RwGammaf_ = lambda _x, _iptr: gammaf_r(_x, _iptr)
    # #endif /* (!defined(RwGammaf_)) */
    # #if (!defined(RwHypot))
    RwHypot = lambda _x, _y: hypot(_x, _y)
    # #endif /* (!defined(RwHypot)) */
    # #if (!defined(RwInfinity))
    RwInfinity = lambda : infinity()
    # #endif /* (!defined(RwInfinity)) */
    # #if (!defined(RwJ0))
    RwJ0 = lambda _x: j0(_x)
    # #endif /* (!defined(RwJ0)) */
    # #if (!defined(RwJ1))
    RwJ1 = lambda _x: j1(_x)
    # #endif /* (!defined(RwJ1)) */
    # #if (!defined(RwJn))
    RwJn = lambda _i, _x: jn(_i, _x)
    # #endif /* (!defined(RwJn)) */
    # #if (!defined(RwLdexp))
    RwLdexp = lambda _x, _i: ldexp(_x, _i)
    # #endif /* (!defined(RwLdexp)) */
    # #if (!defined(RwLgamma))
    RwLgamma = lambda _x: lgamma(_x)
    # #endif /* (!defined(RwLgamma)) */
    # #if (!defined(RwLgammaf_))
    RwLgammaf_ = lambda _x, _iptr: lgammaf_r(_x, _iptr)
    # #endif /* (!defined(RwLgammaf_)) */
    # #if (!defined(RwLog10))
    RwLog10 = lambda _x: log10(_x)
    # #endif /* (!defined(RwLog10)) */
    # #if (!defined(RwLog1p))
    RwLog1p = lambda _x: log1p(_x)
    # #endif /* (!defined(RwLog1p)) */
    # #if (!defined(RwLog))
    RwLog = lambda _x: log(_x)
    # #endif /* (!defined(RwLog)) */
    # #if (!defined(RwMod))
    RwMod = lambda _x, _y: mod(_x, _y )
    # #endif /* (!defined(RwMod)) */
    # #if (!defined(RwNan))
    RwNan = lambda : nan()
    # #endif /* (!defined(RwNan)) */
    # #if (!defined(RwNextafter))
    RwNextafter = lambda _x, _y: nextafter(_x, _y)
    # #endif /* (!defined(RwNextafter)) */
    # #if (!defined(RwPow))
    RwPow = lambda _x, _y: pow(_x, _y)
    # #endif /* (!defined(RwPow)) */
    # #if (!defined(RwRemainder))
    RwRemainder = lambda _x, _y: remainder(_x, _y)
    # #endif /* (!defined(RwRemainder)) */
    # #if (!defined(RwRint))
    RwRint = lambda _x: rint(_x)
    # #endif /* (!defined(RwRint)) */
    # #if (!defined(RwScalbn))
    RwScalbn = lambda _x, _i: scalbn(_x, _i)
    # #endif /* (!defined(RwScalbn)) */
    # #if (!defined(RwSin))
    RwSin = lambda _x: sin(_x)
    # #endif /* (!defined(RwSin)) */
    # #if (!defined(RwSinh))
    RwSinh = lambda _x: sinh(_x)
    # #endif /* (!defined(RwSinh)) */
    # #if (!defined(rwSqrt))
    # NOTE: this is overloaded in drvmodel.h for some targets (SKY2 and XBOX atm)
    # [we do in fact do overload w/ sqrtf there, if RW_USE_SPF,
    # for D3D8, OpenGL and SoftRas]
    rwSqrt = lambda _result, _x: rwSqrtMacro(_result, _x)
    # #endif /* (!defined(rwSqrt)) */
    # #if (!defined(rwInvSqrt))
    # NOTE: this is overloaded in drvmodel.h for some targets (SKY2 and XBOX atm)
    # [we do in fact do overload w/ (1 / sqrtf) there, if RW_USE_SPF,
    # for D3D8, OpenGL and SoftRas]
    rwInvSqrt = lambda _recip, _x: rwInvSqrtMacro(_recip, _x)
    # #endif /* (!defined(rwInvSqrt)) */
    # #if (!defined(RwTan))
    RwTan = lambda _x: tan(_x)
    # #endif /* (!defined(RwTan)) */
    # #if (!defined(RwTanh))
    RwTanh = lambda _x: tanh(_x)
    # #endif /* (!defined(RwTanh)) */
    # #if (!defined(RwY0))
    RwY0 = lambda _x: y0(_x)
    # #endif /* (!defined(RwY0)) */
    # #if (!defined(RwY1))
    RwY1 = lambda _x: y1(_x)
    # #endif /* (!defined(RwY1)) */
    # #if (!defined(RwYn))
    RwYn = lambda _i, _x: yn(_i, _x)
    # #endif /* (!defined(RwYn)) */

    # #endif /* (defined(PSP_OSTYPES_H)) */

    # RWPUBLICEND
    # #endif /* RWMATH_H */
