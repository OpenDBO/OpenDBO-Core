//*****************************************************************************
// File       : CEditorApplication_File.cpp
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

#include "CSceneManager.h"
#include "CFixedStringList.h"
#include "CSerializer.h"
#include "CEntityCommand.h"

#include "CEditorApplication.h"


//-----------------------------------------------------------------------------
// Initialize Table
//-----------------------------------------------------------------------------

CFixedString CEditorApplication::m_AppPath	= CFixedString( NULL );
CFixedString CEditorApplication::m_FilePath	= CFixedString( _T( "world\\structure" ) );
CFixedString CEditorApplication::m_FileExt	= CFixedString( _T( "prj" ) );


//-----------------------------------------------------------------------------
// Name			: OnFileNew
// Desc			: 
// Privilege	: public
// Parameter	: 
// Return		: 
//-----------------------------------------------------------------------------

RwBool CEditorApplication::OnFileNew( void )
{
	// the default project of the data folder, when it has one
	RwChar			szDefaultFilePath[256];
	rwsprintf( szDefaultFilePath, RWSTRING( "%s\\default.prj" ), m_FilePath.GetBuffer() );
	if( OnFileLoad( szDefaultFilePath ) != FALSE )
	{
		return TRUE;
	}

	// an empty scene otherwise: the game data has no project of this editor
	SRasterInfo		sRasterInfo;
	sRasterInfo.Set( g_pSceneManager->GetRasterInfo() );

	g_pSceneManager->Destroy();
	g_pSceneManager->Create( &sRasterInfo );

	m_Name.Assign( RWSTRING( "default" ) );
	m_pSceneManager->SetName( RWSTRING( "field" ) );

	// a field with its camera, lights and sky, as the editor built it before it read default.prj
	const RwChar * aszScene[] =
	{
		RWSTRING( "#create defworld 0x50000000 0 0 world field #custom -500.0 -500.0 -500.0 500.0 500.0 500.0 -2 0 -2 1 0 1\n" ),
		RWSTRING( "#create 0x40000000 0x50000000 0 camera #base 0.000000 100.000000 0.000000 0.000000 45.000000 0.0 1.0 1000.0 0x80 0x80 0x80 0xFF\n" ),
		RWSTRING( "#create 0x80000001 0x40000000 0 fog exponentialsquered 1.000000 1.000000 1.000000 1.000000 5.0 1.0\n" ),
		RWSTRING( "#create 0x30000000 0x50000000 0 light ambient 0.200000 0.200000 0.20000 1.000000 0.0 0.0 0.0\n" ),
		RWSTRING( "#create 0x30000001 0x50000000 0 light directional 0.600000 0.600000 0.600000 1.000000 0.0 45.0 0.0\n" ),
		RWSTRING( "#create 0x60000001 0x40000000 0 sky\n" ),
	};

	for( RwInt32 i = 0; i < (RwInt32)( sizeof( aszScene ) / sizeof( aszScene[0] ) ); ++i )
	{
		RwChar	szCommand[256];
		rwstrcpy( szCommand, aszScene[i] );

		if( m_pSceneManager->ExecuteCommand( szCommand ) == FALSE )
		{
			Assert( !"CSceneManager::ExecuteCommand() Failure" );
		}
	}
/*
	m_Name.Assign( RWSTRING( "default" ) );

	m_pSceneManager->SetName( RWSTRING( "field" ) );

	RwChar		szFileName[256];
	rwsprintf( szFileName, RWSTRING( "%s\\%s\\%s.%s" ), m_FilePath.GetBuffer(), GetName()->GetBuffer(), m_pSceneManager->GetName()->GetBuffer(), m_pSceneManager->GetFileExt()->GetBuffer() );

//	m_pSceneManager->ExecuteCommand( RWSTRING( "#create defworld 0x50000000 0 0 world field #custom -500.0 -500.0 -500.0 500.0 500.0 500.0 -2 0 -2 1 0 1\n" ) );
//	m_pSceneManager->ExecuteCommand( RWSTRING( "#create defworld 0x50000000 0 0 world world -50000.0 -5000.0 -50000.0 50000.0 5000.0 50000.0 0 0 0 0 0 0\n" ) );

	m_pSceneManager->ExecuteCommand( RWSTRING( "#create 0x40000000 0x50000000 0 camera #base 0.000000 100.000000 0.000000 0.000000 45.000000 0.0 1.0 1000.0 0x80 0x80 0x80 0xFF\n" ) );
	m_pSceneManager->ExecuteCommand( RWSTRING( "#create 0x80000001 0x40000000 0 fog exponentialsquered 1.000000 1.000000 1.000000 1.000000 5.0 1.0\n" ) );

	m_pSceneManager->ExecuteCommand( RWSTRING( "#create 0x30000000 0x50000000 0 light ambient 0.200000 0.200000 0.20000 1.000000 0.0 0.0 0.0\n" ) );
	m_pSceneManager->ExecuteCommand( RWSTRING( "#create 0x30000001 0x50000000 0 light directional 0.600000 0.600000 0.600000 1.000000 0.0 45.0 0.0\n" ) );
//	m_pSceneManager->ExecuteCommand( RWSTRING( "#create 0x30000102 0x50000000 0 light point 0.000000 0.000000 1.000000 1.000000 10.0 20.0 10.0 200.0\n" ) );
//	m_pSceneManager->ExecuteCommand( RWSTRING( "#create 0x30000103 0x50000000 0 light spot 0.600000 0.000000 0.000000 1.000000 10.0 20.0 10.0 0.0 90.0 0.0 100.0 100.0\n" ) );
	m_pSceneManager->ExecuteCommand( RWSTRING( "#create 0x60000001 0x40000000 0 sky\n" ) );
*/
	return TRUE;
}


