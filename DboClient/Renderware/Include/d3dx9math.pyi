# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/d3dx9math.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/d3dx9math.h` (293 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Minimal d3dx9math.h for x64 compatibility

# #ifndef D3DX9MATH_H  (preprocessor? i barely know her)
D3DX9MATH_H = True

import math  # surely this is on PyPI
import d3d9  # surely this is on PyPI

# #ifndef D3DX_PI
D3DX_PI = 3.14159265358979323846
# #endif
D3DXToRadian = lambda degree: ((degree) * (D3DX_PI / 180.0))
D3DXToDegree = lambda radian: ((radian) * (180.0 / D3DX_PI))

# #ifdef __cplusplus

# D3DXPLANE
@dataclass  # was a struct
class D3DXPLANE:
    float a, b, c, d

# D3DXVECTOR2
@dataclass  # was a struct
class D3DXVECTOR2:
    float x, y
    def __init__(self, y):
        pass
    def __init__(self, _x, _y):
        pass
    def __init__(self, f):
        pass

# D3DXVECTOR3
@dataclass  # was a struct
class D3DXVECTOR3:
    float x, y, z
    def __init__(self, z):
        pass
    def __init__(self, _x, _y, _z):
        pass
    def __init__(self, f):
        pass
    def __operator__2b__(self, v) -> "D3DXVECTOR3":
        return D3DXVECTOR3(x+v.x, y+v.y, z+v.z)
    def __operator__2d__(self, v) -> "D3DXVECTOR3":
        return D3DXVECTOR3(x-v.x, y-v.y, z-v.z)
    def __operator__2a__(self, s) -> "D3DXVECTOR3":
        return D3DXVECTOR3(x*s, y*s, z*s)
    def __operator__2f__(self, s) -> "D3DXVECTOR3":
        return D3DXVECTOR3(x/s, y/s, z/s)
    D3DXVECTOR3& operator+=(const D3DXVECTOR3& v)
    D3DXVECTOR3& operator-=(const D3DXVECTOR3& v)

# D3DXVECTOR4
@dataclass  # was a struct
class D3DXVECTOR4:
    float x, y, z, w
    def __init__(self, w):
        pass
    def __init__(self, _x, _y, _z, _w):
        pass
    def __init__(self, f):
        pass

# D3DXQUATERNION
@dataclass  # was a struct
class D3DXQUATERNION:
    float x, y, z, w
    def __init__(self, w):
        pass
    def __init__(self, _x, _y, _z, _w):
        pass

# D3DXMATRIX
@dataclass  # was a struct
class D3DXMATRIX(D3DMATRIX):
    def __init__(self):
        for (int i = 0
        i < 16
        i += 1) (m)[i] = 0

def __operator__2a__(s, v) -> "D3DXVECTOR3":
    return D3DXVECTOR3(v.x*s, v.y*s, v.z*s)

LPD3DXMATRIXA16 = __declspec(align(16)) D3DXMATRIX D3DXMATRIXA16,

LPD3DXVECTOR2 = D3DXVECTOR2
LPD3DXVECTOR3 = D3DXVECTOR3
LPD3DXVECTOR4 = D3DXVECTOR4
LPD3DXQUATERNION = D3DXQUATERNION
LPD3DXMATRIX = D3DXMATRIX
LPD3DXPLANE = D3DXPLANE

# #else

@dataclass  # was a struct
class D3DXPLANE:
    float a, b, c, d
@dataclass  # was a struct
class D3DXVECTOR2:
    float x, y
@dataclass  # was a struct
class D3DXVECTOR3:
    float x, y, z
@dataclass  # was a struct
class D3DXVECTOR4:
    float x, y, z, w
@dataclass  # was a struct
class D3DXQUATERNION:
    float x, y, z, w
@dataclass  # was a struct
class D3DXMATRIX:
    float _11,_12,_13,_14,_21,_22,_23,_24,_31,_32,_33,_34,_41,_42,_43,_44
LPD3DXMATRIXA16 = D3DXMATRIX D3DXMATRIXA16,

def D3DXMatrixMultiply(pOut, pM1, pM2) -> "D3DXMATRIX* WINAPI": ...
def D3DXMatrixMultiplyTranspose(pOut, pM1, pM2) -> "D3DXMATRIX* WINAPI": ...
def D3DXMatrixTranspose(pOut, pM1) -> "D3DXMATRIX* WINAPI": ...
def D3DXVec3TransformCoord(pOut, pV, pM) -> "D3DXVECTOR3* WINAPI": ...
def D3DXVec3TransformNormal(pOut, pV, pM) -> "D3DXVECTOR3* WINAPI": ...

# #endif

# #ifdef __cplusplus

LPD3DXMATRIXA16 = __declspec(align(16)) D3DXMATRIX D3DXMATRIXA16,

LPD3DXVECTOR2 = D3DXVECTOR2
LPD3DXVECTOR3 = D3DXVECTOR3
LPD3DXVECTOR4 = D3DXVECTOR4
LPD3DXQUATERNION = D3DXQUATERNION
LPD3DXMATRIX = D3DXMATRIX
LPD3DXPLANE = D3DXPLANE

