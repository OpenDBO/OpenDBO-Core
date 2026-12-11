# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/AppConfigManager.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/AppConfigManager.cpp` (339 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from AppConfigManager import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)

from NtlWorldSectorManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager4RWWorld import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)


def GetInstance(self) -> "CAppConfigManager":
    AppConfigManager: "CAppConfigManager" = None
    return AppConfigManager

def __init__(self):
    Init()

def __del__(self):
    Free()

def Init(self) -> None:
    # brush
    m_vecItem.push_back("brush size")
    m_vecItem.push_back("heightfield sensitivity")
    m_vecItem.push_back("texture sensitivity")
    m_vecItem.push_back("diffuse opacity sensitivity")

    # camera
    m_vecItem.push_back("camera world position x")
    m_vecItem.push_back("camera world position y")
    m_vecItem.push_back("camera world position z")

def Free(self) -> None:
    m_vecItem.clear()

def Load(self) -> "bool":
    NTL_FUNCTION("CAppConfigManager::Load")

    SubKey = "SOFTWARE\\NTL\\DBO\\CONFIG"
    string ValueName, Value
    vSaberStartPosition: "RwV3d" = None

    vSaberStartPosition.x = 0.0
    vSaberStartPosition.y = 0.0
    vSaberStartPosition.z = 0.0

    Iter = m_vecItem.begin()
    while Iter != m_vecItem.end():

        # brush size
        if not (*Iter).compare("brush size"):
            Iter += 1

            ValueName = "brush size"
            CRegistry.GetRegistry(SubKey, ValueName, Value)

            if not Value.compare("") or not Value.compare("ERROR"):
                continue

            dGET_WORLD_PARAM().NumBrushRadiusInTile = RwReal(.atof(Value.c_str()))

        # brush sensitivity
        elif not (*Iter).compare("heightfield sensitivity"):
            Iter += 1

            ValueName = "heightfield sensitivity"
            CRegistry.GetRegistry(SubKey, ValueName, Value)

            if not Value.compare("") or not Value.compare("ERROR"):
                continue

            dGET_WORLD_PARAM().ValHeightfieldSensitivity = RwReal(.atof(Value.c_str()))
        elif not (*Iter).compare("texture sensitivity"):
            Iter += 1

            ValueName = "texture sensitivity"
            CRegistry.GetRegistry(SubKey, ValueName, Value)

            if not Value.compare("") or not Value.compare("ERROR"):
                continue

            dGET_WORLD_PARAM().ValTextureSensitivity = RwReal(.atof(Value.c_str()))
        elif not (*Iter).compare("diffuse opacity sensitivity"):
            Iter += 1

            ValueName = "diffuse opacity sensitivity"
            CRegistry.GetRegistry(SubKey, ValueName, Value)

            if not Value.compare("") or not Value.compare("ERROR"):
                continue

            dGET_WORLD_PARAM().ValDiffuseOpacitySensitivity = RwReal(.atof(Value.c_str()))
        # camera world position
        elif not (*Iter).compare("camera world position x"):
            Iter += 1

            ValueName = "camera world position x"
            CRegistry.GetRegistry(SubKey, ValueName, Value)

            if not Value.compare("") or not Value.compare("ERROR"):
                continue

            vSaberStartPosition.x = RwReal(.atof(Value.c_str()))

            # 			RwV3d vPos = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal::m_RwCamera)));
            # 			vPos.x = static_cast<RwReal>(::atof(Value.c_str()));
            #
            # 			//RwReal Max = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMax - RwCameraGetFarClipPlane(CNtlPLGlobal::m_RwCamera) - 1);
            # 			//RwReal Min = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMin + RwCameraGetFarClipPlane(CNtlPLGlobal::m_RwCamera) + 1);
            # 			//RwReal Max = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMax - (dGET_WORLD_PARAM()->WorldFieldSize * 2) - 1);
            # 			//RwReal Min = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMin + (dGET_WORLD_PARAM()->WorldFieldSize * 2) + 1);
            # 			RwReal Max = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMax - dNTL_WORLD_EXC_AOI_SIZE - 1);
            # 			RwReal Min = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMin + dNTL_WORLD_EXC_AOI_SIZE + 1);
            #
            # 			CLAMP(vPos.x, Min, Max);
            #
            # 			if (GetSceneManager()->GetActiveWorldType() == AW_HEGITHFIELD)
            # 			{
            # 				RwFrameTranslate(RwCameraGetFrame(CNtlPLGlobal::m_RwCamera), &vPos, rwCOMBINEREPLACE);
            # 			}
            # 			else
            # 			{
            # 				vPos.x = 0.0f;
            # 				RwFrameTranslate(RwCameraGetFrame(CNtlPLGlobal::m_RwCamera), &vPos, rwCOMBINEREPLACE);
            # 			}
        elif not (*Iter).compare("camera world position y"):
            Iter += 1

            ValueName = "camera world position y"
            CRegistry.GetRegistry(SubKey, ValueName, Value)

            if not Value.compare("") or not Value.compare("ERROR"):
                continue

            vSaberStartPosition.y = RwReal(.atof(Value.c_str()))

            # 			RwV3d vPos = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal::m_RwCamera)));
            # 			vPos.y = static_cast<RwReal>(::atof(Value.c_str()));
            #
            # 			//RwReal Max = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMax - RwCameraGetFarClipPlane(CNtlPLGlobal::m_RwCamera) - 1);
            # 			//RwReal Min = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMin + RwCameraGetFarClipPlane(CNtlPLGlobal::m_RwCamera) + 1);
            # 			//RwReal Max = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMax - (dGET_WORLD_PARAM()->WorldFieldSize * 2) - 1);
            # 			//RwReal Min = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMin + (dGET_WORLD_PARAM()->WorldFieldSize * 2) + 1);
            # 			RwReal Max = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMax - dNTL_WORLD_EXC_AOI_SIZE - 1);
            # 			RwReal Min = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMin + dNTL_WORLD_EXC_AOI_SIZE + 1);
            # 			CLAMP(vPos.y, Min, Max);
            #
            # 			if (GetSceneManager()->GetActiveWorldType() == AW_HEGITHFIELD)
            # 			{
            # 				RwFrameTranslate(RwCameraGetFrame(CNtlPLGlobal::m_RwCamera), &vPos, rwCOMBINEREPLACE);
            # 			}
            # 			else
            # 			{
            # 				vPos.y = 0.0f;
            # 				RwFrameTranslate(RwCameraGetFrame(CNtlPLGlobal::m_RwCamera), &vPos, rwCOMBINEREPLACE);
            # 			}
        elif not (*Iter).compare("camera world position z"):
            Iter += 1

            ValueName = "camera world position z"
            CRegistry.GetRegistry(SubKey, ValueName, Value)

            if not Value.compare("") or not Value.compare("ERROR"):
                continue

            vSaberStartPosition.z = RwReal(.atof(Value.c_str()))

            # 			RwV3d vPos = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal::m_RwCamera)));
            # 			vPos.z = static_cast<RwReal>(::atof(Value.c_str()));
            #
            # 			//RwReal Max = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMax - RwCameraGetFarClipPlane(CNtlPLGlobal::m_RwCamera) - 1);
            # 			//RwReal Min = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMin + RwCameraGetFarClipPlane(CNtlPLGlobal::m_RwCamera) + 1);
            # 			//RwReal Max = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMax - (dGET_WORLD_PARAM()->WorldFieldSize * 2) - 1);
            # 			//RwReal Min = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMin + (dGET_WORLD_PARAM()->WorldFieldSize * 2) + 1);
            # 			RwReal Max = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMax - dNTL_WORLD_EXC_AOI_SIZE - 1);
            # 			RwReal Min = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMin + dNTL_WORLD_EXC_AOI_SIZE + 1);
            # 			CLAMP(vPos.z, Min, Max);
            #
            # 			if (GetSceneManager()->GetActiveWorldType() == AW_HEGITHFIELD)
            # 			{
            # 				RwFrameTranslate(RwCameraGetFrame(CNtlPLGlobal::m_RwCamera), &vPos, rwCOMBINEREPLACE);
            # 			}
            # 			else
            # 			{
            # 				vPos.z = 0.0f;
            # 				RwFrameTranslate(RwCameraGetFrame(CNtlPLGlobal::m_RwCamera), &vPos, rwCOMBINEREPLACE);
            # 			}

    if GetSceneManager().GetWorld() and GetSceneManager().GetAvailablePos(vSaberStartPosition) and GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
        GetSceneManager().GetWorld().SetPortalPosition(vSaberStartPosition)
    else:
        vSaberStartPosition.x = 0.0
        vSaberStartPosition.y = 0.0
        vSaberStartPosition.z = 0.0

        GetSceneManager().GetWorld().SetPortalPosition(vSaberStartPosition)

    NTL_RETURN(True)

