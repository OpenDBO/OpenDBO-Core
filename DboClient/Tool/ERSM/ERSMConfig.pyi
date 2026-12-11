# -*- coding: utf-8 -*-
"""
DboClient/Tool/ERSM/ERSMConfig.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ERSM/ERSMConfig.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from NtlXMLDoc import *  # noqa: F403 (it is fine)
def NCDeclareSGT(arg0): ...

#
# \ingroup ERSManager
# \brief ERSMan의 Config 파일(XML)로부터 설정값을 읽어오는 클래스
# \date 2007-01-26
# \author agebreak
class ERSMConfig(CNtlXMLDoc):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def ReadConfig(self, strFileName) -> "bool": ...  #/< Config 파일로부터 정보를 읽어 온다.

    # Get Methods
    def GetERSFolder(self) -> "str":
        return m_strERSFolder
    def GetRunTime(self) -> "int":
        return m_nRunTime
    def GetSMTPServerIP(self) -> "str":
        return m_strSMTPServerIP
    def GetSMTPServerID(self) -> "str":
        return m_strSMTPID
    def GetSMTPPass(self) -> "str":
        return m_strSMTPPass
    def GetSMTPRunTime(self) -> "int":
        return m_nSMTPRunTime

    # protected:  (we are all consenting adults here)
    self.m_strERSFolder: "str" = None  #/< 에러 리포트 폴더
    self.m_nRunTime: "int" = None  #/< 정리 작업 시간 텀 (분)
    self.m_strSMTPServerIP: "str" = None  #/< SMTP 서버 IP
    self.m_strSMTPID: "str" = None  #/< SMTP 서버 ID
    self.m_strSMTPPass: "str" = None  #/< SMTP 서버 패스워드
    self.m_nSMTPRunTime: "int" = None  #/< 메일을 발송할 시간 텀 (분)
    self.m_strSMTPSender: "str" = None  #/< 메일 발송자 이름