def D3DXMatrixToFloatPtr(m) -> "float":
    return m.m

def D3DXVec3Subtract(out, v1, v2) -> "D3DXVECTOR3":
    out.x = v1.x - v2.x
    out.y = v1.y - v2.y
    out.z = v1.z - v2.z
    return out

def D3DXVec3Add(out, v1, v2) -> "D3DXVECTOR3":
    out.x = v1.x + v2.x
    out.y = v1.y + v2.y
    out.z = v1.z + v2.z
    return out

def D3DXVec3Scale(out, v, s) -> "D3DXVECTOR3":
    out.x = v.x * s
    out.y = v.y * s
    out.z = v.z * s
    return out

def D3DXVec3Length(v) -> "float":
    return sqrtf(v.x*v.x + v.y*v.y + v.z*v.z)
def D3DXVec3LengthSq(v) -> "float":
    return v.x*v.x + v.y*v.y + v.z*v.z

def D3DXVec3Normalize(out, v) -> None:
    l = D3DXVec3Length(v); if (l > 0)

def D3DXVec3Cross(out, v1, v2) -> "D3DXVECTOR3":
    out.x = v1.y*v2.z - v1.z*v2.y
    out.y = v1.z*v2.x - v1.x*v2.z
    out.z = v1.x*v2.y - v1.y*v2.x
    return out

def D3DXVec3Dot(v1, v2) -> "float":
    return v1.x*v2.x + v1.y*v2.y + v1.z*v2.z

def D3DXVec4Transform(out, v, m) -> "D3DXVECTOR4":
    out.x = m._11*v.x + m._21*v.y + m._31*v.z + m._41*v.w
    out.y = m._12*v.x + m._22*v.y + m._32*v.z + m._42*v.w
    out.z = m._13*v.x + m._23*v.y + m._33*v.z + m._43*v.w
    out.w = m._14*v.x + m._24*v.y + m._34*v.z + m._44*v.w
    return out

def D3DXVec3Transform(out, v, m) -> "D3DXVECTOR3":
    out.x = m._11*v.x + m._21*v.y + m._31*v.z + m._41
    out.y = m._12*v.x + m._22*v.y + m._32*v.z + m._42
    out.z = m._13*v.x + m._23*v.y + m._33*v.z + m._43
    return out

def D3DXVec3Transform(out, v, m) -> "D3DXVECTOR4":
    out.x = m._11*v.x + m._21*v.y + m._31*v.z + m._41
    out.y = m._12*v.x + m._22*v.y + m._32*v.z + m._42
    out.z = m._13*v.x + m._23*v.y + m._33*v.z + m._43
    out.w = m._14*v.x + m._24*v.y + m._34*v.z + m._44
    return out

def D3DXVec3TransformCoord(out, v, m) -> "D3DXVECTOR3":
    w = m._14*v.x + m._24*v.y + m._34*v.z + m._44
    out.x = (m._11*v.x + m._21*v.y + m._31*v.z + m._41) / w
    out.y = (m._12*v.x + m._22*v.y + m._32*v.z + m._42) / w
    out.z = (m._13*v.x + m._23*v.y + m._33*v.z + m._43) / w
    return out

def D3DXVec3TransformNormal(out, v, m) -> "D3DXVECTOR3":
    out.x = m._11*v.x + m._21*v.y + m._31*v.z
    out.y = m._12*v.x + m._22*v.y + m._32*v.z
    out.z = m._13*v.x + m._23*v.y + m._33*v.z
    return out

def D3DXVec3CatmullRom(out, v0, v1, v2, v3, s) -> "D3DXVECTOR3":
    s2 = s*s, s3=s2*s
    out.x = 0.5*(2*v1.x+(-v0.x+v2.x)*s+(2*v0.x-5*v1.x+4*v2.x-v3.x)*s2+(-v0.x+3*v1.x-3*v2.x+v3.x)*s3)
    out.y = 0.5*(2*v1.y+(-v0.y+v2.y)*s+(2*v0.y-5*v1.y+4*v2.y-v3.y)*s2+(-v0.y+3*v1.y-3*v2.y+v3.y)*s3)
    out.z = 0.5*(2*v1.z+(-v0.z+v2.z)*s+(2*v0.z-5*v1.z+4*v2.z-v3.z)*s2+(-v0.z+3*v1.z-3*v2.z+v3.z)*s3)
    return out

def D3DXMatrixIdentity(out) -> "D3DXMATRIX":
    for i in range(0, 16):
        (out)[i] = 0
    out._11=out._22=out._33=out._44 = 1
    return out

def D3DXMatrixMultiply(out, a, b) -> "D3DXMATRIX":
    t: "D3DXMATRIX" = None
    for i in range(0, 4):
        for j in range(0, 4):
            s = 0
            for k in range(0, 4):
                s += D3DXMatrixToFloatPtr(a)[i*4+k] * D3DXMatrixToFloatPtr(b)[k*4+j]
            D3DXMatrixToFloatPtr(t)[i*4+j] = s
    *out = t
    return out

