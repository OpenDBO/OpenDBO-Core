# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SpellAreaChecker.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SpellAreaChecker.cpp` (309 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SpellAreaChecker import *  # noqa: F403 (it is fine)
from SpawnObject import *  # noqa: F403 (it is fine)



def __init__(self):
    Init()

def __del__(self):
    Destroy()



def Create(self) -> "bool":
    return True


def Destroy(self) -> None:
    m_byApplyRangeType = INVALID_BYTE


def Init(self) -> None:
    m_byApplyRangeType = INVALID_BYTE


def PrepareForSelection(self, pCaster, pAppointTarget, byApplyRangeType, fApplyAreaSize1, fApplyAreaSize2) -> "bool":
    if pCaster:
        if pAppointTarget:
            return Prepare(pCaster, pAppointTarget, byApplyRangeType, fApplyAreaSize1, fApplyAreaSize2)
        else:
            ERR_LOG(LOG_GENERAL, "\"pAppointTarget\" is not CSpawnObject type., pAppointTarget = %016x", pAppointTarget)
    else:
        ERR_LOG(LOG_GENERAL, "\"pCaster\" is not CSpawnObject type., pCaster = %016x", pCaster)

    return False


def PrepareForChecking(self, pCaster, pAppointTarget, byApplyRangeType, fApplyAreaSize1, fApplyAreaSize2) -> "bool":
    if pCaster:
        if pAppointTarget:
            return Prepare(pCaster, pAppointTarget, byApplyRangeType, fApplyAreaSize1 + APPLY_RANGE_BUFFER_IN_METERS, fApplyAreaSize2 + APPLY_RANGE_BUFFER_IN_METERS)
        else:
            ERR_LOG(LOG_GENERAL, "\"pAppointTarget\" is not CSpawnObject type., pAppointTarget = %016x", pAppointTarget)
    else:
        ERR_LOG(LOG_GENERAL, "\"pCaster\" is not CSpawnObject type., pCaster = %016x", pCaster)

    return False


def IsObjectInApplyRange(self, pObject, pfSquaredLength) -> "bool":
    if pObject:
        match m_byApplyRangeType:
            case DBO_SKILL_APPLY_RANGE_SINGLE:
                if m_hAppointTarget == pObject.GetID():
                    if pfSquaredLength:
                        *pfSquaredLength = 0.0
                    return True
            break

            case DBO_SKILL_APPLY_RANGE_CIRCLE:
                CNtlVector vTemp(m_vAppointTargetLoc - pObject.GetCurLoc())
                vTemp.y = 0.0
                fSquaredLength = vTemp.SquaredLength()

                if fSquaredLength <= (m_fRadius * m_fRadius):
                    if pfSquaredLength:
                        *pfSquaredLength = fSquaredLength
                    return True
            break

            case DBO_SKILL_APPLY_RANGE_RECTANGLE:
                case DBO_SKILL_APPLY_RANGE_FORWARD:
                    case DBO_SKILL_APPLY_RANGE_FLEXIBLE_FORWARD:
                        CNtlVector vTemp(pObject.GetCurLoc().operator-(m_vLeftWidthPoint))
                        if vTemp.Dot(m_vRightDirFromPivot) >= 0.0:
                            vTemp.operator=(pObject.GetCurLoc().operator-(m_vRightWidthPoint))
                            if vTemp.Dot(m_vLeftDirFromPivot) >= 0.0:
                                vTemp.operator=(pObject.GetCurLoc().operator-(m_vLeftWidthPoint))
                                if vTemp.Dot(m_vFrontDirFromPivot) >= 0.0:
                                    vTemp.operator=(pObject.GetCurLoc().operator-(m_vLeftForwardPoint))
                                    if vTemp.Dot(-m_vFrontDirFromPivot) >= 0.0:
                                        if pfSquaredLength:
                                            vTemp.operator=(m_vAppointTargetLoc.operator-(pObject.GetCurLoc()))
                                            vTemp.y = 0.0
                                            *pfSquaredLength = vTemp.SquaredLength()
                                        return True
            break

            case DBO_SKILL_APPLY_RANGE_DONUT:
                CNtlVector vTemp(m_vAppointTargetLoc_Donut.operator-(pObject.GetCurLoc()))
                vTemp.y = 0.0
                fSquaredLength = vTemp.SquaredLength()
                if fSquaredLength <= (m_fRadius * m_fRadius):
                    if (m_fRadius2 * m_fRadius2) <= fSquaredLength:
                        if pfSquaredLength:
                            *pfSquaredLength = fSquaredLength
                        return True
            break

            case DBO_SKILL_APPLY_RANGE_FAN:
                CNtlVector vTemp(m_vPivot.operator-(pObject.GetCurLoc()))
                vTemp.y = 0.0
                fSquaredLength = vTemp.SquaredLength()
                if fSquaredLength <= (m_fRadius_Fan * m_fRadius_Fan):
                    fRadian = ConvertDegreeToRadian((m_fAngleInDegree * 0.5))

                    CNtlVector vAngleLimit(RotateVector(m_vHeading, fRadian))
                    if not vAngleLimit.SafeNormalize():
                        vTemp.operator=(m_vHeading)

                    if m_vHeading.Dot(vAngleLimit) <= m_vHeading.Dot(vTemp):
                        if pfSquaredLength:
                            *pfSquaredLength = fSquaredLength
                        return True
            break

            case _:
                ERR_LOG(LOG_GENERAL, "The value of \"m_byApplyRangeType\" is not allowed here., m_byApplyRangeType = %u", m_byApplyRangeType)
                break
    else:
        ERR_LOG(LOG_GENERAL, "\"pObject\" is not CSpawnObject type., pObject = %016x", pObject)

    return False


