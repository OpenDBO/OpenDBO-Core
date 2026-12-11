# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSoundManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSoundManager.h` (206 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSoundManaager.h
# Author		: Hong SungBock
# Copyright		: (占쏙옙)NTL
# Date			: 2006. 7. 11
# Abstract		: Ntl Sound Manager by Singleton
#
# Desc: Background music is usually played only one song and is converted to another background music
# The previous background music is Fade Out and the new background music is Fade In
# do.
#
# FMOD uses the left hand coordinate system.
#
# In fmod, the volume is a float value between 0.0 and 1.0. Entered volume value
# fVolume <0.0 fVolume = 0.0
# fVolume> 1.0 fVolume = 1.0
#
# FMOD :: sound has information about the sound source.
# FMOD :: Channel has current play information of sound source.
#
# The isPlaying function is called to see if the sound has finished playing.
# In FMOD, compare the length of the entire sound with the offset of the sound currently playing.
# , The current offset of the finished sound is 0
# I can not figure it out.
#
# Background music is read in stream format and background loading
# When background music is in Loop mode When you play another background music
# The Loop mode argument to the Play (..) function does not apply.
# If you have PostMusic when background music changes, you can change PostMusic status
# To apply to new background music SetBackgroundMusicLoop ()
# Should be called.
#
# SoundManager interface for sounding situations
# Control directly from the Sound Layer via event handlers rather than stretching
# lets do it

# pragma once: Python only imports a module once, so this is now a feature

from NtlSoundMessage import *  # noqa: F403 (it is fine)
from NtlSoundDefines import *  # noqa: F403 (it is fine)

# #pragma comment(lib, "fmod.lib")


CNtlChannelGroup = object  # forward declaration (python: "what is a forward declaration")
CNtlSoundDSP = object  # forward declaration (python: "what is a forward declaration")
CNtlSound = object  # forward declaration (python: "what is a forward declaration")
CNtlSoundSubSystem = object  # forward declaration (python: "what is a forward declaration")

