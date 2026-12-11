# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlMovie/BandiVideo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlMovie/BandiVideo.h` (563 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////////////////////////
#/
#/			Bandi Video header definition - "BandiVideo.h"
#/
#/ @author
#/ @date     Tuesday, November 18, 2008  5:48:48 PM
#/
#/ Copyright(C) 2009 Bandisoft, All rights reserved.
#/
#//////////////////////////////////////////////////////////////////////////////////////////////////

# pragma once: Python only imports a module once, so this is now a feature

import windows  # surely this is on PyPI

# #ifndef ASSERT  (preprocessor? i barely know her)
from assert import *  # noqa: F403 (it is fine)
ASSERT = lambda x: assert(x)
# #endif

# #ifndef _INC_TCHAR
# #ifdef _UNICODE
_T = lambda x: L##x
# #else
_T = lambda x: x
# #endif
# #endif

# #ifndef PURE
PURE = = 0
# #endif

_BVL_MAKE_VER = lambda a,b,c,d: ((a<<24)+(b<<16)+(c<<8)+d)
BANDI_VIDEO_LIBRARY_VERSION = _BVL_MAKE_VER(1,1,0,5) // 1.1.0.5

#/e// Notification Messages
#/k// 占싱븝옙트 占쌩삼옙占쏙옙 NOTIFY 占쌨쏙옙占쏙옙
#/e// Use RegisterWindowMessage() function to register messages
#/k// RegisterWindowMessage()로 선언한후 사용한다.

WM_BVNOTIFY_EOF: "UINT" = None  # END OF FILE NOTIFICATION, WPARAM: BandiVideo * pBV
WM_BVNOTIFY_OPENED: "UINT" = None  #/k// OpenAsync() ȣ��� ���� ���� ��� �뺸, WPARAM: ���� ����(HRESULT) ///e// result of OpenAsync(), WPARAM: HRESULT value of OpenAsync()

#/e// definition of volume min, volume max
#/k// 占쏙옙占쏙옙 占쌍댐옙, 占쌍소곤옙
BVL_MIN_VOLUME = 0
BVL_MAX_VOLUME = 255


#/e// pixel type of video in movie file
#/k// 占싱뱄옙占쏙옙占쏙옙 占싫쇽옙 占쏙옙占쏙옙(타占쏙옙)
class BVL_PIXEL_FORMAT(IntEnum):
    BVLPF_X8R8G8B8 = auto()  #/e// use D3DFMT_X8R8G8B8 in D3D9	///k // D3DFMT_X8R8G8B8 사용
    BVLPF_A8R8G8B8 = auto()  #/e// use D3DFMT_A8R8G8B8 in D3D9	///k // D3DFMT_A8R8G8B8 사용
    BVLPF_R5G6B5 = auto()  #/e// use D3DFMT_R5G6B5 in D3D9	///k // D3DFMT_R5G6B5 사용

#/e// Options for Open() option
#/k// Open() 占쌉쇽옙 占심쇽옙
class BVL_OPEN_OPT(IntEnum):
    BVL_OPEN_OPT_NONE = auto()  #/k // 파일 열기만 하고 재생은 하지 않음	///e// Open only
    BVL_OPEN_OPT_AUTOPLAY = auto()  #/k // 파일 열기가 완료되면 자동 재생		///e// Open and play
    BVL_OPEN_OPT_AUTOPLAY_REPEAT = auto()  #/k // 파일 열기가 완료되면 자동 반복 재생	///e// Open and play repeatedly

#/e// Audio devide enumerations
#/k// ����� ��ġ ����
class BVL_AUDIO_DEVICE(IntEnum):
    BVL_AUDIO_DEVICE_NULL = auto()  #/e // disable audio track										///k // 음성재생 없음
    BVL_AUDIO_DEVICE_DSOUND = auto()  #/e // select Direct Sound to play audio track in video file	///k // DirectSound 를 이용하여 음성을 재생함