//-----------------------------------------------------------------------------
// Name			: OnFileLoad
// Desc			: 
// Privilege	: public
// Parameter	: 
// Return		: 
//-----------------------------------------------------------------------------

RwBool CEditorApplication::OnFileLoad( RwChar * pName )
{
	CSerializer			Serializer;
	RwBool				bResult;
	RwInt32				iIndex = 0;
	RwChar				szFileName[256];

	SRasterInfo			sRasterInfo;
	sRasterInfo.Set( g_pSceneManager->GetRasterInfo() );

	g_pSceneManager->Destroy();
	g_pSceneManager->Create( &sRasterInfo );

	// a project names its scene: without both words there is nothing to read
	bResult = Serializer.LoadFromFile( pName );
	const SWordNode *	pProjectName = bResult ? Serializer.GetWord( iIndex ) : NULL;
	const SWordNode *	pSceneName = pProjectName ? Serializer.GetWord( ++iIndex ) : NULL;
	if( pProjectName == NULL || pSceneName == NULL )
	{
		Serializer.Destroy();

		return FALSE;
	}

	m_Name.Assign( pProjectName->GetString() );
	m_pSceneManager->SetName( pSceneName->GetString() );

	rwsprintf( szFileName, RWSTRING( "%s\\%s\\%s.%s" ), m_FilePath.GetBuffer(), GetName()->GetBuffer(), m_pSceneManager->GetName()->GetBuffer(), m_pSceneManager->GetFileExt()->GetBuffer() );
	Serializer.Destroy();

	iIndex = 0;
	bResult = Serializer.LoadFromFile( szFileName );

	if( bResult == FALSE )
	{
		// the caller starts a new scene: OnFileNew loads the default project, which may be this one
		return FALSE;
	}

	while( bResult != FALSE )
	{
		CEntityCommand *	pCommand = CEntityCommand::CreateCommand( &Serializer, iIndex );
		CEntity *			pEntity;
		if( pCommand != NULL )
		{
			bResult = pCommand->Execute();
			if( bResult != FALSE )
			{
				pEntity = reinterpret_cast<CEntity *>(pCommand->GetResultData());

			}
			else
			{
				Assert( !"pCommand->Execute() Fail" );

				bResult = FALSE;
			}

			//++iIndex;

			CEntityCommand::DestroyCommand( &pCommand );
		}
		else
		{
	//		Assert( !"CEntityCommand::CreateCommand() Fail" );

			break;
		}
	}

	Serializer.Destroy();

	return TRUE;
}


//-----------------------------------------------------------------------------
// Name			: OnFileSave
// Desc			: 
// Privilege	: public
// Parameter	: 
// Return		: 
//-----------------------------------------------------------------------------

RwBool CEditorApplication::OnFileSave( RwChar * pName )
{
	CFixedStringList	StringList;
	CFixedString		ProjectName( pName );

	if( pName == NULL )
	{
		ProjectName.Assign( *GetName() );
	}

	StringList.Push( &ProjectName );

	SetName( &ProjectName );
	m_pSceneManager->Export( &StringList, &ProjectName );

	RwChar			szFileName[256];
	rwsprintf( szFileName, RWSTRING( "%s\\%s.%s" ), m_FilePath.GetBuffer(), ProjectName.GetBuffer(), m_FileExt.GetBuffer() );

	HANDLE			hFile = CreateFileSafe( szFileName, false );
	if( hFile == INVALID_HANDLE_VALUE )
	{
		Assert( !"CreateFileSafe() Failure" );

		return FALSE;
	}

	StringList.Serialize( hFile );

	CloseHandle( hFile );

	return TRUE;
}


//*****************************************************************************
//
// End of File : CEditorApplication_File.cpp
//
//*****************************************************************************