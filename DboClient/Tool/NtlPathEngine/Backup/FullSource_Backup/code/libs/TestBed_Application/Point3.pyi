# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/Point3.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/Point3.h` (191 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.SquareRoot import *  # noqa: F403 (it is fine)

class cPoint3:
    self.m_data = [None] * 3  # was float[3]
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass  # TODO(snake): port the rest of this
    # template <class T>  (duck typing has entered the chat)
    def __init__(self, ptr):
        m_data[0]=ptr[0]
        m_data[1]=ptr[1]
        m_data[2]=ptr[2]
    def __init__(self, x, y, z):
        m_data[0]=x
        m_data[1]=y
        m_data[2]=z

    def x(self) -> "float":
        return m_data[0]
    def y(self) -> "float":
        return m_data[1]
    def z(self) -> "float":
        return m_data[2]

    def x(self) -> "float":
        return m_data[0]
    def y(self) -> "float":
        return m_data[1]
    def z(self) -> "float":
        return m_data[2]

    #    void setX(float value)
    #    {
    #        m_data[0]=value;
    #    }
    #    void setY(float value)
    #    {
    #        m_data[1]=value;
    #    }
    #    void setZ(float value)
    #    {
    #        m_data[2]=value;
    #    }


    def clear(self) -> None:
        m_data[0]=0
        m_data[1]=0
        m_data[2]=0

    # template <class T>  (duck typing has entered the chat)
    self.operator = (const T* ptr)
        m_data[0]=ptr[0]
        m_data[1]=ptr[1]
        m_data[2]=ptr[2]
    def __operator__2d__(self, rhs) -> "cPoint3":
        return cPoint3( m_data[0]-rhs.m_data[0], m_data[1]-rhs.m_data[1], m_data[2]-rhs.m_data[2] )
    def __operator__2b__(self, rhs) -> "cPoint3":
        return cPoint3( m_data[0]+rhs.m_data[0], m_data[1]+rhs.m_data[1], m_data[2]+rhs.m_data[2] )
    def __operator__2a__(self, rhs) -> "cPoint3":
        return cPoint3( m_data[0]*rhs, m_data[1]*rhs, m_data[2]*rhs )
    def __operator__2f__(self, rhs) -> "cPoint3":
        return cPoint3( m_data[0]/rhs, m_data[1]/rhs, m_data[2]/rhs )
    void operator-=(const cPoint3 rhs)
        m_data[0]-=rhs.m_data[0]
        m_data[1]-=rhs.m_data[1]
        m_data[2]-=rhs.m_data[2]
    void operator+=(const cPoint3 rhs)
        m_data[0]+=rhs.m_data[0]
        m_data[1]+=rhs.m_data[1]
        m_data[2]+=rhs.m_data[2]
    void operator*=(float rhs)
        m_data[0]*=rhs
        m_data[1]*=rhs
        m_data[2]*=rhs
    void operator/=(float rhs)
        m_data[0]/=rhs
        m_data[1]/=rhs
        m_data[2]/=rhs
    def lengthSquared(self) -> "float":
        return
        m_data[0]*m_data[0]
        +
        m_data[1]*m_data[1]
        +
        m_data[2]*m_data[2]
    def dotProduct(self, rhs) -> "float":
        return
        m_data[0]*rhs.m_data[0]
        +
        m_data[1]*rhs.m_data[1]
        +
        m_data[2]*rhs.m_data[2]
    def makeNormalTo(self, rhs) -> None:
        distalongrhs = dotProduct(rhs)
        totaldist = rhs.lengthSquared()
        ratio = distalongrhs/totaldist
        m_data[0]-=rhs.m_data[0]*ratio
        m_data[1]-=rhs.m_data[1]*ratio
        m_data[2]-=rhs.m_data[2]*ratio
    def setLength(self, length) -> None:
        ratio = length / SquareRoot(lengthSquared())
        m_data[0]*=ratio
        m_data[1]*=ratio
        m_data[2]*=ratio

    def crossProduct(self, rhs) -> "cPoint3":
        return cPoint3( m_data[1]*rhs.m_data[2] - m_data[2]*rhs.m_data[1], m_data[2]*rhs.m_data[0] - m_data[0]*rhs.m_data[2], m_data[0]*rhs.m_data[1] - m_data[1]*rhs.m_data[0] )