class BVL_CONTEXT_TYPE(IntEnum):
    BVL_CONTEXT_MEMORYBUFFER = auto()  #/k // 占쌨몌옙 占쏙옙占쌜울옙 占쏙옙占쏙옙 占쏙옙占쏙옙타占쏙옙 占쏙옙占쏙옙		///e// Use MemoryBuffer to decode video frame
    BVL_CONTEXT_DIRECTX9 = auto()  #/k // DX9 占쌔쏙옙처占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙타占쏙옙 占쏙옙占쏙옙			///e// Use DirectX 9.0 to decode video frame

#/e// Current status of Video player
#/k// 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙
class BVL_STATUS(IntEnum):
    BVL_STATUS_UNINITIALIZED = 0  #/k // ���� ���̺귯���� Create ���� ����								///e// Video library object is not initialized
    BVL_STATUS_CREATED = 1  #/k // ���� ���̺귯���� �����Ǿ����� ������ Open ������ �ʾ���			///e// Video library object is initialized but video file is not opened
    BVL_STATUS_STANDBY = 1  #/k // ���� ���̺귯���� �����Ǿ����� ������ Open ������ �ʾ���			///e// Video library object is initialized but video file is not opened
    BVL_STATUS_OPENED = auto()  #/k // ���� ���̺귯���� �����Ǿ��� ������ Open �Ǿ� ��������� ������	///e// Video library object is initialized and video file is opened
    BVL_STATUS_PLAYING = auto()  #/k // 비디오가 재생중임													///e// and video player is in playing.
    BVL_STATUS_PAUSED = auto()  #/k // 비디오가 재생중 정지된 상태임										///e// Video player is paused.
    BVL_STATUS_SEEKING = auto()  #/k // 占쏙옙占쏙옙占쏙옙 SEEKING 처占쏙옙占쏙옙 占싹곤옙 占쏙옙占쏙옙									///e// Video player is in seeking.

#/e// Video Information
#/k// 占쏙옙占쏙옙 占쏙옙占쏙옙
@dataclass  # was a struct
class BVLVideoInfo:
    self.Status: "BVL_STATUS" = None  #/k // 현재의 재생상태를 저장하고 있습니다.										///e// Current status of video player
    self.Format: "BVL_PIXEL_FORMAT" = None  #/k // ������ ��� ���̺귯������ �������� �������� ǥ�������� �����ϰ� �ֽ��ϴ�.	///e// Current surface type of video player
    self.Playflag: "BVL_OPEN_OPT" = None  #/k // 占시뤄옙占싱시울옙 占쏙옙占실댐옙 占심쇽옙占쏙옙 占쏙옙占쏙옙占싹곤옙 占쌍쏙옙占싹댐옙.								///e// Current playflag of video player

    self.width: "UINT" = None  #/k // 占쏙옙占쏙옙 Open 占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙크占썩를 占쏙옙占쏙옙占싹곤옙 占쌍쏙옙占싹댐옙.							///e// Width of video frame
    self.height: "UINT" = None  #/k // 占쏙옙占쏙옙 Open 占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙크占썩를 占쏙옙占쏙옙占싹곤옙 占쌍쏙옙占싹댐옙.							///e// Height of video frame

    self.ErrorFrames: "UINT" = None  #/k // ������ ��� ���̺귯������ ������ ���� �����Ӽ��� ��Ÿ���ϴ�.				///e// Total number of error frames
    self.CurrentPlayTime: "double" = None  #/k // 현재 재생이 되고있는 프레임의 시간정보를 나타냅니다.						///e// Timestamp of current frame in video player
    self.CurrentRenderTime: "double" = None  #/k // 가장최근에 제공된 프레임의 시간을 담고 있습니다.							///e// Timestamp of last presented frame
    self.TotalPlayTime: "double" = None  #/k // 현재 재생이 되고있는 동영상의 총 재생 시간을 초단위로 나타냅니다.			///e// Total duration of video file

LPGDIFRAME = struct IBVLMemoryBuffer LPBVLFRAME,
IDirect3DTexture9 = object  # forward declaration (python: "what is a forward declaration")