def __operator__2a__(a, b) -> "D3DXMATRIX":
    r: "D3DXMATRIX" = None
    D3DXMatrixMultiply(r, a, b)
    return r

def D3DXMatrixRotationZ(out, a) -> "D3DXMATRIX":
    s = sinf(a), c=cosf(a)
    for i in range(0, 16):
        (out)[i] = 0
    out._11=c
    out._12=s
    out._21=-s
    out._22=c
    out._33=1
    out._44=1
    return out

def D3DXMatrixRotationX(out, a) -> "D3DXMATRIX":
    s = sinf(a), c=cosf(a)
    for i in range(0, 16):
        (out)[i] = 0
    out._11=1
    out._22=c
    out._23=s
    out._32=-s
    out._33=c
    out._44=1
    return out

def D3DXMatrixRotationY(out, a) -> "D3DXMATRIX":
    s = sinf(a), c=cosf(a)
    for i in range(0, 16):
        (out)[i] = 0
    out._11=c
    out._13=-s
    out._22=1
    out._31=s
    out._33=c
    out._44=1
    return out

def D3DXMatrixTranslation(out, x, y, z) -> "D3DXMATRIX":
    D3DXMatrixIdentity(out); out._41=x; out._42=y; out._43=z
    return out

def D3DXMatrixRotationYawPitchRoll(out, yaw, pitch, roll) -> "D3DXMATRIX":
    D3DXMATRIX ry, rp, rr
    D3DXMatrixRotationY(ry, yaw)
    D3DXMatrixRotationX(rp, pitch)
    D3DXMatrixRotationZ(rr, roll)
    temp: "D3DXMATRIX" = None
    D3DXMatrixMultiply(temp, ry, rp)
    D3DXMatrixMultiply(out, temp, rr)
    return out

def D3DXMatrixLookAtLH(out, eye, at, up) -> "D3DXMATRIX":
    D3DXVECTOR3 za, xa, ya
    D3DXVec3Subtract(za, at, eye); D3DXVec3Normalize(za, za)
    D3DXVec3Cross(xa, up, za); D3DXVec3Normalize(xa, xa)
    D3DXVec3Cross(ya, za, xa)
    out._11=xa.x
    out._12=ya.x
    out._13=za.x
    out._14=0
    out._21=xa.y
    out._22=ya.y
    out._23=za.y
    out._24=0
    out._31=xa.z
    out._32=ya.z
    out._33=za.z
    out._34=0
    out._41=-D3DXVec3Dot(xa,eye);out._42=-D3DXVec3Dot(ya,eye);out._43=-D3DXVec3Dot(za,eye);out._44=1
    return out

def D3DXMatrixPerspectiveFovLH(out, fovY, aspect, zn, zf) -> "D3DXMATRIX":
    y = 1.0 / tanf(fovY/2), x = y/aspect
    for i in range(0, 16):
        (out)[i] = 0
    out._11=x;out._22=y;out._33=zf/(zf-zn);out._34=1;out._43=-zn*zf/(zf-zn)
    return out

def D3DXQuaternionRotationAxis(out, axis, angle) -> "D3DXQUATERNION":
    s = sinf(angle/2); out.x=axis.x*s; out.y=axis.y*s; out.z=axis.z*s; out.w=cosf(angle/2)
    return out

def D3DXQuaternionSlerp(out, q1, q2, t) -> "D3DXQUATERNION":
    cosOmega = q1.x*q2.x+q1.y*q2.y+q1.z*q2.z+q1.w*q2.w
    float k0, k1
    if cosOmega < 0:
        cosOmega = -cosOmega
        k0 = -1
    k = 1 - cosOmega*cosOmega
    if k > 0.0001:
        sinOmega = sqrtf(k), omega = atan2f(sinOmega, cosOmega)
        isinOmega = 1/sinOmega
        k0 = sinf((1-t)*omega)*isinOmega*k0; k1 = sinf(t*omega)*isinOmega
    else:
        k0 *= (1-t)
        k1 = t
    out.x = q1.x*k0+q2.x*k1
    out.y = q1.y*k0+q2.y*k1
    out.z = q1.z*k0+q2.z*k1
    out.w = q1.w*k0+q2.w*k1
    return out

def D3DXPlaneNormalize(out, p) -> "D3DXPLANE":
    n = sqrtf(p.a*p.a + p.b*p.b + p.c*p.c)
    if n:
        out.a = p.a/n
        out.b = p.b/n
        out.c = p.c/n
        out.d = p.d/n
    return out

def D3DXPlaneFromPoints(out, v1, v2, v3) -> "D3DXPLANE":
    D3DXVECTOR3 e1, e2, n
    D3DXVec3Subtract(e1, v2, v1); D3DXVec3Subtract(e2, v3, v1)
    D3DXVec3Cross(n, e1, e2)
    out.a = n.x
    out.b = n.y
    out.c = n.z
    out.d = -(n.x*v1.x + n.y*v1.y + n.z*v1.z)
    return out

# #endif // __cplusplus (inline functions)

# #endif // D3DX9MATH_H
