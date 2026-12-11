# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLLogicApply.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLLogicApply.cpp` (436 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# sound
from NtlSoundDefines import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)

from NtlStorageManager import *  # noqa: F403 (it is fine)
from NtlStorageGroupScouter import *  # noqa: F403 (it is fine)

from NtlPLOptionManager import *  # noqa: F403 (it is fine)
from NtlInstanceEffect import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)

from NtlPostEffectCamera import *  # noqa: F403 (it is fine)
from NtlTerrainShader import *  # noqa: F403 (it is fine)


# Simulation
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlApplication import *  # noqa: F403 (it is fine)
from NtlPostEffectCamera import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobCharProxyDecoration import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlDepthAtmosphere import *  # noqa: F403 (it is fine)
from NtlSoftParticles import *  # noqa: F403 (it is fine)
from NtlDynamicShadows import *  # noqa: F403 (it is fine)

# Consider applying it according to Flags.

def Logic_ApplyNtlStorageUnit(pUnit, uiFlags) -> "bool":
    eType = pUnit.GetType()

    match eType:
        case eNTL_STORAGE_GRAPHIC:
            # This flag is not checked by eNTL_STRORAG_APPLY_ALL.
            if uiFlags & eNTL_STORAGE_APPLY_PRESENTATION_INITONCE:
                # 占쌔쏙옙占쏙옙 占쌔삼옙 占쏙옙占쏙옙

                nTextureLevel = pUnit.GetIntData( dSTORAGE_GRAPHIC_TEXTURE_LEVEL )
                uiTextureQualityFactor = 0 /* Default value */

                match nTextureLevel:
                    case 0:  # Set any value
                        uiTextureQualityFactor = 2
                        break
                    case 1:
                        uiTextureQualityFactor = 1
                        break
                    case 2:
                        uiTextureQualityFactor = 0
                        break
                    case _:
                        uiTextureQualityFactor = 0
                        break

                # Todo : Genuine variant
                if GetNtlPLOptionManager().GetTextureQuality() != uiTextureQualityFactor:
                    GetNtlPLOptionManager().SetTextureQuality( uiTextureQualityFactor )


            if uiFlags & eNTL_STORAGE_APPLY_PRESENTATION:
                # Hdr
                if pUnit.GetBoolData( dSTORAGE_GRAPHIC_SHADER_HDR ):
                    CNtlPostEffectCamera.SetPostEffectFilters(POST_EFFECT_FILTER_HDR)
                else:
                    CNtlPostEffectCamera.SetPostEffectFilters(POST_EFFECT_FILTER_NONE)

                # 占쏙옙占쏙옙 占시야거몌옙 ( 1lv : 200, 2lv : 300, 3lv : 400, 4lv : 512 )
                nTerrainRangeLevel = pUnit.GetIntData( dSTORAGE_GRAPHIC_TERRAIN_RANGE )
                fTerranRange = 512.
                match nTerrainRangeLevel:
                    case 0:
                        fTerranRange = 200.
                        break
                    case 1:
                        fTerranRange = 300.
                        break
                    case 2:
                        fTerranRange = 400.
                        break
                    case 3:
                        fTerranRange = 512.
                        break
                    case 4:
                        fTerranRange = 768.
                        break
                    case _:
                        fTerranRange = 512.
                        break
                if GetNtlPLOptionManager().GetTerrainFar() != fTerranRange:
                    GetNtlPLOptionManager().SetTerrainFar( fTerranRange )

                # �繰 �þ߰Ÿ� : 200, 300, 400, 512 )
                nObjectRangeLevel = pUnit.GetIntData( dSTORAGE_GRAPHIC_OBJECT_RANGE )
                fObjectRange = 512.
                match nObjectRangeLevel:
                    case 0:
                        fObjectRange = 200.
                        break
                    case 1:
                        fObjectRange = 300.
                        break
                    case 2:
                        fObjectRange = 400.
                        break
                    case 3:
                        fObjectRange = 512.
                        break
                    case 4:
                        fObjectRange = 768.
                        break
                    case _:
                        fObjectRange = 512.
                        break

                if GetNtlPLOptionManager().GetObjectFar() != fObjectRange:
                    GetNtlPLOptionManager().SetObjectFar( fObjectRange )


                # 占쏙옙占쏙옙 占쌓몌옙占쏙옙
                bTerrainShadow = pUnit.GetBoolData( dSTORAGE_GRAPHIC_TERRAIN_SHADOW )
                if GetNtlPLOptionManager().GetTerrainShadow() != bTerrainShadow:
                    GetNtlPLOptionManager().SetTerrainShadow( bTerrainShadow )

                # 占쏙옙 효占쏙옙
                bWaterEffect = pUnit.GetBoolData( dSTORAGE_GRAPHIC_WATER_EFFECT )
                if GetNtlPLOptionManager().GetWaterSpecular() != bWaterEffect:
                    GetNtlPLOptionManager().SetWaterSpecular( bWaterEffect )

                # 캐占쏙옙占쏙옙 占쏙옙占쌓뤄옙占싱듸옙 효占쏙옙
                # RwBool bCharacterUpgrade = pUnit->GetBoolData( dSTORAGE_GRAPHIC_CHARACTER_EFFECT );
                # CNtlPLCharacter::ToggleEMUVAni(bCharacterUpgrade);

                # 캐占쏙옙占쏙옙 占쌤곤옙占쏙옙
                bCharacterEdge = pUnit.GetBoolData( dSTORAGE_GRAPHIC_CHARACTER_EDGE )
                if bCharacterEdge:
                    CNtlPLCharacter.SetSkipEdge( False )
                else:
                    CNtlPLCharacter.SetSkipEdge( True )

                # Magic Detail Effect
                nMagicEffectLevel = pUnit.GetIntData( dSTORAGE_GRAPHIC_MAGIC_EFFECT )
                fParticleRatio = 1.
                bMesh = True
                bDecal = True
                match nMagicEffectLevel:
                    case 0:
                        fParticleRatio = 0.1
                        bMesh = False
                        bDecal = False
                        break
                    case 1:
                        fParticleRatio = 0.4
                        bMesh = True
                        bDecal = False
                        break
                    case 2:
                        fParticleRatio = 0.7
                        bMesh = True
                        bDecal = False
                        break
                    case 3:
                        fParticleRatio = 1.
                        bMesh = True
                        bDecal = True
                        break
                    case _:
                        fParticleRatio = 1.
                        bMesh = True
                        bDecal = True
                        break
                if CNtlInstanceEffect.GetLowSpecRatio() != fParticleRatio:
                    CNtlInstanceEffect.SetLowSpecRatio(fParticleRatio)

                if CNtlInstanceEffect.GetRenderMeshSystem() != bMesh:
                    CNtlInstanceEffect.SetRenderMeshSystem(bMesh)

                if CNtlInstanceEffect.GetRenderDecalSystem() != bDecal:
                    CNtlInstanceEffect.SetRenderDecalSystem(bDecal)

                # Weather effects
                nWeatherEffect = pUnit.GetIntData( dSTORAGE_GRAPHIC_WEATHER_EFFECT )
                uiWeatherLevel = 0
                match nWeatherEffect:
                    case 0:
                        uiWeatherLevel = 1
                        break
                    case 1:
                        uiWeatherLevel = 0
                        break
                    case _:
                        uiWeatherLevel = 0
                        break

                if GetNtlPLOptionManager().GetWeatherLevel() != uiWeatherLevel:
                    GetNtlPLOptionManager().SetWeatherLevel( uiWeatherLevel )

            if uiFlags & eNTL_STORAGE_APPLY_SIMULATION:
                #// 캐占쏙옙占쏙옙 占시야거몌옙 ( 20, 60, 100, 150 )
                #RwInt32 nCharacterRangeLevel = pUnit->GetIntData( dSTORAGE_GRAPHIC_CHARACTER_RANGE );
                #RwReal fCharacterRange = 150.f;
                #switch( nCharacterRangeLevel )
                #{
                #case 0: fCharacterRange = 20.f; break;
                #case 1: fCharacterRange = 60.f; break;
                #case 2: fCharacterRange = 100.f; break;
                #case 3: fCharacterRange = 150.f; break;
                #default: fCharacterRange = 150.f; break;
                #}
                #if( CNtlSobManager::GetOptionOutRange() != fCharacterRange )
                #	CNtlSobManager::SetOptionOutRange(fCharacterRange);

                # Character Shadow
                bCharacterShadow = pUnit.GetBoolData( dSTORAGE_GRAPHIC_CHARACTER_SHADOW )
                if CNtlSobCharDecorationProxy.m_bShadowRender != bCharacterShadow:
                    GetNtlSobManager().GameOptionShadowOnOff( bCharacterShadow )

            if uiFlags & eNTL_STORAGE_APPLY_CLIENT:
                # Window mode or full screen mode
                bFullScreen = CNtlApplication.GetInstance().IsFullScreen()
                bUserScreen = pUnit.GetBoolData( dSTORAGE_GRAPHIC_WINDOW_MODE )
                if bUserScreen and bFullScreen:
                    CNtlApplication.GetInstance().ToggleFullMode()
                elif not bUserScreen and not bFullScreen:
                    CNtlApplication.GetInstance().ToggleFullMode()

                # If you are in full screen mode after toggle, take resolution and apply.
                bFullScreen = CNtlApplication.GetInstance().IsFullScreen()
                nWidth = pUnit.GetIntData( dSTORAGE_GRAPHIC_SELECT_VIDEOWIDTH )
                nHeight = pUnit.GetIntData( dSTORAGE_GRAPHIC_SELECT_VIDEOHEIGHT )
                nDepth = pUnit.GetIntData( dSTORAGE_GRAPHIC_SELECT_VIDEODEPTH )


                # VideoMode
                #if( bFullScreen )
                #{
                if nWidth != CNtlApplication.GetInstance().GetUserWidth() or nHeight != CNtlApplication.GetInstance().GetUserHeight() or nDepth != CNtlApplication.GetInstance().GetBitDepth():
                    CNtlApplication.GetInstance().ChangeVideoMode( nWidth, nHeight, nDepth )
                # }

                # Gamma
                CNtlApplication.GetInstance().SetGammaRamp( pUnit.GetFloatData(dSTORAGE_GRAPHIC_GAMMA) )

                # FPS
                CNtlApplication.GetInstance().SetShowFps(pUnit.GetBoolData(dSTORAGE_GRAPHIC_SHOW_FPS))

                # FPS LIMIT
                CNtlApplication.GetInstance().SetFrameRate(pUnit.GetIntData(dSTORAGE_GRAPHIC_FPS))

                # VSync: applied by the next present
                CNtlApplication.GetInstance().SetVSync(pUnit.GetBoolData(dSTORAGE_GRAPHIC_VSYNC) ? True : False)

                # Anisotropic filtering for mipmapped textures (1 = off)
                RwD3D9SetTextureAnisotropy(RwUInt32(pUnit.GetIntData(dSTORAGE_GRAPHIC_ANISOTROPY)))

                # AA - rebuild the post-effect camera / switch filter on change.
                # Stored value: 1 = off, 2 = SSAA 2x, 3 = FXAA,
                # 4 = MSAA 2x, 5 = MSAA 4x, 6 = MSAA 8x
                nAAValue = pUnit.GetIntData( dSTORAGE_GRAPHIC_SSAA )
                if nAAValue < 1:
                    nAAValue = 1
                if nAAValue > 6:
                    nAAValue = 6
                pPECamera = CNtlPostEffectCamera.GetInstance()
                if pPECamera:
                    nAAMode = ( nAAValue == 3 ) ? 3 : ( nAAValue >= 4 ? nAAValue : 0 )
                    nSSAAScale = ( nAAValue == 2 ) ? 2 : 1

                    # Hardware MSAA level change - deferred: the device reset
                    # runs between frames (CNtlPostEffectCamera::FlushMSAALevel),
                    # never inside a begun scene.
                    uiTargetLevel = ( nAAValue >= 4 ) ? CNtlPostEffectCamera.GetMSAALevel() : 1
                    if CNtlPostEffectCamera.GetCurrentMSAALevel() != uiTargetLevel:
                        CNtlPostEffectCamera.RequestMSAALevel( uiTargetLevel )

                    if CNtlPostEffectCamera.GetAAMode() != nAAMode or CNtlPostEffectCamera.GetSSAAScale() != nSSAAScale:
                        CNtlPostEffectCamera.SetAAMode( nAAMode )
                        CNtlPostEffectCamera.SetSSAAScale( nSSAAScale )
                        pPECamera.ApplySSAA()

                # SM3 terrain (takes effect on the next frame).
                NtlSetTerrainShader( pUnit.GetBoolData( dSTORAGE_GRAPHIC_TERRAIN_SHADER ) != False, pUnit.GetBoolData( dSTORAGE_GRAPHIC_TERRAIN_FILTER ) != False, pUnit.GetBoolData( dSTORAGE_GRAPHIC_TERRAIN_RANGE_FOG ) != False, pUnit.GetIntData( dSTORAGE_GRAPHIC_TERRAIN_LIGHT ), pUnit.GetBoolData( dSTORAGE_GRAPHIC_TERRAIN_MACRO ) != False )
                # Screen bloom (takes effect on the next frame).
                CNtlPostEffectCamera.SetScreenBloom( pUnit.GetBoolData( dSTORAGE_GRAPHIC_BLOOM ), pUnit.GetIntData( dSTORAGE_GRAPHIC_BLOOM_STRENGTH ), pUnit.GetIntData( dSTORAGE_GRAPHIC_BLOOM_THRESHOLD ) )
                # Depth atmosphere (takes effect on the next frame).
                NtlDepthAtmosphere.SetOptions( pUnit.GetBoolData( dSTORAGE_GRAPHIC_ATMOSPHERE ) != False, pUnit.GetIntData( dSTORAGE_GRAPHIC_ATMOSPHERE_STRENGTH ) )

                # Soft particles (take effect on the next frame).
                NtlSoftParticles.SetOptions( pUnit.GetBoolData( dSTORAGE_GRAPHIC_SOFT_PARTICLES ) != False, pUnit.GetIntData( dSTORAGE_GRAPHIC_SOFT_PARTICLE_RANGE ) )
                # Dynamic sun shadows (take effect on the next frame).
                if True:  # scoped block (python does not have those, so here is an if)
                    shadowOptions: "SNtlDynamicShadowOptions" = None
                    shadowOptions.level = pUnit.GetIntData( dSTORAGE_GRAPHIC_DYNAMIC_SHADOWS )
                    shadowOptions.strength = pUnit.GetIntData( dSTORAGE_GRAPHIC_DYNAMIC_SHADOW_STRENGTH )
                    shadowOptions.objects = pUnit.GetBoolData( dSTORAGE_GRAPHIC_DYNAMIC_SHADOW_OBJECTS ) != False
                    shadowOptions.self = pUnit.GetBoolData( dSTORAGE_GRAPHIC_DYNAMIC_SHADOW_SELF ) != False
                    shadowOptions.soft = pUnit.GetBoolData( dSTORAGE_GRAPHIC_DYNAMIC_SHADOW_SOFT ) != False
                    shadowOptions.distance = pUnit.GetIntData( dSTORAGE_GRAPHIC_DYNAMIC_SHADOW_DISTANCE )
                    CNtlDynamicShadows.SetOptions( shadowOptions )
        break
        case eNTL_STORAGE_SOUND:
            if uiFlags & eNTL_STORAGE_APPLY_CLIENT:
                # Sound
                fMainVolume = pUnit.GetFloatData( dSTORAGE_SOUND_MAIN_VOLUME )
                fBGMVolume = pUnit.GetFloatData( dSTORAGE_SOUND_BACK_VOLUME )
                fSEVolume = pUnit.GetFloatData( dSTORAGE_SOUND_EFFECT_VOLUME )
                fENVVolume = pUnit.GetFloatData( dSTORAGE_SOUND_ENV_VOLUME )

                GetSoundManager().SetMasterVolume(fMainVolume)
                CNtlSLEventGenerator.GameChatOption( GAME_OPTION_MOVIE_VOLUME, (RwUInt8(fMainVolume * 100.)) )
                GetSoundManager().SetGroupVolume(CHANNEL_GROUP_BGM, fBGMVolume)
                GetSoundManager().SetGroupVolume(CHANNEL_GROUP_FLASH_MUSIC, fBGMVolume)
                GetSoundManager().SetGroupVolume(CHANNEL_GROUP_WEATHER_MUSIC, fBGMVolume)
                GetSoundManager().SetGroupVolume(CHANNEL_GROUP_AMBIENT_MUSIC, fBGMVolume)
                GetSoundManager().SetGroupVolume(CHANNEL_GROUP_JINGLE_MUSIC, fBGMVolume)
                GetSoundManager().SetGroupVolume(CHANNEL_GROUP_AVATAR_VOICE_SOUND, fSEVolume)
                GetSoundManager().SetGroupVolume(CHANNEL_GROUP_AVATAR_EFFECT_SOUND, fSEVolume)
                GetSoundManager().SetGroupVolume(CHANNEL_GROUP_VOICE_SOUND, fSEVolume)
                GetSoundManager().SetGroupVolume(CHANNEL_GROUP_EFFECT_SOUND, fSEVolume)
                GetSoundManager().SetGroupVolume(CHANNEL_GROUP_OBJECT_MUSIC, fENVVolume)
        break
        case eNTL_STORAGE_GAMEINFO:
            if uiFlags & eNTL_STORAGE_APPLY_PRESENTATION:
                # Scouter
                CNtlPLGlobal.m_bRenderScouter = pUnit.GetBoolData( dSTORAGE_GAMEINFO_SCOUTER_VISIBLE )
                # ItemDrop
                CNtlPLGlobal.m_bItemDropDisplay = pUnit.GetBoolData(dSTORAGE_GAMEINFO_ITEM_DROP)
        break
        case eNTL_STORAGE_ETC:
            if uiFlags & eNTL_STORAGE_APPLY_SIMULATION:
                if pUnit.GetBoolData( dSTORAGE_ETC_MOVEABLEWINDOW ):
                    CNtlSLEventGenerator.DialogEvent( TRM_DIALOG_DIALOG_MOVABLE )
                else:
                    CNtlSLEventGenerator.DialogEvent( TRM_DIALOG_DIALOG_DISMOVABLE )

                API_SetDoubleClickInterval( pUnit.GetFloatData( dSTORAGE_ETC_MOUSE_DASH ) )

            fFov = NTL_CAMERA_DEFAULT_FOV + pUnit.GetFloatData(dSTORAGE_ETC_MOUSE_FOV)
            if fFov > NTL_CAMERA_DEFAULT_FOV + NTL_CAMERA_FOV_MAX_BONUS:
                fFov = NTL_CAMERA_DEFAULT_FOV + NTL_CAMERA_FOV_MAX_BONUS

            GetNtlGameCameraManager().SetFov(fFov)

            GetNtlGameCameraManager().SetHeightRatioBonus(pUnit.GetFloatData(dSTORAGE_ETC_MOUSE_VIEW_POINT))
        break
        case eNTL_STORAGE_CHAT:
            if uiFlags & eNTL_STORAGE_APPLY_SIMULATION:
                CNtlSLEventGenerator.GameChatOption( OPTION_CHAT_INPUTMODE, pUnit.GetBoolData( dSTORAGE_CHAT_INPUTMODE ) )
                CNtlSLEventGenerator.GameChatOption( OPTION_CHAT_WINDOWLOCK, pUnit.GetBoolData( dSTORAGE_CHAT_WINDOW_LOCK ) )
                CNtlSLEventGenerator.GameChatOption(OPTION_CHAT_ADDEDWINDOW, pUnit.GetBoolData(dSTORAGE_CHAT_EXTEND_WINDOW), 1 )
                CNtlSLEventGenerator.GameChatOption(OPTION_CHAT_ADDEDWINDOW, pUnit.GetBoolData(dSTORAGE_CHAT_EXTEND2_WINDOW), 2)
                CNtlSLEventGenerator.GameChatOption( OPTION_CHAT_WINDOWOPACITY, pUnit.GetIntData( dSTORAGE_CHAT_WINDOW_OPACITY ) )

                CNtlSLEventGenerator.GameChatOption( OPTION_CHAT_NORMAL, 0, pUnit.GetBoolData( dSTORAGE_CHAT_BASIC_NORMAL ) )
                CNtlSLEventGenerator.GameChatOption( OPTION_CHAT_WISPHER, 0, pUnit.GetBoolData( dSTORAGE_CHAT_BASIC_WISPHER ) )
                CNtlSLEventGenerator.GameChatOption( OPTION_CHAT_PARTY, 0, pUnit.GetBoolData( dSTORAGE_CHAT_BASIC_PARTY ) )
                CNtlSLEventGenerator.GameChatOption(OPTION_CHAT_FIND_PARTY, 0, pUnit.GetBoolData(dSTORAGE_CHAT_BASIC_FIND_PARTY))
                CNtlSLEventGenerator.GameChatOption( OPTION_CHAT_GUILD, 0, pUnit.GetBoolData( dSTORAGE_CHAT_BASIC_GUILD ) )
                CNtlSLEventGenerator.GameChatOption( OPTION_CHAT_TRADE, 0, pUnit.GetBoolData( dSTORAGE_CHAT_BASIC_TRADE ) )
                CNtlSLEventGenerator.GameChatOption( OPTION_CHAT_SHOUT, 0, pUnit.GetBoolData( dSTORAGE_CHAT_BASIC_SHOUT ) )
                CNtlSLEventGenerator.GameChatOption( OPTION_CHAT_SYSTEM, 0, pUnit.GetBoolData( dSTORAGE_CHAT_BASIC_SYSTEM ) )

                CNtlSLEventGenerator.GameChatOption( OPTION_CHAT_NORMAL, 1, pUnit.GetBoolData( dSTORAGE_CHAT_EXTEND_NORMAL ) )
                CNtlSLEventGenerator.GameChatOption( OPTION_CHAT_WISPHER, 1, pUnit.GetBoolData( dSTORAGE_CHAT_EXTEND_WISPHER ) )
                CNtlSLEventGenerator.GameChatOption( OPTION_CHAT_PARTY, 1, pUnit.GetBoolData( dSTORAGE_CHAT_EXTEND_PARTY ) )
                CNtlSLEventGenerator.GameChatOption(OPTION_CHAT_FIND_PARTY, 1, pUnit.GetBoolData(dSTORAGE_CHAT_EXTEND_FIND_PARTY))
                CNtlSLEventGenerator.GameChatOption( OPTION_CHAT_GUILD, 1, pUnit.GetBoolData( dSTORAGE_CHAT_EXTEND_GUILD ) )
                CNtlSLEventGenerator.GameChatOption( OPTION_CHAT_TRADE, 1, pUnit.GetBoolData( dSTORAGE_CHAT_EXTEND_TRADE ) )
                CNtlSLEventGenerator.GameChatOption( OPTION_CHAT_SHOUT, 1, pUnit.GetBoolData( dSTORAGE_CHAT_EXTEND_SHOUT ) )
                CNtlSLEventGenerator.GameChatOption( OPTION_CHAT_SYSTEM, 1, pUnit.GetBoolData( dSTORAGE_CHAT_EXTEND_SYSTEM ) )

                CNtlSLEventGenerator.GameChatOption(OPTION_CHAT_NORMAL, 2, pUnit.GetBoolData(dSTORAGE_CHAT_EXTEND2_NORMAL))
                CNtlSLEventGenerator.GameChatOption(OPTION_CHAT_WISPHER, 2, pUnit.GetBoolData(dSTORAGE_CHAT_EXTEND2_WISPHER))
                CNtlSLEventGenerator.GameChatOption(OPTION_CHAT_PARTY, 2, pUnit.GetBoolData(dSTORAGE_CHAT_EXTEND2_PARTY))
                CNtlSLEventGenerator.GameChatOption(OPTION_CHAT_FIND_PARTY, 2, pUnit.GetBoolData(dSTORAGE_CHAT_EXTEND2_FIND_PARTY))
                CNtlSLEventGenerator.GameChatOption(OPTION_CHAT_GUILD, 2, pUnit.GetBoolData(dSTORAGE_CHAT_EXTEND2_GUILD))
                CNtlSLEventGenerator.GameChatOption(OPTION_CHAT_TRADE, 2, pUnit.GetBoolData(dSTORAGE_CHAT_EXTEND2_TRADE))
                CNtlSLEventGenerator.GameChatOption(OPTION_CHAT_SHOUT, 2, pUnit.GetBoolData(dSTORAGE_CHAT_EXTEND2_SHOUT))
                CNtlSLEventGenerator.GameChatOption(OPTION_CHAT_SYSTEM, 2, pUnit.GetBoolData(dSTORAGE_CHAT_EXTEND2_SYSTEM))

                # Chat Option占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙占싹띰옙.
                CNtlSLEventGenerator.GameChatOption( OPTION_CHAT_REFRESH, OPTION_CHAT_REFRESH )
        break
        case eNTL_STORAGE_EXTRAFILTER:
            if uiFlags:
                # First define global/static variables for each filter option
                bNormal = pUnit.GetBoolData(dSTORAGE_FILTER_RARITY_NORMAL)
                bSuperior = pUnit.GetBoolData(dSTORAGE_FILTER_RARITY_SUPERIOR)
                bExcellent = pUnit.GetBoolData(dSTORAGE_FILTER_RARITY_EXCELLENT)
                bRare = pUnit.GetBoolData(dSTORAGE_FILTER_RARITY_RARE)
                bLegendary = pUnit.GetBoolData(dSTORAGE_FILTER_RARITY_LEGENDARY)

                bStoneBlue = pUnit.GetBoolData(dSTORAGE_FILTER_STONE_BLUE)
                bStoneRed = pUnit.GetBoolData(dSTORAGE_FILTER_STONE_RED)
                bStoneGreen = pUnit.GetBoolData(dSTORAGE_FILTER_STONE_GREEN)
                bStonePurple = pUnit.GetBoolData(dSTORAGE_FILTER_STONE_PURPLE)
                bStoneWhite = pUnit.GetBoolData(dSTORAGE_FILTER_STONE_WHITE)
                bStoneADown = pUnit.GetBoolData(dSTORAGE_FILTER_STONE_ADOWN)
                bStoneWDown = pUnit.GetBoolData(dSTORAGE_FILTER_STONE_WDOWN)

                bMystery = pUnit.GetBoolData(dSTORAGE_FILTER_MYSTERYITEM)
                bConsumable = pUnit.GetBoolData(dSTORAGE_FILTER_CONSUMABLE)

                # Room to add more as needed
        break
        case eNTL_STORAGE_CHARACTER:
            if uiFlags & eNTL_STORAGE_APPLY_CLIENT:
                # 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占싱븝옙트
                CNtlSLEventGenerator.QuickSlotGuiMode( pUnit.GetBoolData( dSTORAGE_ETC_EX_QUICKSLOT1 ), pUnit.GetBoolData( dSTORAGE_ETC_EX_QUICKSLOT2 ) )
                CNtlSLEventGenerator.QuickSlotLockMode( pUnit.GetBoolData( dSTORAGE_ETC_QUICKSLOT_LOCK ) )
        break
        case eNTL_STORAGE_CHARACTER_SCOUTER:
            if uiFlags & eNTL_STORAGE_APPLY_CLIENT:
                CNtlSLEventGenerator.ScouterEvent(SCOUTER_EVENT_STATUS, True, pUnit.GetBoolData(dSTORAGE_CHARACTER_SCOUTER_ON))
        break
        case _:
            break

    return True