#/e// Buffer Class when using HBITMAP or DIB section
#/k// HBITMAP �̳� DIB�� �̿��� ��쿡 ����� ���� Ŭ����
@dataclass  # was a struct
class IBVLMemoryBuffer:
    virtual HBITMAP GetHBitmapconst PURE  #/k // IBVLMemoryBuffer占쏙옙 HBitmap占쏙옙 占쏙옙占쏙옙		///e// Get HBitmap of current video frame
    virtual BYTE* GetRasterBufferconst PURE  #/k // IBVLMemoryBuffer占쏙옙 占쌨몌옙占쌍소몌옙 占쏙옙占쏙옙	///e// Get memory address of current video frame


#/e// Video Source interface
#/k// 占쏙옙占쏙옙 占쌀쏙옙 占쏙옙占쏙옙占쏙옙占싱쏙옙
@dataclass  # was a struct
class IBandiVideoSource:
    # public:  (we are all consenting adults here)
    virtual INT Read(BYTE* pBuf, INT nBytesToRead) PURE
    virtual INT64 SetPosition(INT64 nPos) PURE
    virtual INT64 GetPosition() PURE
    virtual INT64 GetLength() PURE


#/e// Video Library interface
#/k// ���� ��� �������̽�
@dataclass  # was a struct
class IBandiVideo:
    # public:  (we are all consenting adults here)
    virtual HRESULT Create(HWND hWnd, LPVOID context=None, BVL_CONTEXT_TYPE contextType=BVL_CONTEXT_DIRECTX9) PURE
    virtual HRESULT Release() PURE
    virtual HRESULT Verify(LPCSTR szID, LPCSTR szKey) PURE
    virtual UINT GetVersion() PURE

    # synchronous
    virtual HRESULT Open(LPCWSTR szPathName, BVL_OPEN_OPT option, BVL_PIXEL_FORMAT format, BVL_AUDIO_DEVICE ad) PURE
    virtual HRESULT Open(LPCSTR szPathName, BVL_OPEN_OPT option, BVL_PIXEL_FORMAT format, BVL_AUDIO_DEVICE ad) PURE
    virtual HRESULT Open(IBandiVideoSource* pSource, BVL_OPEN_OPT option, BVL_PIXEL_FORMAT format, BVL_AUDIO_DEVICE ad) PURE
    virtual HRESULT Play(BOOL bRepeat) PURE
    virtual HRESULT Seek(double time) PURE
    virtual HRESULT StopPURE
    virtual HRESULT ClosePURE

    # asynchronous
    virtual HRESULT OpenAsync(LPCWSTR szPathName, BVL_OPEN_OPT option, BVL_PIXEL_FORMAT format, BVL_AUDIO_DEVICE ad) PURE
    virtual HRESULT OpenAsync(LPCSTR szPathName, BVL_OPEN_OPT option, BVL_PIXEL_FORMAT format, BVL_AUDIO_DEVICE ad) PURE
    virtual HRESULT OpenAsync(IBandiVideoSource* pSource, BVL_OPEN_OPT option, BVL_PIXEL_FORMAT format, BVL_AUDIO_DEVICE ad) PURE
    virtual HRESULT PlayAsync(BOOL bRepeat) PURE
    virtual HRESULT SeekAsync(double time) PURE
    virtual HRESULT StopAsyncPURE
    virtual HRESULT CloseAsyncPURE

    virtual HRESULT PausePURE
    virtual HRESULT ResumePURE
    virtual HRESULT SetVolume(UINT volume) PURE  # 0 ~ 255

    virtual HRESULT SetAlpha(UINT alpha) PURE
    virtual BOOL IsPlaying() PURE
    virtual LPVOID GetLastFramePURE
    virtual HRESULT GetLastFrame(void **ppRenderTarget) PURE
    virtual HRESULT GetVideoInfo(BVLVideoInfo info) PURE
    virtual HRESULT ReleaseLastFrame(void* pRenderTarget) PURE
    virtual BOOL CheckFramePURE
    virtual double FramesToTime(INT frames) PURE
    virtual INT TimeToFrames(double time) PURE
#////////////////////////////////////////////////////////////////////////////////////


_FACBV = 0x586
MAKE_BVHRESULT = lambda  code : MAKE_HRESULT( 1, _FACBV, code )
MAKE_BVSTATUS = lambda  code : MAKE_HRESULT( 0, _FACBV, code )

