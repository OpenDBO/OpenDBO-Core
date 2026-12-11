# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLEntityFactory.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLEntityFactory.cpp` (396 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLEntityFactory import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLSkySphere import *  # noqa: F403 (it is fine)
from NtlPLSkyDragon import *  # noqa: F403 (it is fine)
from NtlPLFog import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLLight import *  # noqa: F403 (it is fine)
from NtlPLItem import *  # noqa: F403 (it is fine)
from NtlPLPlayerName import *  # noqa: F403 (it is fine)
from NtlPLDamageBox import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlPLWater import *  # noqa: F403 (it is fine)
from NtlPLDummyWorld import *  # noqa: F403 (it is fine)
from NtlPLDecal import *  # noqa: F403 (it is fine)
from NtlPLWorldDecal import *  # noqa: F403 (it is fine)
from NtlPLSound import *  # noqa: F403 (it is fine)
from Ntlinstanceeffect import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLSoftSpot import *  # noqa: F403 (it is fine)
from NtlPLBloom import *  # noqa: F403 (it is fine)
from NtlPLShoreLine import *  # noqa: F403 (it is fine)
from NtlPLSun import *  # noqa: F403 (it is fine)
from NtlPLPlanet import *  # noqa: F403 (it is fine)
from NtlPLPlant import *  # noqa: F403 (it is fine)
from NtlPLWorldLight_Base import *  # noqa: F403 (it is fine)
from NtlPLWorldLight_Sphere import *  # noqa: F403 (it is fine)
from NtlPLWorldLight_Box import *  # noqa: F403 (it is fine)
from NtlPLOccluder_Base import *  # noqa: F403 (it is fine)
from NtlPLOccluder_Quad import *  # noqa: F403 (it is fine)
from NtlPLWeather import *  # noqa: F403 (it is fine)
from NtlPLHeatHaze import *  # noqa: F403 (it is fine)
from NtlPLLightObject import *  # noqa: F403 (it is fine)
from NtlPLGameProperty import *  # noqa: F403 (it is fine)
from NtlPLDecalVolume import *  # noqa: F403 (it is fine)
from NtlPLDojo import *  # noqa: F403 (it is fine)

