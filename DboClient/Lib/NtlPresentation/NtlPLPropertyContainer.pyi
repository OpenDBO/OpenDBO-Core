# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLPropertyContainer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLPropertyContainer.h` (221 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLPropertyContaier.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 09
# Abstract		: Presentation object property container class
#
# Desc         :
#


# #ifndef __NTL_PLPROPERTY_CONTAINER_H__  (preprocessor? i barely know her)
__NTL_PLPROPERTY_CONTAINER_H__ = True

from NtlWorldCommon import *  # noqa: F403 (it is fine)
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlFileSerializer import *  # noqa: F403 (it is fine)

# #pragma warning(disable : 4996)

CNtlPLProperty = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup NtlPresentation
# Presentation에 사용하는 모든 property를 관리하는 conatiner class 이다.\
# 이 객체는 singleton 객체이다. GetInstance() 함수를 사용한다.
#
class CNtlPLPropertyContainer:
    # public:  (we are all consenting adults here)

    MapProp = dict

    # private:  (we are all consenting adults here)

    self.m_pInstance: "CNtlPLPropertyContainer" = None

    # protected:  (we are all consenting adults here)

    self.m_mapSky: "MapProp" = None
    /* sky property **/
    self.m_mapNtlWorld: "MapProp" = None
    /* woody1019 **/
    self.m_mapSound: "MapProp" = None
    /* woody1019 **/
    self.m_mapShoreLine: "MapProp" = None
    /* woody1019 **/
    self.m_mapWater: "MapProp" = None
    self.m_mapObject: "MapProp" = None
    /* object property **/
    self.m_mapCharacter: "MapProp" = None
    /* character property **/
    self.m_mapEffect: "MapProp" = None
    /* effect property **/
    self.m_mapSpline: "MapProp" = None
    /* by agebreak **/
    self.m_mapGui: "MapProp" = None
    self.m_mapItem: "MapProp" = None
    /* by hodong **/
    self.m_mapPlant: "MapProp" = None
    self.m_mapWeather: "MapProp" = None

    # public:  (we are all consenting adults here)

    #
    # property를 container에 add한다.
    # \param eType entity type.
    # \param pProp add할 property pointer.
    # by agebreak
    def AddProp(self, eType, pProp) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    # woody1019
    def LoadNtlWorld(self, pFileName) -> "RwBool": ...
    def LoadWater(self, pFileName) -> "RwBool": ...
    def LoadShoreLine(self, pFileName) -> "RwBool": ...
    def LoadSound(self, pFileName) -> "RwBool": ...

    #
    # effect property를 load 하는 함수.
    # \param pFileName property file name.
    # \return 성공하면 TRUE, 실패하면 FALSE.
    # \see LoadObject
    # \see LoadCharacter
    def LoadEffect(self, pFileName) -> "RwBool": ...

    #
    # effect property를 load 하는 함수.
    # \param pFileName property file name.
    # \return 성공하면 TRUE, 실패하면 FALSE.
    # \see LoadObject
    # \see LoadCharacter
    # \see LoadEffect
    def LoadGui(self, pFileName) -> "RwBool": ...

    #
    # plant property를 load 하는 함수.
    # \param pFileName property file name.
    # \return 성공하면 TRUE, 실패하면 FALSE.
    def LoadPlant(self, pFileName) -> "RwBool": ...

    #
    # weather property를 load 하는 함수.
    # \param pFileName property file name.
    # \return 성공하면 TRUE, 실패하면 FALSE.
    def LoadWeather(self, pFileName, uiLevel) -> "RwBool": ...

    #
    # field bgm/env/share property를 load 하는 함수.
    # \param pFileName property file name.
    # \return 성공하면 TRUE, 실패하면 FALSE.
    def LoadSoundField(self, pFileName, pName) -> "RwBool": ...

    # Serialize 저장/로드 관련 메소드들
    def SaveCharacterSerialize(self, sl) -> "RwBool": ...
    def LoadCharacterSerialize(self, sl) -> "RwBool": ...

    def SaveObjectSerialzie(self, sl) -> "RwBool": ...
    def LoadObjectSerialize(self, sl) -> "RwBool": ...

    def SaveItemSerialize(self, sl) -> "RwBool": ...
    def LoadItemSerialize(self, sl) -> "RwBool": ...

    # public:  (we are all consenting adults here)

    #
    # Default constructor for Presentation property container
    #
    def __init__(self): ...

    #
    # destructor for Presentation property container
    #
    def __del__(self): ...

    #
    # property container 객체가 생성된 다음 호출하는 함수.
    # \see Destroy
    def Create(self) -> "RwBool": ...

    #
    # property container 객체가 생성된 다음 호출하는 함수.
    # \see Destroy
    def Destroy(self) -> None: ...

    #
    # property container instaince 함수.
    # 이 함수를 사용하여 멤버 함수/변수에 접근한다.
    # \see Destroy
    def GetInstance(self) -> "CNtlPLPropertyContainer": ...

    #
    # presentation에 사용하는 모든 property file을 loading하는 함수.
    # \param pFileName는 filename이다.
    def Load(self) -> "RwBool": ...

    #
    # object property를 load 하는 함수.
    # \param pFileName property file name.
    # \return 성공하면 TRUE, 실패하면 FALSE.
    # \see LoadCharacter
    # \see LoadEffect
    def LoadObject(self, pFileName) -> "RwBool": ...

    #
    # character property를 load 하는 함수.
    # \param pFileName property file name.
    # \return 성공하면 TRUE, 실패하면 FALSE.
    # \see LoadObject
    # \see LoadEffect
    def LoadCharacter(self, pFileName) -> "RwBool": ...

    #
    # item property를 load 하는 함수.
    # \param pFileName property file name.
    # \return 성공하면 TRUE, 실패하면 FALSE.
    # \see LoadObject
    # \see LoadEffect
    def LoadItem(self, pFileName) -> "RwBool": ...


    def LoadSerialize(self, bEncrypt=False, szCryptPassword=None) -> "RwBool": ...  #/< 바이너리로 컨버팅된 데이터들을 로드한다.
    def SaveSerialize(self, bEncrypt=False, szCryptPassword=None) -> "RwBool": ...  #/< 바이너리로 컨버팅된 데이터들을 세이브한다.

    def SaveObjectScript(self, strFileName) -> None: ...
    def SaveCharacterScript(self, strFileName) -> None: ...
    def SaveItemScript(self, strFileName) -> None: ...

    #
    # presentation에 사용하는 모든 property file을 loading하는 함수.
    # \param eType는 entity type
    # \param uiId 얻어올 property id
    # \return 성공하면 property 객체 pointer, 실패하면 NULL 이다.
    def GetProperty(self, eType, pKey) -> "CNtlPLProperty": ...

    #
    # entity type에 해당하는 property container의 참조 변수를 얻어온다.
    # \param eType는 entity type
    # \param mapProps property container를 얻을 참조 변수.
    def Gets(self, eType) -> "MapProp": ...

    # #ifdef dNTL_WORLD_TOOL_MODE
    def ReloadPlant(self) -> "RwBool": ...
    def ReloadWeather(self) -> "RwBool": ...
    # #endif

# #endif