#//////////////////////////////////////////////////////////////////////////////////////////////////
#/
#/         utility class for create bandi video object
#/
#/ @date   Friday, Nov 20, 2008  01:05:13 PM
#/
#//////////////////////////////////////////////////////////////////////////////////////////////////

# #ifdef _WIN64
##	error Not implemented yet
# #ifdef _DEBUG
BANDIVIDEO_DLL_FILE_NAME = _T("BVL64_d.dll")
# #else
BANDIVIDEO_DLL_FILE_NAME = _T("BVL64.dll")
# #endif
BANDIVIDEO_RELEASE_DLL_FILE_NAME = _T("BVL64.dll")
# #else
# #ifdef _DEBUG
BANDIVIDEO_DLL_FILE_NAME = _T("BVL32_d.dll")
# #else
BANDIVIDEO_DLL_FILE_NAME = _T("BVL32.dll")
# #endif
BANDIVIDEO_RELEASE_DLL_FILE_NAME = _T("BVL32.dll")
# #endif
#/e// error code
#/k// 占쏙옙占쏙옙占쌘듸옙
BVERR_LOAD_LIBRARY_FAIL = MAKE_BVHRESULT(0x1020) ///k // LoadLibrary 占쌉쇽옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 ///e // Faild to LoadLibrary()
BVERR_ALREADY_CREATED = MAKE_BVHRESULT(0x1021) ///k // ���� ���̺귯���� �ν��Ͻ��� �̹� �����Ǿ��� ///e // Video library instance is already created
BVERR_GET_PROC_ADDRESS_FAIL = MAKE_BVHRESULT(0x1022) ///k // ���� ���̺귯���� CreateBandiVideo �Լ��� �ּҸ� ��µ� �����Ͽ��� ///e // Failed to get proc address of CreateBandiVideo()
BVERR_LIBRARY_NOT_LOADED = MAKE_BVHRESULT(0x1023) ///k // ���̺귯���� �ε���� �ʾ��� ///e // Video library is not loaded
BVERR_UNSUPPORTED_OS = MAKE_BVHRESULT(0x1024) ///k // 占쏙옙占쏙옙占쏙옙占쏙옙 占십댐옙 占쏘영체占쏙옙占쏙옙 ///e // Unsupported operating system
BVERR_INVALID_VERSION = MAKE_BVHRESULT(0x1025) ///k // ���� ���̺귯���� ����� DLL �� ������ �ȸ��� ///e // Mismatch DLL version and header file version
BVERR_OUT_OF_MEMORY = MAKE_BVHRESULT(0x1026) ///k // �޸𸮰� �����Ͽ� �������̺귯���� �ν��Ͻ��� �����Ҽ� ���� ///e // Out of memory to create video library instance
BVERR_FAILED = MAKE_BVHRESULT(0x1027) ///k // 占쌉쇽옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 처占쏙옙占싹는듸옙 占쏙옙占쏙옙占싹울옙占쏙옙 ///e // Failed to appropriate operatio
BVERR_NOT_INITIALIZED = MAKE_BVHRESULT(0x1028) ///k // 초기화 되지 않은 함수를 사용하였음 ///e // Uninitialied function is used
BVERR_TIMEOUT = MAKE_BVHRESULT(0x1029) ///k // 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 占싻댐옙占쏙옙 占쏙옙占쏙옙占쏙옙 占시곤옙占쏙옙 占십곤옙占싹울옙占쏙옙 ///e // Timeout in video playing
BVERR_NOT_ENOUGH_DATA = MAKE_BVHRESULT(0x102a) ///k // 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 占싻댐옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싶몌옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 ///e // Timeout in video file reading
BVERR_NULL_PTR = MAKE_BVHRESULT(0x102b) ///k // 占쏙옙占쌘뤄옙 None 占쏙옙占쌘곤옙 占쏙옙占쌉되억옙占쏙옙 ///e // unsupported None pointer is in parameter
BVERR_INIT = MAKE_BVHRESULT(0x102c) ///k // 占십깍옙화占쏙옙 占쏙옙占쏙옙占싹울옙占쏙옙 ///e // failed to initialize video library
BVERR_SYNC = MAKE_BVHRESULT(0x102d) ///k // AVSYNC占쏙옙 占쏙옙占쌩는듸옙 占쏙옙占쏙옙占싹울옙占쏙옙 ///e // Failed to sync audio and video
BVERR_NOT_ENOUGH_BUFFER = MAKE_BVHRESULT(0x102e) ///k // 占쏙옙占쏙옙 占싻깍옙 占쏙옙占쌜몌옙 占쏙옙占쏙옙占싹는듸옙 占쏙옙占쏙옙占싹울옙占쏙옙 ///e // Failed to create file read buffer
BVERR_END_OF_STREAM = MAKE_BVHRESULT(0x102f) ///k // 파일의 끝까지 재생하였음 ///e // End of stream
BVERR_OPEN_FAILED = MAKE_BVHRESULT(0x1030) ///k // 占쏙옙占쏙옙占쏙옙 占쏙옙占신놂옙 占쏙옙占쏙옙占쏙옙占쏙옙 占십댐옙 占쏙옙占쏙옙占싱놂옙 占쏙옙占쏙옙占쏙옙 ///e // Unsupported file or not exist
BVERR_ALLOC = MAKE_BVHRESULT(0x1031) ///k // 占쌨모리몌옙 占쌀댐옙占싹기가 占쏙옙占쏙옙占싹울옙占쏙옙 ///e // Failed to create memory buffer
BVERR_INVALID_STREAM = MAKE_BVHRESULT(0x1032) ///k // 재생파일의 형식이 다름 ///e // Invalid stream in video file
BVERR_UNSUPPORTED = MAKE_BVHRESULT(0x1033) ///k // 占쏙옙占쏙옙占쏙옙占쏙옙占십댐옙 占쏙옙占쏙옙占쏙옙 ///e // Unsupported file
BVERR_NOT_IMPLEMENTED = MAKE_BVHRESULT(0x1034) ///k // 아직 구현되지 않은 기능임 ///e // Unsupported function
BVERR_INVALID_PARAMS = MAKE_BVHRESULT(0x1035) ///k // 잘못된 파라메터 ///e // Invalid parameter
BVERR_ALREADY_PLAYING = MAKE_BVHRESULT(0x1037) ///k // 占쏙옙占쏙옙 占싱뱄옙 占시뤄옙占쏙옙 占쏙옙占쏙옙 ///e // video library is in playing
BVERR_NOT_OPENED = MAKE_BVHRESULT(0x1038) ///k // Open 되지 않은 파일에서 재생시도 ///e // Unopened video file
BVERR_CREATE_FAILED = MAKE_BVHRESULT(0x1039) ///k // Create함수가 제대로 종료되지 않음 ///e // Create function is not completed
BVERR_ASYNCQUEUE_FULL = MAKE_BVHRESULT(0x103a) ///k // ASYNC 占쏙옙占쏙옙큐占쏙옙 占쏙옙占쏙옙占쏙옙 ///e // Async operation queue is full
BVERR_UNSUPPORTED_V_CODEC = MAKE_BVHRESULT(0x103b) ///k // 占쏙옙占쏙옙占쏙옙占쏙옙 占십댐옙 占쏙옙占쏙옙 占쌘듸옙 ///e // Unsupported video codec.
BVERR_UNSUPPORTED_A_CODEC = MAKE_BVHRESULT(0x103c) ///k // 지원되지 않는 오디오 코덱 ///e // Unsupported audio codec.