def CreateEntity(self, eType, _pParam) -> "CNtlPLEntity":
    NTL_FUNCTION("CNtlPLEntityFactory::CreateEntity")

    NTL_ASSERT(eType != PLENTITY_INVALID_TYPE, "entity type invalid.")

    pEntity = None

    match eType:
        case PLENTITY_OBJECT:
            pEntity = NTL_NEW CNtlPLObject
        break
        case PLENTITY_CHARACTER:
            pEntity = NTL_NEW CNtlPLCharacter
        break
        case PLENTITY_EFFECT:
            pEntity = NTL_NEW CNtlInstanceEffect
        break
        case PLENTITY_WORLD:
            pEntity = NTL_NEW CNtlPLWorldEntity
        break
        case PLENTITY_DUMMY_WORLD:
            pEntity = NTL_NEW CNtlPLDummyWorld
        break
        case PLENTITY_WATER:
            pEntity = NTL_NEW CNtlPLWater
        break
        case PLENTITY_SOUND:
            pEntity = NTL_NEW CNtlPLSound
        break
        case PLENTITY_SOUND_BGM:
            pEntity = NTL_NEW CNtlPLSoundBGM
        break
        case PLENTITY_SKY:
            DBO_ASSERT(_pParam and _pParam._pUserData, "createparam error.")

            pSkyTypeIdx = eSKY_TYPE_INDEX(_pParam._pUserData)

            if *pSkyTypeIdx == eSTI_HEMISPHERE:
                pEntity = NTL_NEW CNtlPLSky
            elif *pSkyTypeIdx == eSTI_SPHERE:
                pEntity = NTL_NEW CNtlPLSkySphere
            elif *pSkyTypeIdx == eSTI_DRAGONE:
                pEntity = NTL_NEW CNtlPLSkyDragon
            else:
                DBO_WARNING_MESSAGE("Sky type: " << int(_pParam._pUserData) << "dont exist")

            break
        case PLENTITY_FOG:
            pEntity = NTL_NEW CNtlPLFog
        break
        case PLENTITY_LIGHT:
            pEntity = NTL_NEW CNtlPLLight
        break
        case PLENTITY_SHORELINE:
            pEntity = NTL_NEW CNtlPLShoreLine
        break
        # CZ-SS
        # 	case PLENTITY_SPOT_LIGHT:
        # 		pEntity = NTL_NEW CNtlPLSpot;
        # 		break;
        case PLENTITY_ITEM:
            pEntity = NTL_NEW CNtlPLItem
        break
        case PLENTITY_PLAYER_NAME:
            pEntity = NTL_NEW CNtlPLPlayerName
        break
        case PLENTITY_DAMAGE_BOX:
            pEntity = NTL_NEW CNtlPLDamageBox
        break
        case PLENTITY_DECAL:
            pEntity = NTL_NEW CNtlPLWorldDecal
        break
        case PLENTITY_BLOOM:
            pEntity = NTL_NEW CNtlPLBloom
        break
        case PLENTITY_SUN:
            DBO_ASSERT(_pParam and _pParam._pUserData, "createparam error.")

            pSkyFloatingBlillboardType = eSKY_FLOATING_BILLBOARD_TYPE(_pParam._pUserData)

            if *pSkyFloatingBlillboardType == eSFBT_SUN:
                pEntity = NTL_NEW CNtlPLSun
            elif *pSkyFloatingBlillboardType == eSFBT_PLANET:
                pEntity = NTL_NEW CNtlPLPlanet

            break
        case PLENTITY_PLANT:
            pEntity = NTL_NEW CNtlPLPlant
        break
        case PLENTITY_WORLD_LIGHT:
            DBO_ASSERT(_pParam and _pParam._pUserData, "createparam error.")

            pWorldLightType = EPLWorldLightType(_pParam._pUserData)

            if *pWorldLightType == EPLWORLDLIGHT_SPHERE:
                pEntity = NTL_NEW CNtlPLWorldLight_Sphere
            elif *pWorldLightType == EPLWORLDLIGHT_BOX:
                pEntity = NTL_NEW CNtlPLWorldLight_Box
        break
        case PLENTITY_OCCLUDER:
            DBO_ASSERT(_pParam and _pParam._pUserData, "createparam error.")

            pOccluderType = EPLOccluderType(_pParam._pUserData)

            if *pOccluderType == EPLOCCLUDER_QUAD:
                pEntity = NTL_NEW CNtlPLOccluder_Quad
        break
        case PLENTITY_WEATHER:
            pEntity = NTL_NEW CNtlPLWeather
        break
        case PLENTITY_HEATHAZE:
            pEntity = NTL_NEW CNtlPLHeatHazeObject
        break
        case PLENTITY_LIGHT_OBJECT:
            pEntity = NTL_NEW CNtlPLLightObject
        break
        case PLENTITY_GAME_PROPERTY:
            pEntity = NTL_NEW CNtlPLGameProperty
        break
        case PLENTITY_DECAL_VOLUME:
            pEntity = NTL_NEW CNtlPLDecalVolume
        break
        case PLENTITY_DOJO:
            pEntity = NTL_NEW CNtlPLDojo
        break

    if pEntity:
        pEntity.SetClassType(eType)

    NTL_RETURN(pEntity)