class CNtlSoundManager:
    # protected:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, soundManager): ...

    # public:  (we are all consenting adults here)
    def __del__(self): ...

    def GetInstance(self) -> "CNtlSoundManager": ...

    def IsUsableSound(self) -> "RwBool": ...


    # System

    #/< FMOD System 占십깍옙화, Channel Group 占십깍옙화
    #/< fDopplerScale : 반향( 음원의 이동 속도, 소리를 듣는 주체의 이동 속도에 따른 음파의 변화)
    #/< fDistanceFactor : �Ҹ��� �鸮�� ������ ����(ex : 1����, 1��Ƽ)
    #/< fRollOffScale : 占쏙옙占쏙옙(占신몌옙占쏙옙 占쏙옙占쏙옙 占쌀뤄옙占쏙옙 크占쏙옙 占쏙옙占쏙옙
    def Init(self, pcPath, fMasterVolume=1.0, fDopplerScale=1.0, fDistacneFactor=1.0, fRollOffScale=1.0) -> None: ...

    def Reset(self) -> None: ...
    def Release(self) -> None: ...  #/< FMOD 占시쏙옙占쏙옙 Shut down

    def SetListenerPosition(self, fXPos, fYPos, fZPos) -> None: ...  #/< Lister 3D 占쏙옙치 占쏙옙占쏙옙

    def SetListenerPosition(self, fXPos, fYPos, fZPos, fXFoward, fYFoward, fZFoward, fXUp, fYUp, fZUp) -> None: ...

    def Play(self, pParameta) -> "int": ...

    def ReplayEnvironmentSound(self, pSound) -> "int": ...  #/< 占쏙옙占쏙옙占쏙옙트 占쏙옙占쏙옙 占쌕쏙옙 占시뤄옙占쏙옙 占싼댐옙.(占쌘듸옙占쏙옙 占쌕뀐옙占쏙옙 占십는댐옙)
    def Replay(self, pSound) -> "int": ...  #/< ������ �÷��̵ǰ� �ִ� ���带 �ٽ� �÷����Ѵ�.

    def Update(self, fElapsed) -> None: ...  #/< 占쏙옙 ChannelGroup Update占쏙옙 FMOD::System->update()

    # typedef void (F_CALL* FMOD_DEBUG_CALLBACK)(FMOD_DEBUG_FLAGS flags, const char* file, int line, const char* function, const char* message)


    #////////////////////////////////////////////////////////////////////////
    #				 Master Group
    #////////////////////////////////////////////////////////////////////////

    def GetPlayingChannels(self) -> "int": ...  #/< 占쏙옙占쏙옙 占쏙옙占쌍되곤옙 sound channel占쏙옙 占쏙옙占쏙옙

    #/< 占쏙옙占쏙옙
    def SetMasterVolume(self, fVolume) -> None: ...
    def GetMasterVolume(self) -> "float": ...

    # 효占쏙옙 占쏙옙占쏙옙
    def SetMasterEffect(self, eType) -> None: ...
    def ReleaseMasterEffect(self, eType) -> None: ...

    def SetMute(self, bMute) -> None: ...  #/< 占쏙옙체 占쏙옙占쏙옙占쏙옙 Mute 占쏙옙占쏙옙


    #////////////////////////////////////////////////////////////////////////
    #				 Channel Group
    #////////////////////////////////////////////////////////////////////////

    def StopGroup(self, iChannelGroup) -> None: ...  #/< 채占쏙옙 占쌓뤄옙 占쏙옙체占쏙옙 占쏙각 Release 占쏙옙킨占쏙옙.

    def GetChannelGroup(self, iChannelGroup) -> "CNtlChannelGroup": ...
    def GetGroupName(self, iChannelGroup) -> "char": ...

    def SetGroupVolume(self, iChannelGroup, fVolume) -> None: ...  #/< ChannelGroup占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙
    def GetGroupVolume(self, iChannelGroup) -> "float": ...  #/< ChannelGroup占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙환占싼댐옙

    # 효占쏙옙 占쏙옙占쏙옙
    def SetGroupEffect(self, iChannelGroup, eType) -> None: ...
    def ReleaseGroupEffect(self, iChannelGroup, eType) -> None: ...

    def SetMute(self, iChannelGroup, bMute) -> None: ...  #/< ChannelGroup占쏙옙 활占쏙옙화占쏙옙 占쏙옙占쏙옙 t : 占쏙옙占쏙옙, f : 占싼깍옙

    def SetProhibition(self, iChannelGroup, bProhibition) -> None: ...
    def IsProhibition(self, iChannelGroup) -> "RwBool": ...

    def SetValidGroupRange(self, iChannelGroup, fRange) -> None: ...  #/< ä�� �׷캰 ���� ������ �Ÿ��� �����Ѵ�.
    def GetValidGroupRange(self, iChannelGroup) -> "float": ...  #/< ä�� �׷캰 ���� ������ �Ÿ��� �˾ƺ���.

    def FadeIn(self, iGroup, fDestVolume, ulTime) -> None: ...
    #/< fVolume�� ���� �������� ũ�ų� ulTime�� 0 ���ϸ� ������� �ʴ´�

    def FadeOut(self, iGroup, fDestVolume, ulTime) -> None: ...
    #/< fVolume�� ���� �������� �۰ų� ulTime�� 0 ���ϸ� ������� �ʴ´�

    def IsMute(self, iChannelGroup) -> "bool": ...


    #////////////////////////////////////////////////////////////////////////
    #				 Channel
    #////////////////////////////////////////////////////////////////////////

    def Stop(self, rHandle) -> None: ...  #/< ���带 Release ��Ų��.
    def SetSoundPosition(self, hHandle, fPosX, fPosY, fPosZ) -> "int": ...  #/< 채占쏙옙占쏙옙 3D 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙치占쏙옙 占싱듸옙占쏙옙킨占쏙옙.

    def GetSoundName(self, hHandle) -> "char": ...  #/< 占쏙옙占쏙옙占쏙옙 占싱몌옙占쏙옙 占쏙옙환占싼댐옙

    def SetChannelVolume(self, hHandle, fVolume) -> None: ...  #/< Channel占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙
    def GetChannelVolume(self, hHandle) -> "float": ...  #/< Channel占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙환占싼댐옙

    # 효占쏙옙 占쏙옙占쏙옙
    def SetChannelEffect(self, hHandle, eType) -> None: ...
    def ReleaseChannelEffect(self, hHandle, eType) -> None: ...

    def SetMinMaxDistance(self, hHandle, fMinDistance, fMaxDistance) -> None: ...
    def GetMinMaxDistance(self, hHandle, fMinDistance, fMaxDistance) -> None: ...

    def FadeIn(self, hHandle, fDestVolume, ulTime) -> None: ...
    #/< fVolume�� ���� �������� ũ�ų� ulTime�� 0 ���ϸ� ������� �ʴ´�

    def FadeOut(self, hHandle, fDestVolume, ulTime) -> None: ...
    #/< fVolume�� ���� �������� �۰ų� ulTime�� 0 ���ϸ� ������� �ʴ´�

    def GetSound(self, hHandle) -> "CNtlSound": ...  #/< 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙환占싼댐옙.

    # protected:  (we are all consenting adults here)
    def CreateChannelGroups(self) -> None: ...  #/< Channel Group 占쏙옙 占십깍옙화占싼댐옙

    def CanPlay(self, iChannelGroups, pcName, fPosX, fPosY, fPosZ) -> "int": ...

    def CanPlay(self, pParameta) -> "int": ...

    def IsValidGroupRange(self, iChannelGroup, fPosX, fPosY, fPosZ) -> "bool": ...
    #/< ä�� �׷캰 ������ �� �ִ� �������� �������� �˻�

    def LengthFromListenerToSound(self, fPosX, fPosY, fPosZ) -> "float": ...
    def IsExistGroup(self, iGroup) -> "bool": ...  #/< true : 占싯맞댐옙 Group index, false : 占쏙옙占쏙옙占쏙옙占쏙옙 占십댐옙 占쌓뤄옙 index


    # protected:  (we are all consenting adults here)
    self.m_pMasterChannelGroup: "FMOD.ChannelGroup" = None  #/< Top Channel Group of Ntl Sound
    self.m_apChannelGroup = [None] * NUM_CHANNEL_GROUP  # was CNtlChannelGroup[NUM_CHANNEL_GROUP]  #/< Ntl Channel Group
    self.m_pMasterDSP: "CNtlSoundDSP" = None

    self.m_pSubSystem: "CNtlSoundSubSystem" = None

    # private:  (we are all consenting adults here)
    dict m_mapMasterDSP
    dict> m_mapGroupDSP

    # #ifdef _DEBUG  (preprocessor? i barely know her)
    self.m_iDebugFlag: "int" = None  #/< crtdbg占쏙옙
    # #endif

def GetSoundManager() -> "CNtlSoundManager":
    return CNtlSoundManager.GetInstance()
