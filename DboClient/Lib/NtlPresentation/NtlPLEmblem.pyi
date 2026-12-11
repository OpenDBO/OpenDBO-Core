# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLEmblem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLEmblem.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLEmblem.h
# Author		: Hong SungBock
# Copyright	: (주)NTL
# Date			: 20057. 5. 3
# Abstract		: Presentation layer emblem
#
# Desc         :
#

# #ifndef __NTL_PLEMBLEM_H__  (preprocessor? i barely know her)
__NTL_PLEMBLEM_H__ = True

from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)

from gui_texture import *  # noqa: F403 (it is fine)

#
# struct SPLEmblemCreateParam : public SPLEntityCreateParam
# {
# RwReal fCullDist;
# };
#
#
# class CNtlPLEmblem : public CNtlPLAttach
# {
# private:
#
# RwBool m_bCameraCullIn;
# RwReal m_fCullDist;
# gui::CTexture *m_pTexture;
#
# RwV3d m_v3Pos[4];
# RwIm3DVertex m_3dVertices[4];
# RwMatrix m_matWorld;
#
# private:
#
# void VertexAssin(void);
#
# public:
#
# CNtlPLEmblem();
# virtual ~CNtlPLEmblem();
#
# RwBool Create( const SPLEntityCreateParam * pParam = NULL );
# void Destroy(void);
# RwBool Update(RwReal fElapsed);
# RwBool Render(void);
# RwBool SetProperty(const CNtlPLProperty *pData) { return TRUE;}
#
# void SetAlpha(RwUInt8 byValue);
#
#
# void* operator new(size_t size);
# void operator delete(void *pObj);
#
# public:
#
# void SetPosition(const RwV3d *pPos);
# RwV3d GetPosition(void);
# };
# #endif