def DeleteEntity(self, pEntity) -> None:
    NTL_FUNCTION("CNtlPLEntityFactory::DeleteEntity")

    NTL_PRE(pEntity)

    eType = pEntity.GetClassType()
    match eType:
        case PLENTITY_OBJECT:
            pObject = CNtlPLObject(pEntity)
            NTL_DELETE( pObject )
            break

        case PLENTITY_CHARACTER:
            pCharacter = CNtlPLCharacter(pEntity)
            NTL_DELETE( pCharacter )
            break
        # by agebreak
        case PLENTITY_EFFECT:
            pEffect = CNtlInstanceEffect(pEntity)
            NTL_DELETE( pEffect )
            break

        case PLENTITY_LIGHT:
            pLight = CNtlPLLight(pEntity)
            NTL_DELETE( pLight )
            break

        # CZ-SS
        # 	case PLENTITY_SPOT_LIGHT:
        # 		{
        # 			CNtlPLSpot * pLight = static_cast<CNtlPLSpot*>(pEntity);
        #			NTL_DELETE( pLight );
        # 			break;
        # 		}

        # woody1019
        case PLENTITY_SHORELINE:
            pNtlPLShoreLine = CNtlPLShoreLine(pEntity)
            NTL_DELETE( pNtlPLShoreLine )
            break
        case PLENTITY_WORLD:
            pWorld = CNtlPLWorldEntity(pEntity)
            NTL_DELETE( pWorld )
            break
        case PLENTITY_DUMMY_WORLD:
            pDummyWorld = CNtlPLDummyWorld(pEntity)
            NTL_DELETE( pDummyWorld )
            break

        case PLENTITY_WATER:
            pWater = CNtlPLWater(pEntity)
            NTL_DELETE( pWater )
            break

        case PLENTITY_SKY:
            pSky = CNtlPLSky(pEntity)
            NTL_DELETE( pSky )
            break

        case PLENTITY_FOG:
            pFog = CNtlPLFog(pEntity)
            NTL_DELETE( pFog )
            break

        case PLENTITY_SOUND:
            pSound = CNtlPLSound(pEntity)
            NTL_DELETE( pSound )
            break
        case PLENTITY_SOUND_BGM:
            pSoundBGM = CNtlPLSoundBGM(pEntity)
            NTL_DELETE( pSoundBGM )
            break
        case PLENTITY_ITEM:
            pItem = CNtlPLItem(pEntity)
            NTL_DELETE( pItem )
            break

        case PLENTITY_PLAYER_NAME:
            pPlayerName = CNtlPLPlayerName(pEntity)
            NTL_DELETE( pPlayerName )
            break

        case PLENTITY_DAMAGE_BOX:
            pDamageBox = CNtlPLDamageBox(pEntity)
            NTL_DELETE( pDamageBox )
            break
        case PLENTITY_DECAL:
            pDecal = CNtlPLWorldDecal(pEntity)
            NTL_DELETE( pDecal )
            break
        case PLENTITY_BLOOM:
            pBloom = CNtlPLBloom(pEntity)
            NTL_DELETE( pBloom )
            break
        case PLENTITY_SUN:
            pSun = CNtlPLSun(pEntity)
            NTL_DELETE( pSun )
            break
        case PLENTITY_PLANT:
            pPlant = CNtlPLPlant(pEntity)
            NTL_DELETE( pPlant )
            break
        case PLENTITY_WORLD_LIGHT:
            pWorldLight = CNtlPLWorldLight_Base(pEntity)
            NTL_DELETE( pWorldLight )
            break
        case PLENTITY_OCCLUDER:
            pOccluder = CNtlPLOccluder_Base(pEntity)
            NTL_DELETE( pOccluder )
            break
        case PLENTITY_WEATHER:
            pWeather = CNtlPLWeather(pEntity)
            NTL_DELETE( pWeather )
            break
        case PLENTITY_HEATHAZE:
            pHeatHaze = CNtlPLHeatHazeObject(pEntity)
            NTL_DELETE( pHeatHaze )
            break
        case PLENTITY_LIGHT_OBJECT:
            pLightObject = CNtlPLLightObject(pEntity)
            NTL_DELETE( pLightObject )
            break
        case PLENTITY_GAME_PROPERTY:
            pGameProperty = CNtlPLGameProperty(pEntity)
            NTL_DELETE( pGameProperty )
            break
        case PLENTITY_DECAL_VOLUME:
            pDecalVolume = CNtlPLDecalVolume(pEntity)
            NTL_DELETE( pDecalVolume )
            break
        case PLENTITY_DOJO:
            pDojo = CNtlPLDojo(pEntity)
            NTL_DELETE( pDojo )
            break

    DBO_ASSERT(eType != PLENTITY_INVALID_TYPE, "entity type invalid.")

    NTL_RETURNVOID()
