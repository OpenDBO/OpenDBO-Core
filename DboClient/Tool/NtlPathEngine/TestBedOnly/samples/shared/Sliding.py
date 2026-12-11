# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/Sliding.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/Sliding.cpp` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from sliding import *  # noqa: F403 (it is fine)

class eSide(IntEnum):
    SIDE_CENTRE = auto()
    SIDE_LEFT = auto()
    SIDE_RIGHT = auto()

def SideOfLine(line, x, y) -> "eSide":
    axisx = line[2]-line[0]
    axisy = line[3]-line[1]
    x-=line[0]
    y-=line[1]
    long lhs,rhs
    lhs=x*axisy
    rhs=y*axisx
    if lhs==rhs:
        return SIDE_CENTRE
    if lhs<rhs:
        return SIDE_LEFT
    return SIDE_RIGHT

def PushToLeftOfLine(line, x, y) -> None:
    axisx = line[2]-line[0]
    axisy = line[3]-line[1]
    long absolute_x,absolute_y

    absolute_x=axisx
    if absolute_x<0:
        absolute_x=-axisx
    absolute_y=axisy
    if absolute_y<0:
        absolute_y=-axisy

    # force rounding in axis with smaller component
    if absolute_y>absolute_x:
        if axisy>0:
            x -= 1
        else:
            x += 1
    else:
        if axisx<0:
            y -= 1
        else:
            y += 1

def SlideAgainst(collidingline, currentx, currenty, dx, dy) -> None:
    dotproduct = float(dx * (collidingline[2] - collidingline[0]) + dy * (collidingline[3] - collidingline[1]))
    ratio = dotproduct
    axisx = collidingline[2]-collidingline[0]
    axisy = collidingline[3]-collidingline[1]
    axis_lengthsquared = float(axisx * axisx + axisy * axisy)
    ratio/=axis_lengthsquared
    dx = long(float(axisx) * ratio)
    dy = long(float(axisy) * ratio)
    long targetx,targety
    targetx=currentx+dx
    targety=currenty+dy
    if SideOfLine(collidingline,targetx,targety)==SIDE_RIGHT:
        PushToLeftOfLine(collidingline,targetx,targety)
        dx=targetx-currentx
        dy=targety-currenty

def SlideAgainst(collidingline, currentX, currentY, dx, dy) -> None:
    dotproduct = dx*(collidingline[2]-collidingline[0])+dy*(collidingline[3]-collidingline[1])
    ratio = dotproduct
    axisx = collidingline[2]-collidingline[0]
    axisy = collidingline[3]-collidingline[1]
    axis_lengthsquared = axisx*axisx+axisy*axisy
    ratio /= axis_lengthsquared
    dx=axisx*ratio
    dy=axisy*ratio
    long targetX, targetY
    targetX = long(currentX + dx)
    targetY = long(currentY + dy)
    if SideOfLine(collidingline, targetX, targetY) == SIDE_RIGHT:
        pushedTargetX = targetX
        pushedTargetY = targetY
        PushToLeftOfLine(collidingline, pushedTargetX, pushedTargetY)
        dx += pushedTargetX - targetX
        dy += pushedTargetY - targetY
