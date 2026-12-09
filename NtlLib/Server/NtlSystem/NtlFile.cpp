//***********************************************************************************
//
//	File		:	NtlFile.cpp
//
//	Begin		:	2007-03-19
//
//	Copyright	:	¨Ï NTL-Inc Co., Ltd
//
//	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
//
//	Desc		:	
//
//***********************************************************************************


#include "stdafx.h"
#include "NtlFile.h"

#include "NtlError.h"

#include <io.h>
#include <tchar.h>
#include <filesystem>


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
CNtlFile::CNtlFile(void)
{
	Init();
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
CNtlFile::~CNtlFile(void)
{
	Destroy();
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlFile::Init()
{
	m_bAutoClose = false;

	m_hFile = HFILE_ERROR;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlFile::Destroy()
{
	Close();
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
int CNtlFile::Create(LPCTSTR lpszFileName, int nOperationFlag /* = _O_CREAT | _O_APPEND | _O_RDWR */, int nSharingFlag /* = _SH_DENYNO */, int nPermissionMode /* = _S_IREAD | _S_IWRITE */, bool bAutoClose /* = false */)
{
	if ((nOperationFlag & _O_CREAT) == _O_CREAT)		//if the file should be created
	{
#if defined(_WIN32)
		auto path = std::filesystem::path(lpszFileName).remove_filename();
#else	// "logs\\master\\x.txt" has no parent on Linux, and create_directories("") throws there
		std::string strNative(lpszFileName);
		for (size_t i = 0; i < strNative.size(); ++i) if (strNative[i] == '\\') strNative[i] = '/';
		auto path = std::filesystem::path(strNative).remove_filename();
#endif

		std::error_code ec;
		if (!path.empty() && !std::filesystem::exists(path, ec))				//check if the path exists
			std::filesystem::create_directories(path, ec);  //and create directories (errors surface in _tsopen_s)
	}

	int rc = _tsopen_s( &m_hFile, lpszFileName, nOperationFlag, nSharingFlag, nPermissionMode );
	if( NTL_SUCCESS != rc )
	{
		return rc;
	}

	m_strFileName = lpszFileName;

	m_bAutoClose = bAutoClose;


	return NTL_SUCCESS;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlFile::Close()
{
	if( IsOpened() && m_bAutoClose )
	{
		_close( m_hFile );
		m_hFile = HFILE_ERROR;
	}
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
CNtlFileStream::CNtlFileStream(void)
{
	Init();
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
CNtlFileStream::~CNtlFileStream(void)
{
	Destroy();
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlFileStream::Init()
{
	m_pFilePtr = NULL;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlFileStream::Destroy()
{
	Close();
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
int CNtlFileStream::Create(LPCTSTR lpszFileName, int nOperationFlag, int nSharingFlag, int nPermissionMode)
{
	CNtlFile file;

	int rc = file.Create( lpszFileName, nOperationFlag, nSharingFlag, nPermissionMode, false );
	if( NTL_SUCCESS != rc )
	{
		return rc;
	}

	rc = Attach( file );
	if(  NTL_SUCCESS != rc )
	{
		return rc;
	}


	return NTL_SUCCESS;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
int CNtlFileStream::Attach(CNtlFile & rFile, LPCTSTR lpszMode /* = TEXT */)
{
	if( m_pFilePtr )
	{
		return NTL_ERR_SYS_OBJECT_ALREADY_CREATED;
	}


	m_pFilePtr = _fdopen( rFile.GetFileHandle(), lpszMode );
	if( NULL == m_pFilePtr )
	{
		return GetLastError();
	}


	return NTL_SUCCESS;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlFileStream::Close()
{
	if( IsOpened() )
	{
		fclose( m_pFilePtr );
		m_pFilePtr = NULL;
	}	
}