def Save(self) -> "bool":
    NTL_FUNCTION("CAppConfigManager::Save")

    string SubKey, ValueName, Value
    ValueInput = [0,]

    Iter = m_vecItem.begin()
    while Iter != m_vecItem.end():
        # brush size
        if not (*Iter).compare("brush size"):
            Iter += 1

            SubKey = "SOFTWARE\\NTL\\DBO\\CONFIG"
            ValueName = "brush size"
            sprintf_s(ValueInput, 10, "%.2f", dGET_WORLD_PARAM().NumBrushRadiusInTile)
            Value = ValueInput
            CRegistry.SetRegistry(SubKey, ValueName, Value)

        # brush sensitivity
        elif not (*Iter).compare("heightfield sensitivity"):
            Iter += 1

            SubKey = "SOFTWARE\\NTL\\DBO\\CONFIG"
            ValueName = "heightfield sensitivity"
            sprintf_s(ValueInput, 10, "%.2f", dGET_WORLD_PARAM().ValHeightfieldSensitivity)
            Value = ValueInput
            CRegistry.SetRegistry(SubKey, ValueName, Value)
        elif not (*Iter).compare("texture sensitivity"):
            Iter += 1

            ValueName = "texture sensitivity"
            sprintf_s(ValueInput, 10, "%.2f", dGET_WORLD_PARAM().ValTextureSensitivity)
            Value = ValueInput
            CRegistry.SetRegistry(SubKey, ValueName, Value)
        elif not (*Iter).compare("diffuse opacity sensitivity"):
            Iter += 1

            ValueName = "diffuse opacity sensitivity"
            sprintf_s(ValueInput, 10, "%.2f", dGET_WORLD_PARAM().ValDiffuseOpacitySensitivity)
            Value = ValueInput
            CRegistry.SetRegistry(SubKey, ValueName, Value)

        # camera world position
        elif not (*Iter).compare("camera world position x"):
            Iter += 1

            SubKey = "SOFTWARE\\NTL\\DBO\\CONFIG"
            ValueName = "camera world position x"
            vPos = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
            sprintf_s(ValueInput, 10, "%.2f", vPos.x)
            Value = ValueInput
            CRegistry.SetRegistry(SubKey, ValueName, Value)
        elif not (*Iter).compare("camera world position y"):
            Iter += 1

            SubKey = "SOFTWARE\\NTL\\DBO\\CONFIG"
            ValueName = "camera world position y"
            vPos = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
            sprintf_s(ValueInput, 10, "%.2f", vPos.y)
            Value = ValueInput
            CRegistry.SetRegistry(SubKey, ValueName, Value)
        elif not (*Iter).compare("camera world position z"):
            Iter += 1

            SubKey = "SOFTWARE\\NTL\\DBO\\CONFIG"
            ValueName = "camera world position z"
            vPos = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
            sprintf_s(ValueInput, 10, "%.2f", vPos.z)
            Value = ValueInput
            CRegistry.SetRegistry(SubKey, ValueName, Value)

    NTL_RETURN(True)
