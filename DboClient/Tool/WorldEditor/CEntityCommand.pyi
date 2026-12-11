# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityCommand.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityCommand.h` (149 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityCommand.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_ENTITY_COMMAND_H__  (preprocessor? i barely know her)
__C_ENTITY_COMMAND_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

CSerializer = object  # forward declaration (python: "what is a forward declaration")
CEntity = object  # forward declaration (python: "what is a forward declaration")
CClumpEntity = object  # forward declaration (python: "what is a forward declaration")
CLightEntity = object  # forward declaration (python: "what is a forward declaration")
CCameraEntity = object  # forward declaration (python: "what is a forward declaration")
CWorldEntity = object  # forward declaration (python: "what is a forward declaration")
CFixedStringList = object  # forward declaration (python: "what is a forward declaration")
CEntityProperty = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CEntityCommand
# Desc       :
# Author     :
#=============================================================================

class CEntityCommand:
    # protected:  (we are all consenting adults here)

    self.m_eType: "EEntityCommandType" = None
    self.m_eCategory: "EEntityCommandCategory" = None

    self.m_pPriData: "CEntityProperty" = None
    self.m_pExtData: "SEntityCommandProperty" = None

    self.m_pResultData: "void" = None

    # private:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __init__(self, rEntityCommand): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CEntityCommand & rEntityCommand )

    # public:  (we are all consenting adults here)

    def Parse(self, pCommandString, eCategory=ENTITY_COMMAND_CATEGORY_NONE) -> "RwBool": ...
    def Parse(self, pSerializer, riPosition, eCategory=ENTITY_COMMAND_CATEGORY_NONE) -> "RwBool": ...

    def Destroy(self) -> None: ...

    def GetType(self) -> "EEntityCommandType":
        return m_eType
    def GetCategory(self) -> "EEntityCommandCategory":
        return m_eCategory

    def Execute(self, pResultString=None) -> "RwBool": ...

    def GetResultData(self) -> None:
        return m_pResultData

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def ParseCreate(self, pSerializer, riPosition) -> "RwBool": ...
    def ParseCreateAtomic(self, pSerializer, riPosition) -> "RwBool": ...
    def ParseCreateClump(self, pSerializer, riPosition) -> "RwBool": ...
    def ParseCreateLight(self, pSerializer, riPosition) -> "RwBool": ...
    def ParseCreateCamera(self, pSerializer, riPosition) -> "RwBool": ...
    def ParseCreateAmbientLight(self, pSerializer, riPosition) -> "RwBool": ...
    def ParseCreateDirectionalLight(self, pSerializer, riPosition) -> "RwBool": ...
    def ParseCreatePointLight(self, pSerializer, riPosition) -> "RwBool": ...
    def ParseCreateSpotLight(self, pSerializer, riPosition) -> "RwBool": ...
    def ParseCreateSoftSpotLight(self, pSerializer, riPosition) -> "RwBool": ...
    def ParseCreateWorld(self, pSerializer, riPosition) -> "RwBool": ...
    def ParseCreateEmptyWorld(self, pSerializer, riPosition) -> "RwBool": ...
    def ParseCreateFog(self, pSerializer, riPosition) -> "RwBool": ...
    def ParseCreateSky(self, pSerializer, riPosition) -> "RwBool": ...
    def ParseCreateAnimation(self, pSerializer, riPosition) -> "RwBool": ...

    def ParseDestroy(self, pSerializer, riPosition) -> "RwBool": ...

    def ParseMove(self, pSerializer, riPosition) -> "RwBool": ...
    def ParseRotate(self, pSerializer, riPosition) -> "RwBool": ...
    def ParseScale(self, pSerializer, riPosition) -> "RwBool": ...

    def ParseSector(self, pSerializer, riPosition) -> "RwBool": ...

    def ExecuteCommandCreate(self, pResultString=None) -> "RwBool": ...
    def ExecuteCommandDestroy(self, pResultString=None) -> "RwBool": ...
    def ExecuteCommandMove(self, pResultString=None) -> "RwBool": ...
    def ExecuteCommandRotate(self, pResultString=None) -> "RwBool": ...
    def ExecuteCommandScale(self, pResultString=None) -> "RwBool": ...

    # public:  (we are all consenting adults here)

    def CreateCommand(self) -> "CEntityCommand": ...
    def CreateCommand(self, pCommandString, eCategory=ENTITY_COMMAND_CATEGORY_NONE) -> "CEntityCommand": ...
    def CreateCommand(self, pSerializer, riPosition, eCategory=ENTITY_COMMAND_CATEGORY_NONE) -> "CEntityCommand": ...
    def DestroyCommand(self, ppEntityCommand) -> None: ...

    def ParseFromFile(self, pFilePath) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    self.m_bInParsing: "RwBool" = None
    self.m_bInWaiting: "RwBool" = None
    self.m_bInExecuting: "RwBool" = None



#=============================================================================
# End of Class : CEntityCommand
#=============================================================================

# #endif //__C_ENTITY_COMMAND_H__

#*****************************************************************************
#
# End of File : CEntityCommand.h
#
#*****************************************************************************
