# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_particle.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_particle.cpp` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_particle import *  # noqa: F403 (it is fine)

START_GUI

#
# \brief Construct
def __init__(self, v2dPos, v2dDir, fLifeTime, fVel, fRotate, fScale, uRed, uGreen, uBlue, uAlpha, surface):
    # Position
    m_v2dPos = v2dPos

    # Velocity
    RwV2dScale( m_v2dDir, v2dDir, fVel )

    # Lite Time ( sec )
    m_fLifeTime = fLifeTime

    # Rotate Angle ( Radian (?) )
    m_fRotate = fRotate

    m_fScale = fScale

    # 파티클의 텍스쳐로 사용할 서페이스에서 넓이와 높이를 미리 계산해둔다.
    m_nWidth = (surface.m_SnapShot.rtRect.GetWidth() * fScale)
    m_nHeight = (surface.m_SnapShot.rtRect.GetHeight() * fScale)

    # 서페이스 복사 ( 텍스쳐는 포인터만 복사된다. )
    m_surParticle = surface

    m_fAge = 0.

    # Texture Position
    m_surParticle.m_SnapShot.rtRect.left = m_v2dPos.x - ( m_nWidth / 2 )
    m_surParticle.m_SnapShot.rtRect.top = m_v2dPos.y - ( m_nHeight / 2 )
    m_surParticle.m_SnapShot.rtRect.right = m_surParticle.m_SnapShot.rtRect.left + m_nWidth
    m_surParticle.m_SnapShot.rtRect.bottom = m_surParticle.m_SnapShot.rtRect.top + m_nHeight
    m_surParticle.m_SnapShot.uRed = uRed
    m_surParticle.m_SnapShot.uGreen = uGreen
    m_surParticle.m_SnapShot.uBlue = uBlue
    m_surParticle.m_SnapShot.uAlpha = uAlpha

    # 원본의 값을 보관한다.
    m_OriginSnapShot = m_surParticle.m_SnapShot

    m_bDie = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Update(self, fElapsed) -> None:
    m_fAge += fElapsed
    if m_fAge > m_fLifeTime:
        m_bDie = True

    #// 1. 속도 계산
    v2dVelDelta: "RwV2d" = None
    RwV2dScale( v2dVelDelta, m_v2dDir, fElapsed )

    # 2. 위치 + 속도
    RwV2dAdd( m_v2dPos, m_v2dPos, v2dVelDelta )

    # 3. Texture Position update
    m_surParticle.m_SnapShot.rtRect.left = m_v2dPos.x - ( m_nWidth / 2 )
    m_surParticle.m_SnapShot.rtRect.top = m_v2dPos.y - ( m_nHeight / 2 )
    m_surParticle.m_SnapShot.rtRect.right = m_surParticle.m_SnapShot.rtRect.left + m_nWidth
    m_surParticle.m_SnapShot.rtRect.bottom = m_surParticle.m_SnapShot.rtRect.top + m_nHeight
    m_surParticle.m_fAngle += ( (m_fRotate * 360.) * fElapsed )
    m_surParticle.m_fAngle = fmod( m_surParticle.m_fAngle, 360. )

END_GUI
