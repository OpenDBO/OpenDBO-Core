# -*- coding: utf-8 -*-
"""
DboClient/Tool/Chaoz/ChaozDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/Chaoz/ChaozDlg.cpp` (429 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ChaozDlg.cpp : 구현 파일
#

from stdafx import *  # noqa: F403 (it is fine)
from Chaoz import *  # noqa: F403 (it is fine)
from ChaozDlg import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# 응용 프로그램 정보에 사용되는 CAboutDlg 대화 상자입니다.

class CAboutDlg(CDialog):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum307(IntEnum):
        IDD = IDD_ABOUTBOX

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    # 구현입니다.
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    def __init__(self, IDD):
        pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():


        # CChaozDlg 대화 상자




        def __init__(self, pParent=None*/):
            super().__init__()  # was a C++ initializer list: CDialog(CChaozDlg::IDD, pParent)
            m_hIcon = AfxGetApp().LoadIcon(IDR_MAINFRAME)

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_EDIT2, m_Edit_PitchRate)
    DDX_Control(pDX, IDC_COMBO1, m_Combo_Channel)
    DDX_Control(pDX, IDC_EDIT3, m_Edit_FileName)
    DDX_Control(pDX, IDC_EDIT4, m_Edit_SoundPosX)
    DDX_Control(pDX, IDC_EDIT5, m_Edit_SoundPosY)
    DDX_Control(pDX, IDC_EDIT6, m_Edit_SoundPosZ)
    DDX_Control(pDX, IDC_EDIT7, m_Edit_Min)
    DDX_Control(pDX, IDC_EDIT8, m_Edit_Max)
    DDX_Control(pDX, IDC_EDIT9, m_Edit_Volume)
    DDX_Control(pDX, IDC_CHECK1, m_CheckBox_Loop)
    DDX_Control(pDX, IDC_EDIT1, m_Static_Message)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SYSCOMMAND():
        def ON_WM_PAINT():
            def ON_WM_QUERYDRAGICON():
                #}}AFX_MSG_MAP
                def ON_BN_CLICKED(arg0, OnBnClickedButton_CheatPlayManyEffectSound):
                    def ON_BN_CLICKED(arg0, OnBnClickedButton_CheatPitchRate):
                        def ON_BN_CLICKED(arg0, OnBnClickedButton_OpenSound):
                            def ON_BN_CLICKED(arg0, OnBnClickedButton_PlaySound):
                                def ON_BN_CLICKED(arg0, OnBnClickedButton_StopSound):
                                    def END_MESSAGE_MAP():


                                        # CChaozDlg 메시지 처리기

                                        def OnInitDialog(self) -> "BOOL":
                                            CDialog.OnInitDialog()

                                            # 시스템 메뉴에 "정보..." 메뉴 항목을 추가합니다.

                                            # IDM_ABOUTBOX는 시스템 명령 범위에 있어야 합니다.
                                            ASSERT((IDM_ABOUTBOX & 0xFFF0) == IDM_ABOUTBOX)
                                            ASSERT(IDM_ABOUTBOX < 0xF000)

                                            pSysMenu = GetSystemMenu(False)
                                            if pSysMenu != None:
                                                strAboutMenu: "CString" = None
                                                strAboutMenu.LoadString(IDS_ABOUTBOX)
                                                if not strAboutMenu.IsEmpty():
                                                    pSysMenu.AppendMenu(MF_SEPARATOR)
                                                    pSysMenu.AppendMenu(MF_STRING, IDM_ABOUTBOX, strAboutMenu)

                                            # 이 대화 상자의 아이콘을 설정합니다. 응용 프로그램의 주 창이 대화 상자가 아닐 경우에는
                                            #  프레임워크가 이 작업을 자동으로 수행합니다.
                                            SetIcon(m_hIcon, True)  # 큰 아이콘을 설정합니다.
                                            SetIcon(m_hIcon, False)  # 작은 아이콘을 설정합니다.

                                            # TODO: 여기에 추가 초기화 작업을 추가합니다.

                                            m_Combo_Channel.AddString(_T("2D Sound"))
                                            m_Combo_Channel.AddString(_T("3D Sound"))

                                            m_Combo_Channel.SetCurSel(0)

                                            return True  # 포커스를 컨트롤에 설정하지 않으면 TRUE를 반환합니다.

def OnSysCommand(self, nID, lParam) -> None:
    if (nID & 0xFFF0) == IDM_ABOUTBOX:
        dlgAbout: "CAboutDlg" = None
        dlgAbout.DoModal()
    else:
        CDialog.OnSysCommand(nID, lParam)

# 대화 상자에 최소화 단추를 추가할 경우 아이콘을 그리려면
#  아래 코드가 필요합니다. 문서/뷰 모델을 사용하는 MFC 응용 프로그램의 경우에는
#  프레임워크에서 이 작업을 자동으로 수행합니다.

def OnPaint(self) -> None:
    if IsIconic():
        CPaintDC dc(self)  # 그리기를 위한 디바이스 컨텍스트

        SendMessage(WM_ICONERASEBKGND, WPARAM(dc.GetSafeHdc()), 0)

        # 클라이언트 사각형에서 아이콘을 가운데에 맞춥니다.
        cxIcon = GetSystemMetrics(SM_CXICON)
        cyIcon = GetSystemMetrics(SM_CYICON)
        rect: "CRect" = None
        GetClientRect(rect)
        x = (rect.Width() - cxIcon + 1) / 2
        y = (rect.Height() - cyIcon + 1) / 2

        # 아이콘을 그립니다.
        dc.DrawIcon(x, y, m_hIcon)
    else:
        CDialog.OnPaint()

# 사용자가 최소화된 창을 끄는 동안에 커서가 표시되도록 시스템에서
#  이 함수를 호출합니다.
def OnQueryDragIcon(self) -> "HCURSOR":
    return HCURSOR(m_hIcon)


def OnBnClickedButton_CheatPlayManyEffectSound(self) -> None:
    bPlay = False

    if bPlay:
        SendMessageToDBO("/stopmanysound")
    else:
        SendMessageToDBO("/playmanysound")

    bPlay = not bPlay

def OnBnClickedButton_CheatPitchRate(self) -> None:
    strText: "CString" = None
    fNumber: "float" = None

    m_Edit_PitchRate.GetWindowText(strText)
    fNumber = atof( strText.GetString() )
    if fNumber == 0:
        DisplayMessage( _T("Error! Wrong number") )
        return

    acBuffer = ""
    sprintf_s(acBuffer, 24, "/minmaxrate %f", fNumber)
    SendMessageToDBO(acBuffer)

def OnBnClickedButton_OpenSound(self) -> None:
    chCurDir = [None] * 1024  # was TCHAR[1024]
    GetCurrentDirectory(1024, chCurDir)

    CFileDialog LoadDlg( True, _T( "dtf" ), None, OFN_HIDEREADONLY | OFN_OVERWRITEPROMPT, _T( "All Files (*.*)|*.*||" ), None )

    if LoadDlg.DoModal() == IDOK:
        strFull = LoadDlg.GetPathName()
        acBuffer = ""
        pFindText = None

        sprintf_s(acBuffer, 1024, "%s", strFull.GetString())
        pFindText = strstr(acBuffer, "DBO_Resource\\sound\\")

        if pFindText:
            m_Edit_FileName.SetWindowText( pFindText + strlen("DBO_Resource\\sound\\") )
        else:
            DisplayMessage( _T("Error! Input file name under 'DBO_Resource\sound\' folder") )

    SetCurrentDirectory(chCurDir)

def OnBnClickedButton_PlaySound(self) -> None:
    iComboBoxChannel = m_Combo_Channel.GetCurSel()
    if iComboBoxChannel == LB_ERR:
        DisplayMessage( _T("Error! Input channel") )
        return

    # Dbo cleint에서 받아들이는 값은 1, 2이다
    iComboBoxChannel += 1

    strFileName: "CString" = None
    m_Edit_FileName.GetWindowText(strFileName)
    if strFileName.IsEmpty():
        DisplayMessage( _T("Error! Input file name under 'DBO_Resource\sound\' folder") )
        return

    acBuffer = ""
    if iComboBoxChannel == 0:
        sprintf_s(acBuffer, 128, "/playsound %d %s", iComboBoxChannel, strFileName.GetString())
        SendMessageToDBO(acBuffer)
        return


    CString strPosX, strPosY, strPosZ, strMin, strMax, strVolume, strLoop

    m_Edit_SoundPosX.GetWindowText(strPosX)
    m_Edit_SoundPosY.GetWindowText(strPosY)
    m_Edit_SoundPosZ.GetWindowText(strPosZ)
    m_Edit_Min.GetWindowText(strMin)
    m_Edit_Max.GetWindowText(strMax)
    m_Edit_Volume.GetWindowText(strVolume)
    m_CheckBox_Loop.GetWindowText(strLoop)

    # soundmanager의 play 함수의 디폴트 값으로 초기화 해두어
    # 툴에서 값을 입력받지 못했는지 여부를 판단하는 분기를 두기 않고
    # 한번에 메세지를 보낼 수 있도록 한다.
    fPosX = 0.
    fPosY = 0.
    fPosZ = 0.
    fMin = 10.
    fMax = 50.
    fVolume = 1.
    iLoop = 0
    fTemp: "float" = None

    if strPosX.IsEmpty():
        DisplayMessage( _T("Error! Input position x") )
        return
    else:
        fTemp = atof(strPosX.GetString())
        if fTemp == 0:
            DisplayMessage( _T("Error! Input position x") )
            return

        fPosX = fTemp


    if strPosY.IsEmpty():
        DisplayMessage( _T("Error! Input position y") )
        return
    else:
        fTemp = atof(strPosY.GetString())
        if fTemp == 0:
            DisplayMessage( _T("Error! Input position y") )
            return

        fPosY = fTemp

    if strPosZ.IsEmpty():
        DisplayMessage( _T("Error! Input position z") )
        return
    else:
        fTemp = atof(strPosZ.GetString())
        if fTemp == 0:
            DisplayMessage( _T("Error! Input position z") )
            return

        fPosZ = fTemp

    if strMin.IsEmpty():
        DisplayMessage( _T("Error! Input position z") )
        return
    else:
        fTemp = atof(strMin.GetString())
        if fTemp == 0:
            DisplayMessage( _T("Error! Input position z") )
            return

        fMin = fTemp

    if strMax.IsEmpty():
        DisplayMessage( _T("Error! Input min distance") )
        return
    else:
        fTemp = atof(strMax.GetString())
        if fTemp == 0:
            DisplayMessage( _T("Error! Input min distance") )
            return

        fMin = fTemp

    if strVolume.IsEmpty():
        DisplayMessage( _T("Error! Input volume") )
        return
    else:
        fTemp = atof(strVolume.GetString())
        if fTemp == 0:
            DisplayMessage( _T("Error! Input volume") )
            return

        fVolume = fTemp

    iLoop = m_CheckBox_Loop.GetCheck()

    sprintf_s(acBuffer, 128, "/playsound %d %s %f %f %f %d %f %f %f", iComboBoxChannel, strFileName.GetString(), fPosX, fPosY, fPosZ, iLoop, fVolume, fMin, fMax)
    SendMessageToDBO(acBuffer)

def OnBnClickedButton_StopSound(self) -> None:
    SendMessageToDBO("/stopsound")

def SendMessageToDBO(self, pMessage) -> "bool":
    hWnd = .FindWindow(None, _T("DragonBallOnline") )
    if hWnd == None:
        DisplayMessage( _T("Error! Dbo cleint is not operating") )
        return False

    cds: "COPYDATASTRUCT" = None
    acBuffer = ""

    cds.dwData = 0
    cds.cbData = strlen(pMessage)
    cds.lpData = pMessage

    .SendMessage(hWnd, WM_COPYDATA, hWnd, (LPARAM)&cds)

    DisplayMessage( _T("") )
    return True

def DisplayMessage(self, pText) -> None:
    m_Static_Message.SetWindowText(pText)
