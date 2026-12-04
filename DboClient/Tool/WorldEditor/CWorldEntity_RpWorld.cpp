//*****************************************************************************
// File       : CWorldEntity.cpp
// Desc       : 
// Begin      : 
// Copyright  : 
// Author     : 
// Update     : 
//*****************************************************************************

//-----------------------------------------------------------------------------
// Header Table
//-----------------------------------------------------------------------------

#include "StdAfx.h"

#include "CCameraEntity.h"

#include "CEntityFactory.h"
#include "CWorldSectorEntity.h"
#include "CSceneManager.h"

#include "CWorldEntity.h"


//-----------------------------------------------------------------------------
// Initialize Table
//-----------------------------------------------------------------------------

//-----------------------------------------------------------------------------
// Name			: AddRpAtomic
// Desc			: 
// Privilege	: protected
// Parameter	: 
// Return		: 
//-----------------------------------------------------------------------------

RwBool CWorldEntity::AddRpAtomic( RpAtomic * pAtomic )
{
	Assert( GetRpWorld() != NULL );
	Assert( pAtomic != NULL );

	return ( RpWorldAddAtomic( GetRpWorld(), pAtomic ) != NULL );
}


//-----------------------------------------------------------------------------
// Name			: RemoveRpAtomic
// Desc			: 
// Privilege	: protected
// Parameter	: 
// Return		: 
//-----------------------------------------------------------------------------

RwBool CWorldEntity::RemoveRpAtomic( RpAtomic * pAtomic )
{
	Assert( GetRpWorld() != NULL );
	Assert( pAtomic != NULL );

	return ( RpWorldRemoveAtomic( GetRpWorld(), pAtomic ) != NULL );
}


//-----------------------------------------------------------------------------
// Name			: AddRpClump
// Desc			: 
// Privilege	: protected
// Parameter	: 
// Return		: 
//-----------------------------------------------------------------------------

RwBool CWorldEntity::AddRpClump( RpClump * pClump )
{
	Assert( GetRpWorld() != NULL );
	Assert( pClump != NULL );

	return ( RpWorldAddClump( GetRpWorld(), pClump ) != NULL );
}


//-----------------------------------------------------------------------------
// Name			: RemoveRpClump
// Desc			: 
// Privilege	: protected
// Parameter	: 
// Return		: 
//-----------------------------------------------------------------------------

RwBool CWorldEntity::RemoveRpClump( RpClump * pClump )
{
	Assert( GetRpWorld() != NULL );
	Assert( pClump != NULL );

	return ( RpWorldRemoveClump( GetRpWorld(), pClump ) != NULL );
}


//-----------------------------------------------------------------------------
// Name			: GetRpClump
// Desc			: 
// Privilege	: protected
// Parameter	: 
// Return		: 
//-----------------------------------------------------------------------------

const RpClump * CWorldEntity::GetRpClump( RwInt32 iClumpIndex ) const
{
	Assert( GetRpWorld() != NULL );
	Assert( iClumpIndex >= 0 );
	Assert( RpWorldGetNumClumps( GetRpWorld() ) < iClumpIndex );

	RwLLLink * pLink = GetLinkFromLinkedList( &(GetRpWorld()->clumpList), iClumpIndex );
	if( pLink == NULL )
		return NULL;

	return GetClumpFromLink( pLink );
}


//-----------------------------------------------------------------------------
// Name			: GetRpClumpCount
// Desc			: 
// Privilege	: protected
// Parameter	: 
// Return		: 
//-----------------------------------------------------------------------------

RwInt32 CWorldEntity::GetRpClumpCount( void ) const
{
	Assert( GetRpWorld() != NULL );

	return RpWorldGetNumClumps( GetRpWorld() );
}


//-----------------------------------------------------------------------------
// Name			: AddRpLight
// Desc			: 
// Privilege	: protected
// Parameter	: 
// Return		: 
//-----------------------------------------------------------------------------

