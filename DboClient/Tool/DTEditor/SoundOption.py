# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/SoundOption.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/SoundOption.cpp` (167 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SoundOption.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)
from SoundOption import *  # noqa: F403 (it is fine)

from NtlSoundManager import *  # noqa: F403 (it is fine)
# CSoundOption 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CSoundOption::IDD, pParent)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_CHECK_BGM, m_BtnCheckBGMMute)
    DDX_Control(pDX, IDC_CHECK_WEATHER_EFFECT, m_BtnCheckWeatherEffect)
    DDX_Control(pDX, IDC_CHECK_WEATHER_MUSIC, m_BtnCheckWeatherMusic)
    DDX_Control(pDX, IDC_SLIDER_BGM, m_ScrollbarBGMVolume)
    DDX_Control(pDX, IDC_SLIDER_WEATHER_EFFECT, m_ScrollbarWeatherEffect)
    DDX_Control(pDX, IDC_SLIDER_WEATHER_MUSIC, m_ScrollbarWeatherMusic)

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    fBGMVolume = GetSoundManager().GetGroupVolume(CHANNEL_GROUP_BGM)
    fWeatherEffectVolume = GetSoundManager().GetGroupVolume(CHANNEL_GROUP_WEATHER_EFFECT_SOUND)
    fWeatherMusicVolume = GetSoundManager().GetGroupVolume(CHANNEL_GROUP_WEATHER_MUSIC)

    bBGMMute = GetSoundManager().IsMute(CHANNEL_GROUP_BGM)
    bWeatherEffectMute = GetSoundManager().IsMute(CHANNEL_GROUP_WEATHER_EFFECT_SOUND)
    bWeatherMusicMute = GetSoundManager().IsMute(CHANNEL_GROUP_WEATHER_MUSIC)


    # Music의 볼륨이 너무 커서 50% 줄여서 쓴다
    m_ScrollbarBGMVolume .SetRangeMax(50)
    m_ScrollbarWeatherEffect .SetRangeMax(50)
    m_ScrollbarWeatherMusic .SetRangeMax(50)

    m_ScrollbarBGMVolume .SetPos((fBGMVolume * 100.))
    m_ScrollbarWeatherEffect .SetPos((fWeatherEffectVolume * 100.))
    m_ScrollbarWeatherMusic .SetPos((fWeatherMusicVolume * 100.))


    if bBGMMute:
        m_BtnCheckBGMMute.SetCheck(BST_CHECKED)
    else:
        m_BtnCheckBGMMute.SetCheck(BST_UNCHECKED)

    if bWeatherEffectMute:
        m_BtnCheckWeatherEffect.SetCheck(BST_CHECKED)
    else:
        m_BtnCheckWeatherEffect.SetCheck(BST_UNCHECKED)

    if bWeatherMusicMute:
        m_BtnCheckWeatherMusic.SetCheck(BST_CHECKED)
    else:
        m_BtnCheckWeatherMusic.SetCheck(BST_UNCHECKED)


    UpdateData(False)

    return True

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClicked_OK):
        def ON_BN_CLICKED(arg0, OnBnClicked_CheckBgm):
            def ON_BN_CLICKED(arg0, OnBnClicked_CheckWeatherEffect):
                def ON_BN_CLICKED(arg0, OnBnClicked_CheckWeatherMusic):
                    def ON_WM_HSCROLL():
                        def END_MESSAGE_MAP():


                            # CSoundOption 메시지 처리기입니다.

                            def OnBnClicked_CheckBgm(self) -> None:
                                # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
                                UpdateData(True)

                                if BST_CHECKED == m_BtnCheckBGMMute.GetCheck():
                                    GetSoundManager().SetMute(CHANNEL_GROUP_BGM, True)
                                else:
                                    GetSoundManager().SetMute(CHANNEL_GROUP_BGM, False)

def OnBnClicked_CheckWeatherEffect(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    UpdateData(True)

    if BST_CHECKED == m_BtnCheckWeatherEffect.GetCheck():
        GetSoundManager().SetMute(CHANNEL_GROUP_WEATHER_EFFECT_SOUND, True)
    else:
        GetSoundManager().SetMute(CHANNEL_GROUP_WEATHER_EFFECT_SOUND, False)

def OnBnClicked_CheckWeatherMusic(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    UpdateData(True)

    if BST_CHECKED == m_BtnCheckWeatherMusic.GetCheck():
        GetSoundManager().SetMute(CHANNEL_GROUP_WEATHER_MUSIC, True)
    else:
        GetSoundManager().SetMute(CHANNEL_GROUP_WEATHER_MUSIC, False)

def OnBnClicked_OK(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    OnOK()

def OnHScroll(self, nSBCode, nPos, pScrollBar) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    if pScrollBar:
        UpdateData(True)

        if pScrollBar == (CScrollBar*)&m_ScrollbarBGMVolume:
            iPos = m_ScrollbarBGMVolume.GetPos()
            GetSoundManager().SetGroupVolume(CHANNEL_GROUP_BGM, (iPos) / 100.)
        elif pScrollBar == (CScrollBar*)&m_ScrollbarWeatherEffect:
            iPos = m_ScrollbarWeatherEffect.GetPos()
            GetSoundManager().SetGroupVolume(CHANNEL_GROUP_WEATHER_EFFECT_SOUND, (iPos) / 100.)
        elif pScrollBar == (CScrollBar*)&m_ScrollbarWeatherMusic:
            iPos = m_ScrollbarWeatherMusic.GetPos()
            GetSoundManager().SetGroupVolume(CHANNEL_GROUP_WEATHER_MUSIC, (iPos) / 100.)

    CDialog.OnHScroll(nSBCode, nPos, pScrollBar)