BVL_OK = S_OK
BVWRN_INVALID_STREAM = MAKE_BVSTATUS(0x0001) ///k // 스트림을 읽는도중 에러가 발생하였으나 재생은 가능함 ///e // Video file has an error but playing is possible.
BVWRN_REPOSITION_INPROGRESS = MAKE_BVSTATUS(0x0002) ///k // 占쏙옙트占쏙옙 Seeking占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 ///e // Seeking is in progress
BVWRN_INFO_NOT_READY = MAKE_BVSTATUS(0x0003) ///k // 오디오/ 비디오 정보를 얻을수 없음 ///e // Cannot obtain A/V information

# typedef HRESULT (*LPCREATEBANDIVIDEO)(DWORD version,void **p)

#//////////////////////////////////////////////////////////////////////////////////////////////////
#/         utility class for load library and create instance for video library
#/ @param
#/ @return
#/ @date   Wed, Nov 20, 2008  1:48:15 PM
#//////////////////////////////////////////////////////////////////////////////////////////////////
class CBandiVideoLibrary(IBandiVideo):

    def __init__(self):
        m_hDll = None
        m_pCreateBandiVideo = None
        m_pBVL = None

    def __del__(self):
        DestroyLibrary()

    #/e// Initialize
    #/k// ���̺귯�� �ʱ�ȭ

    def InitLibrary(self, szDllPathName) -> "HRESULT":
        if m_hDll:
            ASSERT(0)
            return BVERR_ALREADY_CREATED

        # check os version
        osv: "OSVERSIONINFO" = None
        osv.dwOSVersionInfoSize = len(OSVERSIONINFO)
        if GetVersionEx(osv)==False or osv.dwPlatformId <=VER_PLATFORM_WIN32_WINDOWS:
            return BVERR_UNSUPPORTED_OS

        #/e	// Load DLL
        #/k	// DLL 占싸듸옙
        m_hDll = LoadLibrary(szDllPathName)
        if m_hDll==None:
            m_hDll = LoadLibrary(BANDIVIDEO_RELEASE_DLL_FILE_NAME)
            if m_hDll==None:
                ASSERT(0)
                return BVERR_LOAD_LIBRARY_FAIL

        m_pCreateBandiVideo = GetProcAddress(m_hDll, "CreateBandiVideo")

        if m_pCreateBandiVideo==None:
            ASSERT(0)
            FreeLibrary(m_hDll)
            m_hDll = None
            return BVERR_GET_PROC_ADDRESS_FAIL

        #/e	// Create internal object
        #/k	// 占쏙옙占쏙옙 占쏙옙체 占쏙옙占쏙옙
        return CreateBandiVideo(m_pBVL)

    #/e	// Release Library and Unload
    #/k	// ���̺귯�� ����
    def DestroyLibrary(self) -> None:
        if m_pBVL:
            m_pBVL.Release()
        m_pBVL = None

        m_pCreateBandiVideo = None
        if m_hDll:
            FreeLibrary(m_hDll)
        m_hDll = None

    def IsLibraryLoaded(self) -> "BOOL":
        return m_pCreateBandiVideo ? True : False

    def IsCreated(self) -> "BOOL":
        return m_pBVL ? True : False

    #/e //
    #/e // IBandiVideo object create function
    #/e // Except for several instances to create, please do not call this function directly.

    #/k // IBandiVideo 占쏙옙체 占쏙옙占쏙옙占쌉쇽옙
    #/k // �������� �ν��Ͻ��� �����ϴ� ��츦 �����ϰ��� �� �Լ��� ���� ȣ������
    #/k // 占쏙옙占시깍옙 占쌕띰옙占싹댐옙.

    def CreateBandiVideo(self, pBVL) -> "HRESULT":
        hr: "HRESULT" = None

        #/e // Check if library is initialized
        #/k // ���̺귯�� �ʱ�ȭ �˻�

        if m_pCreateBandiVideo==None:
            ASSERT(0)
            return BVERR_LIBRARY_NOT_LOADED

        #/e // Create Bandi Video Library object
        #/k // ���� �����ü ����

        hr = m_pCreateBandiVideo(BANDI_VIDEO_LIBRARY_VERSION, (void**)&pBVL)
        if FAILED(hr):
            ASSERT(0)
            return hr

        return BVL_OK

      # IBandiVideo
    def Create(self, hWnd, context=None, contextType=BVL_CONTEXT_DIRECTX9) -> "HRESULT":
        if m_pBVL==None:
            hr: "HRESULT" = None
            hr=CreateBandiVideo(m_pBVL)
            ASSERT(m_pBVL)
        return m_pBVL.Create(hWnd, context, contextType)

    def Release(self) -> "HRESULT":
        #ASSERT(m_pBVL);
        hr = S_OK
        if m_pBVL:
            hr=m_pBVL.Release()
        m_pBVL = None
        return hr

    def Verify(self, szID, szKey) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.Verify(szID, szKey)

    def GetVersion(self) -> "UINT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.GetVersion()

    def Open(self, szPathName, option=BVL_OPEN_OPT_NONE, format=BVLPF_X8R8G8B8, ad=BVL_AUDIO_DEVICE_DSOUND) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.Open(szPathName,option, format,ad)

    def Open(self, szPathName, option=BVL_OPEN_OPT_NONE, format=BVLPF_X8R8G8B8, ad=BVL_AUDIO_DEVICE_DSOUND) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.Open(szPathName,option, format,ad)

    def Open(self, pSource, option=BVL_OPEN_OPT_NONE, format=BVLPF_X8R8G8B8, ad=BVL_AUDIO_DEVICE_DSOUND) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.Open(pSource,option, format,ad)


    def Play(self, bRepeat=False) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.Play(bRepeat)

    def Seek(self, time) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.Seek(time)

    def Stop(self) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.Stop()

    def Close(self) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.Close()

    def OpenAsync(self, szPathName, option=BVL_OPEN_OPT_NONE, format=BVLPF_X8R8G8B8, ad=BVL_AUDIO_DEVICE_DSOUND) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.OpenAsync(szPathName, option,format,ad )
    def OpenAsync(self, szPathName, option=BVL_OPEN_OPT_NONE, format=BVLPF_X8R8G8B8, ad=BVL_AUDIO_DEVICE_DSOUND) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.OpenAsync(szPathName, option,format,ad )
    def OpenAsync(self, pSource, option=BVL_OPEN_OPT_NONE, format=BVLPF_X8R8G8B8, ad=BVL_AUDIO_DEVICE_DSOUND) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.OpenAsync(pSource, option,format,ad )
    def PlayAsync(self, bRepeat=False) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.PlayAsync(bRepeat)
    def SeekAsync(self, time) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.SeekAsync(time)
    def StopAsync(self) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.StopAsync()
    def CloseAsync(self) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.CloseAsync()

    def Pause(self) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.Pause()
    def Resume(self) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.Resume()
    def SetVolume(self, volume) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.SetVolume(volume)

    def SetAlpha(self, alpha) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.SetAlpha(alpha)
    def IsPlaying(self) -> "BOOL":
        if m_pBVL==None:
            ASSERT(0)
            return False
        return m_pBVL.IsPlaying()
    def GetLastFrame(self) -> "LPVOID":
        if m_pBVL==None:
            ASSERT(0)
            return None
        return m_pBVL.GetLastFrame()
    def GetLastFrame(self, ppRenderTarget) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.GetLastFrame(ppRenderTarget)
    def GetVideoInfo(self, info) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.GetVideoInfo(info)
    def ReleaseLastFrame(self, pRenderTarget) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.ReleaseLastFrame(pRenderTarget)
    def CheckFrame(self) -> "BOOL":
        if m_pBVL==None:
            return False
        return m_pBVL.CheckFrame()
    def FramesToTime(self, frames) -> "double":
        if m_pBVL==None:
            return False
        return m_pBVL.FramesToTime(frames)
    def TimeToFrames(self, time) -> "INT":
        if m_pBVL==None:
            return False
        return m_pBVL.TimeToFrames(time)


    #/e	// type casting helper function
    #/k	// GetLastFrame 함수를 인자에따라 다른 함수가 호출되게 함
    def GetLastFrame(self, ppRenderTarget) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.GetLastFrame(ppRenderTarget)
    def GetLastFrame(self, ppRenderTarget) -> "HRESULT":
        if m_pBVL==None:
            ASSERT(0)
            return E_FAIL
        return m_pBVL.GetLastFrame(ppRenderTarget)



    self.m_hDll: "HMODULE" = None
    self.m_pCreateBandiVideo: "LPCREATEBANDIVIDEO" = None
    self.m_pBVL: "IBandiVideo" = None