RwBool CWorldEntity::AddRpLight( RpLight * pRpLight )
{
	Assert( GetRpWorld() != NULL );
	Assert( pRpLight != NULL );

	return ( RpWorldAddLight( GetRpWorld(), pRpLight ) != NULL );
}


//-----------------------------------------------------------------------------
// Name			: RemoveRpLight
// Desc			: 
// Privilege	: protected
// Parameter	: 
// Return		: 
//-----------------------------------------------------------------------------

RwBool CWorldEntity::RemoveRpLight( RpLight * pRpLight )
{
	Assert( GetRpWorld() != NULL );
	Assert( pRpLight != NULL );

	return ( RpWorldRemoveLight( GetRpWorld(), pRpLight ) != NULL );
}


//-----------------------------------------------------------------------------
// Name			: AddRwCamera
// Desc			: 
// Privilege	: protected
// Parameter	: 
// Return		: 
//-----------------------------------------------------------------------------

RwBool CWorldEntity::AddRwCamera( RwCamera * pRwCamera )
{
	Assert( GetRpWorld() != NULL );
	Assert( pRwCamera != NULL );

	return ( RpWorldAddCamera( GetRpWorld(), pRwCamera ) != NULL );
}


//-----------------------------------------------------------------------------
// Name			: RemoveRwCamera
// Desc			: 
// Privilege	: protected
// Parameter	: 
// Return		: 
//-----------------------------------------------------------------------------

RwBool CWorldEntity::RemoveRwCamera( RwCamera * pRwCamera )
{
	Assert( GetRpWorld() != NULL );
	Assert( pRwCamera != NULL );

	return ( RpWorldRemoveCamera( GetRpWorld(), pRwCamera ) != NULL );
}


//-----------------------------------------------------------------------------
// Name			: GetBBox
// Desc			: 
// Privilege	: public
// Parameter	: 
// Return		: 
//-----------------------------------------------------------------------------

const RwBBox * CWorldEntity::GetBBox( void ) const
{
	if( GetRpWorld() == NULL )
	{
		return NULL;
	}

	return RpWorldGetBBox( GetRpWorld() );
}


//-----------------------------------------------------------------------------
// Name			: RenderWorldSector
// Desc			: 
// Privilege	: protected
// Parameter	: 
// Return		: 
//-----------------------------------------------------------------------------

struct SRenderWorldSectorParam
{
	CCameraEntity *		pCameraEntity;
	RwBool				bResult;
};

static RpWorldSector * RenderWorldSectorCallBack( RpWorldSector * pWorldSector, void * pData )
{
	SRenderWorldSectorParam *	pParam = reinterpret_cast<SRenderWorldSectorParam *>(pData);
	SRwInstanceEx *				pRwInstanceEx = CWorldSectorEntity::GetPlugInDataFromRpWorldSector( pWorldSector );
	CEntity *					pWorldSectorEntity = pRwInstanceEx->GetEntity();

	if( pWorldSectorEntity != NULL && pWorldSectorEntity->RenderFrame( pParam->pCameraEntity ) == FALSE )
	{
		pParam->bResult = FALSE;

		return NULL;
	}

	return pWorldSector;
}

RwBool CWorldEntity::RenderWorldSector( CCameraEntity * pCameraEntity )
{
	// the sectors in the frustum of the camera, through RenderWare: the offset of its camera data in the
	// camera is its own (the editor read it at sizeof(RwCamera) + 4, which is wrong on x64)
	RwCamera *					pCamera = (RwCamera *)(pCameraEntity->GetRwInstance());
	SRenderWorldSectorParam		sParam = { pCameraEntity, TRUE };

	RwCameraForAllSectorsInFrustum( pCamera, RenderWorldSectorCallBack, &sParam );

	return sParam.bResult;
}


//*****************************************************************************
//
// End of File : CWorldEntity_RpWorld.cpp
//
//*****************************************************************************