def Prepare(self, pCaster, pAppointTarget, byApplyRangeType, fApplyAreaSize1, fApplyAreaSize2) -> "bool":
    match byApplyRangeType:
        case DBO_SKILL_APPLY_RANGE_SINGLE:
            m_hAppointTarget = pAppointTarget.GetID()

            m_byApplyRangeType = byApplyRangeType
            return True
        break

        case DBO_SKILL_APPLY_RANGE_CIRCLE:
            m_vAppointTargetLoc.operator=(pAppointTarget.GetCurLoc())
            m_vAppointTargetLoc.y = 0.0
            m_fRadius = fApplyAreaSize1

            m_byApplyRangeType = byApplyRangeType
            return True
        break

        case DBO_SKILL_APPLY_RANGE_RECTANGLE:
            case DBO_SKILL_APPLY_RANGE_FORWARD:
                case DBO_SKILL_APPLY_RANGE_FLEXIBLE_FORWARD:
                    CNtlVector vCasterLoc(pCaster.GetCurLoc())
                    vCasterLoc.y = 0.0
                    CNtlVector vAppointTargetLoc(pAppointTarget.GetCurLoc())
                    vAppointTargetLoc.y = 0.0
                    vApplyTargetLoc: "CNtlVector" = None
                    fDistance = 0.0

                    m_vFrontDirFromPivot.operator=(vAppointTargetLoc.operator-(vCasterLoc))

                    if not m_vFrontDirFromPivot.SafeNormalize(fDistance):
                        m_vFrontDirFromPivot.operator=(pCaster.GetCurDir())

                    if byApplyRangeType == DBO_SKILL_APPLY_RANGE_RECTANGLE:
                        vApplyTargetLoc.operator=(m_vFrontDirFromPivot.operator*(fApplyAreaSize2).operator/(2.0))
                        vApplyTargetLoc.operator=(vAppointTargetLoc.operator-(vApplyTargetLoc))
                    else:
                        vApplyTargetLoc.operator=(vCasterLoc)

                    m_vLeftDirFromPivot.operator=(RotateVector90DegreeToLeft(m_vFrontDirFromPivot))

                    m_vLeftWidthPoint.operator=(m_vLeftDirFromPivot.operator*(fApplyAreaSize1).operator/(2.0))
                    m_vLeftWidthPoint.operator+=(vApplyTargetLoc)

                    m_vRightDirFromPivot.operator=(RotateVector90DegreeToRight(m_vFrontDirFromPivot))

                    m_vRightWidthPoint.operator=(m_vRightDirFromPivot.operator*(fApplyAreaSize1).operator/(2.0))
                    m_vRightWidthPoint.operator+=(vApplyTargetLoc)

                    fLastApplyAreaSize2 = fApplyAreaSize2

                    if byApplyRangeType == DBO_SKILL_APPLY_RANGE_FLEXIBLE_FORWARD:
                        fLastApplyAreaSize2 = fDistance + 5.0

                    m_vLeftForwardPoint.operator=(m_vFrontDirFromPivot.operator*(fLastApplyAreaSize2))
                    m_vLeftForwardPoint.operator+=(m_vLeftWidthPoint)

                    m_byApplyRangeType = byApplyRangeType
                    return True
        break

        case DBO_SKILL_APPLY_RANGE_DONUT:
            m_vAppointTargetLoc_Donut.operator=(pAppointTarget.GetCurLoc())
            m_vAppointTargetLoc_Donut.y = 0.0

            m_fRadius1 = fApplyAreaSize1
            m_fRadius2 = fApplyAreaSize2

            m_byApplyRangeType = byApplyRangeType
            return True
        break

        case DBO_SKILL_APPLY_RANGE_FAN:
            m_vPivot.operator=(pCaster.GetCurLoc())
            m_vPivot.y = 0.0

            m_vHeading.operator=(pCaster.GetCurDir())
            m_vHeading.y = 0.0

            if not m_vHeading.SafeNormalize():
                m_vHeading.operator=(pCaster.GetCurDir())

            m_fRadius_Fan = fApplyAreaSize1
            m_fAngleInDegree = fApplyAreaSize2

            m_byApplyRangeType = byApplyRangeType
            return True
        break

        case _:
            ERR_LOG(LOG_GENERAL, "The value of \"byApplyRangeType\" is not allowed here., byApplyRangeType = %u", byApplyRangeType)
            break

    return False
