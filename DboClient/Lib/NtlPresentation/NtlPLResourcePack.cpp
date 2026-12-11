#include "precomp_ntlpresentation.h"

#include <sys/types.h>
#include <sys/stat.h>
#include <io.h>
#include <fcntl.h>
#include <share.h>
#include <memory>
#include <vector>
#include <atomic>
#include <winternl.h>

// shared

#include "NtlPLResourcePack.h"

// core
#include "NtlDebug.h"
#include "NtlCoreUtil.h"
#include "NtlPackImage.h"

#include "zstd/lib/zstd.h"



//////////////////////////////////////////////////////////////////////////////////////////////////////////
//////////////////////////////////////////////////////////////////////////////////////////////////////////

CNtlPLResourcePack::CNtlPLResourcePack(int iUnknownFirstByte)
{
	m_piUnknownFirstByte = new int;
	*m_piUnknownFirstByte = iUnknownFirstByte;
}

CNtlPLResourcePack::~CNtlPLResourcePack()
{
	ClearHeader();
}

void CNtlPLResourcePack::ClearHeader(void)
{
	HMapPackHeader::iterator it;
	for(it = m_hmapPackHeader.begin(); it != m_hmapPackHeader.end(); it++)
	{
		NTL_DELETE( (*it).second );
	}

	m_hmapPackHeader.clear();
}

void CNtlPLResourcePack::RegistHeaderName(const RwChar *pFileName)
{
	m_strHeaderName = pFileName;
}

void CNtlPLResourcePack::RegistDataName(const RwChar *pFileName)
{
	m_strDataName = pFileName;
}


SFilePackHeaderElement*	CNtlPLResourcePack::FindHeader(std::string str)
{
	HMapPackHeader::iterator it = m_hmapPackHeader.find(str);
	if(it == m_hmapPackHeader.end())
		return NULL;

	return (*it).second;
}

SFilePackHeaderElement* CNtlPLResourcePack::FindHeader(const RwChar *pFileName)
{
	HMapPackHeader::iterator it = m_hmapPackHeader.find(pFileName);
	if(it == m_hmapPackHeader.end())
		return NULL;

	return (*it).second;
}

void CNtlPLResourcePack::AddHeader(RwUInt8 byUnit, const RwChar *pFileName, RwUInt32 uiSize, RwUInt32 uiOffset, RwUInt32 uiStoredSize, RwUInt8 byCodec)
{
	if(!FindHeader(pFileName))
	{
		SFilePackHeaderElement *pHeader = NTL_NEW SFilePackHeaderElement;
		memset(pHeader, 0, sizeof(SFilePackHeaderElement));

		pHeader->byUnitKey	= byUnit;
		strcpy_s(pHeader->chName, NTL_FILEPACK_NAME_SIZE, pFileName);
		pHeader->uiSize		= uiSize;
		pHeader->uiOffset	= uiOffset;
		pHeader->uiStoredSize	= uiStoredSize;
		pHeader->byCodec	= byCodec;

		for(RwInt32 i = 0; i < NTL_FILEPACK_NAME_SIZE; i++)
			pHeader->chName[i] = static_cast<RwChar>(tolower(static_cast<unsigned char>(pHeader->chName[i])));

		m_hmapPackHeader[pHeader->chName] = pHeader;	
	}
}

CNtlPLResourcePack::HMapPackHeader&	CNtlPLResourcePack::GetHeaders(void)
{
	return m_hmapPackHeader;
}

RwInt32	CNtlPLResourcePack::GetElementCount(void)
{
	return (RwInt32)m_hmapPackHeader.size();
}


void CNtlPLResourcePack::GetPackDataFileName(RwUInt8 byUnit, std::string& strPackDataFileName)
{
	static RwChar chBuffer[10];

	strPackDataFileName = m_strDataName;
	sprintf_s(chBuffer, 10, "%d", byUnit);
	strPackDataFileName += chBuffer;
	strPackDataFileName += ".pak";
}

RwInt32 CNtlPLResourcePack::LoadPack(const RwChar *pFileName)
{
	ClearHeader();

	CNtlFileSerializer s;
	
	bool bSuccess = s.LoadFile((char*)pFileName, true, NTL_PACK_CRYPT_KEY);
#if defined(_WIN64)
	OutputDebugStringA("LoadPack file: ");
	OutputDebugStringA(pFileName);
	OutputDebugStringA(bSuccess ? " OK" : " FAILED");
	OutputDebugStringA("\n");
#endif
	if(!bSuccess)
		return NTL_FILEPACK_ERROR;

	// a v2 index starts with its magic value and entry size; a v1 index starts with the unit of its first entry
	RwBool bV2 = FALSE;
	if(s.GetDataSize() >= static_cast<RwInt32>(sizeof(RwUInt32) * 2))
	{
		RwUInt32 auiHead[2];
		memcpy(auiHead, s.GetData() + s.GetStartPointer(), sizeof(auiHead));
		if(auiHead[0] == NTL_PACK_INDEX_V2_MAGIC)
		{
			if(auiHead[1] != sizeof(SFilePackHeaderElement))
				return NTL_FILEPACK_ERROR;

			s.Out(auiHead, sizeof(auiHead));
			bV2 = TRUE;
		}
	}

	if(bV2)
	{
		while(s.CheckOutBuffer(sizeof(SFilePackHeaderElement)))
		{
			SFilePackHeaderElement *pHeader = NTL_NEW SFilePackHeaderElement;
			s.Out(pHeader, sizeof(SFilePackHeaderElement));
			pHeader->chName[NTL_FILEPACK_NAME_SIZE - 1] = 0;
			m_hmapPackHeader[pHeader->chName] = pHeader;
		}
	}
	else
	{
		while(s.CheckOutBuffer(sizeof(SFilePackHeaderElementV1)))
		{
			SFilePackHeaderElementV1 sV1;
			s.Out(&sV1, sizeof(SFilePackHeaderElementV1));

			SFilePackHeaderElement *pHeader = NTL_NEW SFilePackHeaderElement;
			memset(pHeader, 0, sizeof(SFilePackHeaderElement));
			pHeader->byUnitKey		= sV1.byUnitKey;
			memcpy(pHeader->chName, sV1.chName, NTL_FILEPACK_NAME_SIZE);
			pHeader->chName[NTL_FILEPACK_NAME_SIZE - 1] = 0;
			pHeader->uiSize			= sV1.uiSize;
			pHeader->uiOffset		= sV1.uiOffset;
			pHeader->uiStoredSize	= sV1.uiSize;
			pHeader->byCodec		= NTL_PACK_CODEC_STORED;
			m_hmapPackHeader[pHeader->chName] = pHeader;
		}
	}

	return NTL_FILEPACK_SUCCESS;
}

RwInt32 CNtlPLResourcePack::SavePack(const RwChar *pFileName)
{
	if(m_strHeaderName.size() == 0)
	{
		return NTL_FILEPACK_ERROR;
	}
	
	static char szPath[4096];
	static char szName[1024];
	static char szExt[128];
	static std::string strExt;

	_splitpath_s( pFileName, 0, 0, szPath, 4096, szName, 1024, szExt, 128 );
	strExt = szExt;

	if(strExt == "zip")
	{
		return NTL_FILEPACK_NOT_USEFILE;
	}

	DWORD dwFileAttribute = ::GetFileAttributes(pFileName);
	if(INVALID_FILE_ATTRIBUTES != dwFileAttribute)
	{
		if (dwFileAttribute & FILE_ATTRIBUTE_READONLY)
			return NTL_FILEPACK_FILEREADONLY;
	}

	CNtlFileSerializer s(1024*1024*5, 1024*1024*5);

	const RwUInt32 auiHead[2] = { NTL_PACK_INDEX_V2_MAGIC, sizeof(SFilePackHeaderElement) };
	s.In(auiHead, sizeof(auiHead));

	HMapPackHeader::iterator it;
	for(it = m_hmapPackHeader.begin(); it != m_hmapPackHeader.end(); it++)
	{
		s.In((*it).second, sizeof(SFilePackHeaderElement));
	}

	s.SaveFile((char*)pFileName, true, NTL_PACK_CRYPT_KEY);

	return NTL_FILEPACK_SUCCESS;
}

//////////////////////////////////////////////////////////////////////////////////////////////////////////
//////////////////////////////////////////////////////////////////////////////////////////////////////////

CNtlPLResoucePackManager::CNtlPLResoucePackManager()
{
	CreateAllPack();

	m_uiFlags		= 0;
	m_bLooseObjectFirst = FALSE;
	m_iMemSize		= 0;
	m_pMemBuffer	= NULL;

	m_pCallMakePackNotify = NULL;
}

CNtlPLResoucePackManager::~CNtlPLResoucePackManager()
{
	CloseVolumes();
	CloseTempFiles();
	DeleteAllPack();

	NTL_ARRAY_DELETE( m_pMemBuffer );

	NTL_DELETE(m_pCallMakePackNotify);
}

CNtlPLResoucePackManager* CNtlPLResoucePackManager::GetInstance(void)
{
	static CNtlPLResoucePackManager ResPackMgr;
	return &ResPackMgr;
}

void CNtlPLResoucePackManager::SetActiveTypeFlags(RwUInt32 uiFlags)
{
	m_uiFlags = uiFlags;
}

void CNtlPLResoucePackManager::CreateAllPack(void)
{
	int nUnknown;

	for (RwInt32 i = 0; i < MAX_NTL_PACK_TYPE; i++)
	{
		switch (i)
		{
			case NTL_PACK_TYPE_TEXTURE: nUnknown = 3; break;
			case NTL_PACK_TYPE_OBJECT: nUnknown = 3; break;
			case NTL_PACK_TYPE_GUI: nUnknown = 3; break;
			case NTL_PACK_TYPE_FLASH: nUnknown = 5; break;
			case NTL_PACK_TYPE_SOUND: nUnknown = 5; break;
			case NTL_PACK_TYPE_LANGUAGE: nUnknown = 4; break;
			case NTL_PACK_TYPE_SCRIPT: nUnknown = 3; break;
			case NTL_PACK_TYPE_TABLE: nUnknown = 3; break;
			case NTL_PACK_TYPE_PROPERTY: nUnknown = 4; break;
			case NTL_PACK_TYPE_TERRAIN: nUnknown = 7; break;
		}

		m_pResPack[i] = NTL_NEW CNtlPLResourcePack(nUnknown);
	}

	CNtlPLResourcePack *pResPack; 

	// texture 
	pResPack = m_pResPack[NTL_PACK_TYPE_TEXTURE];
	pResPack->RegistHeaderName(NTL_PACKNAME_TEXTURE_HEADER);
	pResPack->RegistDataName(NTL_PACKNAME_TEXTURE_DATA);

	// obejct
	pResPack = m_pResPack[NTL_PACK_TYPE_OBJECT];
	pResPack->RegistHeaderName(NTL_PACKNAME_OBJECT_HEADER);
	pResPack->RegistDataName(NTL_PACKNAME_OBJECT_DATA);

	// terrain
	pResPack = m_pResPack[NTL_PACK_TYPE_TERRAIN];
	pResPack->RegistHeaderName(NTL_PACKNAME_TERRAIN_HEADER);
	pResPack->RegistDataName(NTL_PACKNAME_TERRAIN_DATA);

	// terrain
	pResPack = m_pResPack[NTL_PACK_TYPE_GUI];
	pResPack->RegistHeaderName(NTL_PACKNAME_GUI_HEADER);
	pResPack->RegistDataName(NTL_PACKNAME_GUI_DATA);

	// flash
	pResPack = m_pResPack[NTL_PACK_TYPE_FLASH];
	pResPack->RegistHeaderName( NTL_PACKNAME_FLASH_HEADER );
	pResPack->RegistDataName(NTL_PACKNAME_FLASH_DATA);

	// sound
	pResPack = m_pResPack[NTL_PACK_TYPE_SOUND];
	pResPack->RegistHeaderName( NTL_PACKNAME_SOUND_HEADER);
	pResPack->RegistDataName(NTL_PACKNAME_SOUND_DATA);

    // language
    pResPack = m_pResPack[NTL_PACK_TYPE_LANGUAGE];
    pResPack->RegistHeaderName(NTL_PACKNAME_LANGUAGE_HEADER);
    pResPack->RegistDataName(NTL_PACKNAME_LANGUAGE_DATA);

    // script 
    pResPack = m_pResPack[NTL_PACK_TYPE_SCRIPT];
    pResPack->RegistHeaderName(NTL_PACKNAME_SCRIPT_HEADER);
    pResPack->RegistDataName(NTL_PACKNAME_SCRIPT_DATA);

    // table
    pResPack = m_pResPack[NTL_PACK_TYPE_TABLE];
    pResPack->RegistHeaderName(NTL_PACKNAME_TABLE_HEADER);
    pResPack->RegistDataName(NTL_PACKNAME_TABLE_DATA);

    // Property
    pResPack = m_pResPack[NTL_PACK_TYPE_PROPERTY];
    pResPack->RegistHeaderName(NTL_PACKNAME_PROPERTY_HEADER);
    pResPack->RegistDataName(NTL_PACKNAME_PROPERTY_DATA);
}


void CNtlPLResoucePackManager::DeleteAllPack(void)
{
	for(RwInt32 i = 0; i < MAX_NTL_PACK_TYPE; i++)
	{
		NTL_DELETE( m_pResPack[i] );
	}
}

// files that end up in the asset folders but are never loaded: explorer thumbnails and editor backups
static RwBool IsPackJunkFile(const RwChar *pFileName)
{
	if(_stricmp(pFileName, "thumbs.db") == 0 || _stricmp(pFileName, "desktop.ini") == 0)
		return TRUE;

	const RwChar *pExt = strrchr(pFileName, '.');
	if(pExt == nullptr)
		return FALSE;

	return _stricmp(pExt, ".bak") == 0 || _stricmp(pExt, ".bak2") == 0 || _stricmp(pExt, ".old") == 0;
}

void CNtlPLResoucePackManager::GetAllFiles(std::string& strOffsetFolder, std::list<std::string>& listFiles)
{
	RwChar strCurPath[NTL_MAX_DIR_PATH];
	GetCurrentDirectory(NTL_MAX_DIR_PATH, strCurPath);

	std::string strFullFileName, strFileName, strCurrOffsetFolder;

	strCurrOffsetFolder = strOffsetFolder;

	WIN32_FIND_DATA FindFileData;
	HANDLE hFile = FindFirstFile("*.*", &FindFileData);
	if(hFile == INVALID_HANDLE_VALUE) 
		return;

	do 
	{
		strFullFileName		= strCurPath;
		strFullFileName		+= "\\";
		strFullFileName		+= FindFileData.cFileName;

		if(FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY)
		{
			//  ���丮�̸�
			if(FindFileData.cFileName[0] == '.')
			{
				//  Dot ���丮�� ��ŵ�Ѵ�.
			} 
			else
			{
				SetCurrentDirectory(strFullFileName.c_str());

				strOffsetFolder = strCurrOffsetFolder;

				strOffsetFolder += "\\";
				strOffsetFolder += FindFileData.cFileName;

				GetAllFiles(strOffsetFolder, listFiles);
			}
		} 
		else if(!IsPackJunkFile(FindFileData.cFileName))
		{
			strFileName = strCurrOffsetFolder;
			strFileName += "\\";
			strFileName += FindFileData.cFileName;

			listFiles.push_back(strFileName.c_str());
		}
	} while(FindNextFile(hFile, &FindFileData));

	FindClose(hFile);

	strOffsetFolder = strCurrOffsetFolder;
}

// an entry is compressed with zstd at this level when that saves at least NTL_PACK_MIN_SAVING_PERCENT of it
constexpr int		NTL_PACK_ZSTD_LEVEL			= 12;
constexpr RwUInt64	NTL_PACK_MIN_SAVING_PERCENT	= 10;

// files whose bytes are compressed already are stored as they are, and so is .bmp: RenderWare reads it
// from the volume itself, through the file system hooks of NtlPackImage
static RwBool IsPackCompressible(const RwChar *pFileName, const RwChar *pData, RwUInt64 uiSize)
{
	static const RwChar *const s_aszStored[] = { ".png", ".jpg", ".jpeg", ".ogg", ".mp3", ".zip", ".bmp" };

	const RwChar *pExt = strrchr(pFileName, '.');
	if(pExt == nullptr)
		return TRUE;

	for(const RwChar *pStoredExt : s_aszStored)
	{
		if(_stricmp(pExt, pStoredExt) == 0)
			return FALSE;
	}

	// a .swf that starts with CWS or ZWS is compressed already
	if(_stricmp(pExt, ".swf") == 0 && uiSize >= 3 && (pData[0] == 'C' || pData[0] == 'Z') && pData[1] == 'W' && pData[2] == 'S')
		return FALSE;

	return TRUE;
}

static RwUInt64 PackHashBytes(const RwChar *pData, RwUInt64 uiSize)
{
	RwUInt64 uiHash = 14695981039346656037ULL;
	for(RwUInt64 i = 0; i < uiSize; ++i)
	{
		uiHash ^= static_cast<RwUInt8>(pData[i]);
		uiHash *= 1099511628211ULL;
	}

	return uiHash;
}

RwInt32 CNtlPLResoucePackManager::SavePackFile(CNtlPLResourcePack *pResPack, std::list<std::string>& listFiles, const RwChar *pPackDataFileName)
{
	if(listFiles.size() == 0)
		return NTL_FILEPACK_ERROR;

	// the volumes are about to be rewritten
	CloseVolumes();

	struct SStoredEntry
	{
		RwUInt8		byUnit;
		RwUInt32	uiOffset;
		RwUInt32	uiSize;
		RwUInt32	uiStoredSize;
		RwUInt8		byCodec;
	};

	RwInt32 iPackDataSerial = 0;
	RwUInt32 uiDataOffset = 0;
	RwUInt64 uiFileSize = 0;
	RwUInt32 uiTotalFileNum = static_cast<RwUInt32>(listFiles.size());
	RwUInt32 uiProcFileNum = 0;

	std::unordered_multimap<RwUInt64, SStoredEntry> mapStored;	// by hash of the file: identical files are stored once
	std::vector<RwChar> vecCompressed, vecCheck, vecCheckRaw;

	FILE *fp = nullptr;
	std::string strPackFileName;

	auto GetVolumeName = [pPackDataFileName](RwInt32 iSerial) -> std::string
	{
		std::string strName = NTL_PACK_FILE_PATH;
		strName += pPackDataFileName;
		strName += std::to_string(iSerial);
		strName += ".pak";
		return strName;
	};

	auto OpenVolume = [&](RwInt32 iSerial) -> RwInt32
	{
		strPackFileName = GetVolumeName(iSerial);

		DWORD dwAttribute = ::GetFileAttributes(strPackFileName.c_str());
		if(dwAttribute != INVALID_FILE_ATTRIBUTES && (dwAttribute & FILE_ATTRIBUTE_READONLY))
			return NTL_FILEPACK_FILEREADONLY;

		// readable while it is written: identical files are checked against the bytes already in it
		fp = _fsopen(strPackFileName.c_str(), "wb", _SH_DENYWR);
		if(fp == nullptr)
			return NTL_FILEPACK_CREATEFAIL;

		return NTL_FILEPACK_SUCCESS;
	};

	// whether an entry already written holds exactly these bytes
	auto IsSameEntry = [&](const SStoredEntry& sEntry, const RwChar *pData, RwUInt64 uiSize) -> RwBool
	{
		if(sEntry.uiSize != uiSize)
			return FALSE;

		if(sEntry.byUnit == iPackDataSerial && fp)
			fflush(fp);

		FILE *fpCheck = _fsopen(GetVolumeName(sEntry.byUnit).c_str(), "rb", _SH_DENYNO);
		if(fpCheck == nullptr)
			return FALSE;

		vecCheck.resize(sEntry.uiStoredSize);
		fseek(fpCheck, sEntry.uiOffset, SEEK_SET);
		size_t uiRead = fread(vecCheck.data(), 1, sEntry.uiStoredSize, fpCheck);
		fclose(fpCheck);
		if(uiRead != sEntry.uiStoredSize)
			return FALSE;

		const RwChar *pStored = vecCheck.data();
		if(sEntry.byCodec == NTL_PACK_CODEC_ZSTD)
		{
			vecCheckRaw.resize(sEntry.uiSize);
			size_t uiDecoded = ZSTD_decompress(vecCheckRaw.data(), sEntry.uiSize, vecCheck.data(), sEntry.uiStoredSize);
			if(ZSTD_isError(uiDecoded) || uiDecoded != sEntry.uiSize)
				return FALSE;

			pStored = vecCheckRaw.data();
		}

		return memcmp(pStored, pData, static_cast<size_t>(uiSize)) == 0;
	};

	std::unique_ptr<ZSTD_CCtx, decltype(&ZSTD_freeCCtx)> pCCtx(ZSTD_createCCtx(), &ZSTD_freeCCtx);
	if(!pCCtx)
		return NTL_FILEPACK_ERROR;

	ZSTD_CCtx_setParameter(pCCtx.get(), ZSTD_c_compressionLevel, NTL_PACK_ZSTD_LEVEL);
	ZSTD_CCtx_setParameter(pCCtx.get(), ZSTD_c_checksumFlag, 1);

	RwInt32 iRes = OpenVolume(iPackDataSerial);
	if(iRes != NTL_FILEPACK_SUCCESS)
		return iRes;

	std::list<std::string>::iterator it;
	for(it = listFiles.begin(); it != listFiles.end(); it++)
	{
		RwChar *pMem = DumpFile((*it).c_str(), uiFileSize);
		if(pMem == nullptr || uiFileSize == 0)
			continue;

		const RwUInt64 uiHash = PackHashBytes(pMem, uiFileSize);

		// a file identical to one already written points at those bytes
		RwBool bShared = FALSE;
		auto range = mapStored.equal_range(uiHash);
		for(auto itStored = range.first; itStored != range.second; ++itStored)
		{
			const SStoredEntry& sEntry = itStored->second;
			if(IsSameEntry(sEntry, pMem, uiFileSize))
			{
				pResPack->AddHeader(sEntry.byUnit, (*it).c_str(), sEntry.uiSize, sEntry.uiOffset, sEntry.uiStoredSize, sEntry.byCodec);
				bShared = TRUE;
				break;
			}
		}

		if(!bShared)
		{
			const RwChar	*pStore			= pMem;
			RwUInt32		uiStoredSize	= static_cast<RwUInt32>(uiFileSize);
			RwUInt8			byCodec			= NTL_PACK_CODEC_STORED;

			if(IsPackCompressible((*it).c_str(), pMem, uiFileSize))
			{
				vecCompressed.resize(ZSTD_compressBound(static_cast<size_t>(uiFileSize)));
				size_t uiCompressed = ZSTD_compress2(pCCtx.get(), vecCompressed.data(), vecCompressed.size(), pMem, static_cast<size_t>(uiFileSize));
				if(!ZSTD_isError(uiCompressed) && static_cast<RwUInt64>(uiCompressed) * 100 <= uiFileSize * (100 - NTL_PACK_MIN_SAVING_PERCENT))
				{
					pStore			= vecCompressed.data();
					uiStoredSize	= static_cast<RwUInt32>(uiCompressed);
					byCodec			= NTL_PACK_CODEC_ZSTD;
				}
			}

			// a volume holds up to NTL_MAX_FILEPACK_SIZE bytes; a bigger file gets one of its own
			if(uiDataOffset > 0 && static_cast<RwUInt64>(uiDataOffset) + uiStoredSize > NTL_MAX_FILEPACK_SIZE)
			{
				fclose(fp);
				fp = nullptr;

				uiDataOffset = 0;
				iPackDataSerial++;

				// the unit of an entry is one byte
				iRes = iPackDataSerial > 255 ? NTL_FILEPACK_ERROR : OpenVolume(iPackDataSerial);
				if(iRes != NTL_FILEPACK_SUCCESS)
					return iRes;
			}

			if(fwrite(pStore, uiStoredSize, 1, fp) != 1)
			{
				fclose(fp);
				return NTL_FILEPACK_ERROR;
			}

			SStoredEntry sEntry = { static_cast<RwUInt8>(iPackDataSerial), uiDataOffset, static_cast<RwUInt32>(uiFileSize), uiStoredSize, byCodec };
			mapStored.insert(std::make_pair(uiHash, sEntry));

			pResPack->AddHeader(sEntry.byUnit, (*it).c_str(), sEntry.uiSize, sEntry.uiOffset, sEntry.uiStoredSize, sEntry.byCodec);

			uiDataOffset += uiStoredSize;
		}

		if(m_pCallMakePackNotify)
		{
			uiProcFileNum++;
			RwUInt32 uiPercent = static_cast<RwUInt32>((static_cast<RwReal>(uiProcFileNum) / static_cast<RwReal>(uiTotalFileNum)) * 100.0f);
			m_pCallMakePackNotify->Call(reinterpret_cast<uintptr_t>((*it).c_str()), uiPercent);
		}
	}

	if(fp)
	{
		fclose(fp);
		fp = nullptr;
	}

	// volumes past the last one written belong to an older pack and no index reaches them
	DeleteStaleVolumes(pPackDataFileName, iPackDataSerial);

	return NTL_FILEPACK_SUCCESS;
}

void CNtlPLResoucePackManager::DeleteStaleVolumes(const RwChar *pPackDataFileName, RwInt32 iLastSerial)
{
	std::string strPattern = NTL_PACK_FILE_PATH;
	strPattern += pPackDataFileName;
	strPattern += "*.pak";

	const size_t uiPrefixLen = strlen(pPackDataFileName);

	WIN32_FIND_DATA FindData;
	HANDLE hFind = ::FindFirstFile(strPattern.c_str(), &FindData);
	if(hFind == INVALID_HANDLE_VALUE)
		return;

	std::list<std::string> listStale;
	do
	{
		if(FindData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY)
			continue;

		const RwChar *pName = FindData.cFileName;
		if(_strnicmp(pName, pPackDataFileName, uiPrefixLen) != 0)
			continue;

		// "<name>N.pak" only: the index "<name>.pak" has no number
		const RwChar *pNumber = pName + uiPrefixLen;
		const RwChar *pEnd = pNumber;
		while(*pEnd >= '0' && *pEnd <= '9')
			++pEnd;

		if(pEnd == pNumber || _stricmp(pEnd, ".pak") != 0)
			continue;

		if(atoi(pNumber) > iLastSerial)
			listStale.push_back(std::string(NTL_PACK_FILE_PATH) + pName);
	} while(::FindNextFile(hFind, &FindData));

	::FindClose(hFind);

	std::list<std::string>::iterator it;
	for(it = listStale.begin(); it != listStale.end(); ++it)
		::DeleteFile((*it).c_str());
}

RwChar* CNtlPLResoucePackManager::DumpFile(const char *pFileName, RwUInt64& uiSize)
{
	FILE *fp = NULL;

	if(fopen_s(&fp, pFileName, "rb") != 0)
	{
		uiSize = 0;
		return NULL;
	}

	fseek(fp, 0, SEEK_END);

	uiSize = (RwUInt64)ftell(fp);

	fseek(fp, 0, SEEK_SET);

	CheckMemoryBuffer(uiSize);

	fread(m_pMemBuffer, uiSize, 1, fp);

	fclose(fp);

	return m_pMemBuffer;
}


RwInt32 CNtlPLResoucePackManager::SavePack(RwUInt8 byPackType, std::list<std::string>& listFolder, const RwChar *pPackHeaderFileName, const RwChar *pPackDataFileName)
{
	CNtlPLResourcePack *pResPack = m_pResPack[byPackType];

	pResPack->ClearHeader();

	//----------------------------------------------------
	// 占쏙옙占쏙옙占쏙옙 directory占쏙옙 占쏙옙占쏙옙占싼댐옙.
	RwChar strCurPath[NTL_MAX_DIR_PATH];
	::GetCurrentDirectory(NTL_MAX_DIR_PATH, strCurPath);

	RwBool bRet;
	std::string strFullFileName;
	std::list<std::string> listFiles;

	//----------------------------------------------------
	// texture

	std::string strOffsetFolder;

	std::list<std::string>::iterator it;
	for(it = listFolder.begin(); it != listFolder.end(); it++)
	{
		strOffsetFolder = (*it);

		strFullFileName = strCurPath;
		strFullFileName += strOffsetFolder;
		bRet = ::SetCurrentDirectory(strFullFileName.c_str());
		if(!bRet)
		{
			SetCurrentDirectory(strCurPath);
			return NTL_FILEPACK_FILENOTFOUND;
		}

		GetAllFiles(strOffsetFolder, listFiles);
	}
	
	SetCurrentDirectory(strCurPath);

	//----------------------------------------------------
	// save pack data

	RwInt32 iSaveRes = SavePackFile(pResPack, listFiles, pPackDataFileName);

	if(iSaveRes != NTL_FILEPACK_SUCCESS)
		return iSaveRes;

	//----------------------------------------------------
	// save pack header
	std::string str;
	str = NTL_PACK_FILE_PATH;
	str += pPackHeaderFileName;

	return pResPack->SavePack(str.c_str());
}

RwInt32 CNtlPLResoucePackManager::SaveTexturePack(void)
{
	std::list<std::string> listFolder;
	listFolder.push_back(NTL_FOLDER_TEXTURE);

	return SavePack(NTL_PACK_TYPE_TEXTURE, listFolder, NTL_PACKNAME_TEXTURE_HEADER, NTL_PACKNAME_TEXTURE_DATA);
}


RwInt32 CNtlPLResoucePackManager::SaveObjectPack(void)
{
	std::list<std::string> listFolder;
	listFolder.push_back(NTL_FOLDER_OBJECT01);
	listFolder.push_back(NTL_FOLDER_OBJECT02);
	listFolder.push_back(NTL_FOLDER_OBJECT03);
	listFolder.push_back(NTL_FOLDER_OBJECT04);
	listFolder.push_back(NTL_FOLDER_OBJECT05);

	return SavePack(NTL_PACK_TYPE_OBJECT, listFolder, NTL_PACKNAME_OBJECT_HEADER, NTL_PACKNAME_OBJECT_DATA);
}

RwInt32 CNtlPLResoucePackManager::SaveTerrainPack(void)
{
	std::list<std::string> listFolder;
	listFolder.push_back(NTL_FOLDER_TERRAIN);

	return SavePack(NTL_PACK_TYPE_TERRAIN, listFolder, NTL_PACKNAME_TERRAIN_HEADER, NTL_PACKNAME_TERRAIN_DATA);
}

RwInt32 CNtlPLResoucePackManager::SaveGuiPack(void)
{
	std::list<std::string> listFolder;
	listFolder.push_back(NTL_FOLDER_GUI);

	return SavePack(NTL_PACK_TYPE_GUI, listFolder, NTL_PACKNAME_GUI_HEADER, NTL_PACKNAME_GUI_DATA);
}

RwInt32 CNtlPLResoucePackManager::SaveFlashPack(void)
{
	std::list<std::string> listFolder;
	listFolder.push_back(NTL_FOLDER_FLASH);

	return SavePack(NTL_PACK_TYPE_FLASH, listFolder, NTL_PACKNAME_FLASH_HEADER, NTL_PACKNAME_FLASH_DATA);
}

RwInt32 CNtlPLResoucePackManager::SaveSoundPack(void)
{
	std::list<std::string> listFolder;
	listFolder.push_back(NTL_FOLDER_SOUND);

	return SavePack(NTL_PACK_TYPE_SOUND, listFolder, NTL_PACKNAME_SOUND_HEADER, NTL_PACKNAME_SOUND_DATA);
}

RwInt32 CNtlPLResoucePackManager::SaveLanguagePack( void ) 
{
    std::list<std::string> listFoler;
    listFoler.push_back(NTL_FOLDER_LANGUAGE);

    return SavePack(NTL_PACK_TYPE_LANGUAGE, listFoler, NTL_PACKNAME_LANGUAGE_HEADER, NTL_PACKNAME_LANGUAGE_DATA);
}


RwInt32 CNtlPLResoucePackManager::SaveScriptPack( void ) 
{
    std::list<std::string> listFolder;
    listFolder.push_back(NTL_FOLDER_SCRIPT);

    return SavePack(NTL_PACK_TYPE_SCRIPT, listFolder, NTL_PACKNAME_SCRIPT_HEADER, NTL_PACKNAME_SCRIPT_DATA);
}

RwInt32 CNtlPLResoucePackManager::SaveTablePack( void ) 
{
    std::list<std::string> listFoler;
    listFoler.push_back(NTL_FOLDER_TABLE);

    return SavePack(NTL_PACK_TYPE_TABLE, listFoler, NTL_PACKNAME_TABLE_HEADER, NTL_PACKNAME_TABLE_DATA);
}

RwInt32 CNtlPLResoucePackManager::SavePropertyPack( void ) 
{
    std::list<std::string> listFolder;
    listFolder.push_back(NTL_FOLDER_PROPERTY);

    return SavePack(NTL_PACK_TYPE_PROPERTY, listFolder, NTL_PACKNAME_PROPERTY_HEADER, NTL_PACKNAME_PROPERTY_DATA);
}

void CNtlPLResoucePackManager::UnPackSaveBuffer(const RwChar *pFileName, const RwChar *pBuffer, SFilePackHeaderElement *pElement)
{
    // �б� ���뵵 ����� �ֵ��� �Ӽ��� ��ȯ�Ѵ�.
    ::SetFileAttributes(pFileName, FILE_ATTRIBUTE_NORMAL);

	FILE *fp = NULL;

	if(fopen_s(&fp, pFileName, "wb") != 0)
		return;

	fwrite(pBuffer, pElement->uiSize, 1, fp);

	fclose(fp);
}

void CNtlPLResoucePackManager::UnPack(const RwChar *pFileName, RwUInt8 byPackType, SFilePackHeaderElement *pElement, RwUInt32 uiPercent)
{
	HANDLE hFile;
	WIN32_FIND_DATA finddata;

	RwChar chBuffer[1024];
	memset(chBuffer, 0, 1024); 

	int nLen = strlen(pFileName);
	OutputDebugString(pFileName);
	for(RwInt32 i = 0; i < nLen; i++)
	{	
		if(pFileName[i] == '\\' && i > 0 && pFileName[i-1] != '.')
		{
			memcpy(chBuffer, pFileName, i);
			chBuffer[i+1] = 0;

			hFile = ::FindFirstFile(chBuffer, &finddata);
			if(hFile == INVALID_HANDLE_VALUE || !(finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY))
				::CreateDirectory(chBuffer, NULL);		
			if(hFile != INVALID_HANDLE_VALUE)
				::FindClose(hFile);
		}
	}
	
	BYTE* pBuffer = static_cast<BYTE*>(ReadEntryAlloc(byPackType, pElement));
	if(pBuffer)
	{
		UnPackSaveBuffer(pFileName, reinterpret_cast<const RwChar*>(pBuffer), pElement);

		if(m_pCallMakePackNotify)
		{
			m_pCallMakePackNotify->Call(reinterpret_cast<uintptr_t>(pFileName), uiPercent);
		}
	}

    NTL_ARRAY_DELETE(pBuffer);
}

RwInt32 CNtlPLResoucePackManager::LoadPackHeader(void)
{
    if(m_pCallMakePackNotify)
    {
        m_pCallMakePackNotify->Call((uintptr_t)"Load Pack Header...", 0);
    }

	DeleteAllPack();
	CreateAllPack();

	// the volumes are opened by absolute path, so later changes of the current folder do not matter
	CloseVolumes();
	m_strPackRoot.clear();
	GetPackRoot();

	LoadPack(NTL_PACK_TYPE_TEXTURE,	NTL_PACKNAME_TEXTURE_HEADER);
	LoadPack(NTL_PACK_TYPE_OBJECT,	NTL_PACKNAME_OBJECT_HEADER);
	LoadPack(NTL_PACK_TYPE_TERRAIN,	NTL_PACKNAME_TERRAIN_HEADER);
	LoadPack(NTL_PACK_TYPE_GUI,		NTL_PACKNAME_GUI_HEADER);
	LoadPack(NTL_PACK_TYPE_FLASH,	NTL_PACKNAME_FLASH_HEADER);
	LoadPack(NTL_PACK_TYPE_SOUND,	NTL_PACKNAME_SOUND_HEADER);
	LoadPack(NTL_PACK_TYPE_LANGUAGE, NTL_PACKNAME_LANGUAGE_HEADER);    
    LoadPack(NTL_PACK_TYPE_SCRIPT, NTL_PACKNAME_SCRIPT_HEADER);
    LoadPack(NTL_PACK_TYPE_TABLE, NTL_PACKNAME_TABLE_HEADER);
    LoadPack(NTL_PACK_TYPE_PROPERTY, NTL_PACKNAME_PROPERTY_HEADER);

	return NTL_FILEPACK_SUCCESS;
}

RwInt32 CNtlPLResoucePackManager::LoadPack(RwUInt8 byPackType, const RwChar *pPackHeaderFileName)
{
	CNtlPLResourcePack *pResPack = m_pResPack[byPackType];

	if(pResPack == NULL)
		return NTL_FILEPACK_ERROR; 

	std::string str;
	str = NTL_PACK_FILE_PATH;
	str += pPackHeaderFileName;

	return pResPack->LoadPack(str.c_str());
}


RwInt32 CNtlPLResoucePackManager::SavePack(RwUInt8 byPackType)
{
	if(m_pCallMakePackNotify)
	{
		m_pCallMakePackNotify->Call((uintptr_t)"Pack file ready !!!", 0);
	}

	switch(byPackType)
	{
	case NTL_PACK_TYPE_TEXTURE:
		return SaveTexturePack();
	case NTL_PACK_TYPE_OBJECT:
		return SaveObjectPack();
	case NTL_PACK_TYPE_TERRAIN:
		return SaveTerrainPack();
	case NTL_PACK_TYPE_GUI:
		return SaveGuiPack();
	case NTL_PACK_TYPE_FLASH:
		return SaveFlashPack();
	case NTL_PACK_TYPE_SOUND:
		return SaveSoundPack();
    case NTL_PACK_TYPE_LANGUAGE:
        return SaveLanguagePack();
    case NTL_PACK_TYPE_SCRIPT:
        return SaveScriptPack();
    case NTL_PACK_TYPE_TABLE:
        return SaveTablePack();
    case NTL_PACK_TYPE_PROPERTY:
        return SavePropertyPack();
	}

	return NTL_FILEPACK_ERROR;
}


RwInt32	CNtlPLResoucePackManager::UnPack(void)
{
	if(m_pCallMakePackNotify)
	{
		m_pCallMakePackNotify->Call((uintptr_t)"Pack file loading !!!", 0);
	}

	LoadPackHeader();

	RwInt32 iCurrNum = 0;
	RwInt32 iTotNum = 0;	

	std::string str;

	SFilePackHeaderElement *pElement;

	for(RwInt32 i = 0; i < MAX_NTL_PACK_TYPE; i++)
	{
		if(m_pResPack[i])
			iTotNum += m_pResPack[i]->GetElementCount();
	}

	for(RwInt32 i = 0; i < MAX_NTL_PACK_TYPE; i++)
	{
		if(m_pResPack[i])
		{
			CNtlPLResourcePack::HMapPackHeader::iterator it;
			CNtlPLResourcePack::HMapPackHeader& mapPackHeader = m_pResPack[i]->GetHeaders();

			for(it = mapPackHeader.begin(); it != mapPackHeader.end(); it++)
			{
				str = (*it).first;
				pElement = (*it).second;

				RwUInt32 uiPercent = (RwUInt32)(((RwReal)iCurrNum/(RwReal)iTotNum) * 100.0f);
				UnPack(str.c_str(), static_cast<RwUInt8>(i), pElement, uiPercent);

				iCurrNum++;
			}
		}
	}

	return NTL_FILEPACK_SUCCESS;
}

RwInt32 CNtlPLResoucePackManager::UnPack( EFilePackType ePackType ) 
{
    if(m_pCallMakePackNotify)
    {
        m_pCallMakePackNotify->Call((uintptr_t)"Pack file loading !!!", 0);
    }

    RwInt32 iCurrNum = 0;
    RwInt32 iTotNum = 0;	

    std::string str;

    SFilePackHeaderElement *pElement;

    if(m_pResPack[ePackType])
        iTotNum += m_pResPack[ePackType]->GetElementCount();
    
    if(m_pResPack[ePackType])
    {
        CNtlPLResourcePack::HMapPackHeader::iterator it;
        CNtlPLResourcePack::HMapPackHeader& mapPackHeader = m_pResPack[ePackType]->GetHeaders();

        for(it = mapPackHeader.begin(); it != mapPackHeader.end(); it++)
        {
            str = (*it).first;
            pElement = (*it).second;
			
            RwUInt32 uiPercent = (RwUInt32)(((RwReal)iCurrNum/(RwReal)iTotNum) * 100.0f);
            UnPack(str.c_str(), static_cast<RwUInt8>(ePackType), pElement, uiPercent);

            iCurrNum++;
        }
    }

    return NTL_FILEPACK_SUCCESS;
}

CNtlPLResourcePack* CNtlPLResoucePackManager::FindResourcePack(RwUInt8 byPackType)
{
	return m_pResPack[byPackType];
}

SFilePackHeaderElement* CNtlPLResoucePackManager::FindHeaderElement(RwUInt8 byPackType, const RwChar *pFileName)
{
	if(m_pResPack[byPackType])
		return m_pResPack[byPackType]->FindHeader(pFileName);

	return NULL;
}

//////////////////////////////////////////////////////////////////////////
// reading entries

namespace
{
	// one decompression context per thread: the loading thread reads entries too
	struct SZstdThreadContext
	{
		ZSTD_DCtx *pDCtx = nullptr;
		~SZstdThreadContext() { if(pDCtx) ZSTD_freeDCtx(pDCtx); }
	};

	thread_local SZstdThreadContext t_ZstdContext;

	std::atomic<RwUInt32> s_uiTempFileSerial(0);

	constexpr size_t NTL_PACK_TEMP_FILE_POOL = 16;

	using PFN_NtQueryObject = NTSTATUS (NTAPI *)(HANDLE, OBJECT_INFORMATION_CLASS, PVOID, ULONG, PULONG);

	PFN_NtQueryObject GetNtQueryObject(void)
	{
		static const PFN_NtQueryObject s_pfnQuery = reinterpret_cast<PFN_NtQueryObject>(::GetProcAddress(::GetModuleHandleA("ntdll.dll"), "NtQueryObject"));
		return s_pfnQuery;
	}

	// the handles open on a file object; a pooled temporary file is free again when only the pool's own handle is left
	RwInt32 GetFileHandleCount(HANDLE hFile)
	{
		PFN_NtQueryObject pfnQuery = GetNtQueryObject();
		if(pfnQuery == nullptr)
			return -1;

		PUBLIC_OBJECT_BASIC_INFORMATION sInfo;
		ULONG ulLen = 0;
		if(pfnQuery(hFile, ObjectBasicInformation, &sInfo, sizeof(sInfo), &ulLen) != 0)
			return -1;

		return static_cast<RwInt32>(sInfo.HandleCount);
	}

	// stays in the file cache and is deleted when its last handle is closed
	HANDLE CreateTempFile(void)
	{
		RwChar chTempDir[MAX_PATH];
		DWORD dwLen = ::GetTempPathA(MAX_PATH, chTempDir);
		if(dwLen == 0 || dwLen >= MAX_PATH)
			return INVALID_HANDLE_VALUE;

		RwChar chTempFile[MAX_PATH];
		sprintf_s(chTempFile, MAX_PATH, "%sdbo_pack_%lu_%u.tmp", chTempDir, ::GetCurrentProcessId(), static_cast<RwUInt32>(s_uiTempFileSerial++));

		return ::CreateFileA(chTempFile, GENERIC_READ | GENERIC_WRITE, 0, nullptr, CREATE_ALWAYS, FILE_ATTRIBUTE_TEMPORARY | FILE_FLAG_DELETE_ON_CLOSE, nullptr);
	}

	// makes the file hold exactly these bytes, positioned at the first one
	RwBool WriteTempFile(HANDLE hFile, const void *pData, RwUInt32 uiSize)
	{
		OVERLAPPED sOverlapped = {};

		DWORD dwWritten = 0;
		if(!::WriteFile(hFile, pData, uiSize, &dwWritten, &sOverlapped) || dwWritten != uiSize)
			return FALSE;

		FILE_END_OF_FILE_INFO sEndOfFile = {};
		sEndOfFile.EndOfFile.QuadPart = uiSize;
		if(!::SetFileInformationByHandle(hFile, FileEndOfFileInfo, &sEndOfFile, sizeof(sEndOfFile)))
			return FALSE;

		LARGE_INTEGER liZero = {};
		return ::SetFilePointerEx(hFile, liZero, nullptr, FILE_BEGIN);
	}
}

void* CNtlPLResoucePackManager::LendTempFile(const void *pData, RwUInt32 uiSize)
{
	// a pooled file is lent as a duplicate handle, which the FILE* owns; the file is free again once that is closed
	if(GetNtQueryObject())
	{
		std::lock_guard<std::mutex> lock(m_mutexTempFile);

		HANDLE hPooled = INVALID_HANDLE_VALUE;
		for(HANDLE hTempFile : m_vecTempFile)
		{
			if(GetFileHandleCount(hTempFile) == 1)
			{
				hPooled = hTempFile;
				break;
			}
		}

		if(hPooled == INVALID_HANDLE_VALUE && m_vecTempFile.size() < NTL_PACK_TEMP_FILE_POOL)
		{
			hPooled = CreateTempFile();
			if(hPooled != INVALID_HANDLE_VALUE)
				m_vecTempFile.push_back(hPooled);
		}

		HANDLE hLent = INVALID_HANDLE_VALUE;
		if(hPooled != INVALID_HANDLE_VALUE && WriteTempFile(hPooled, pData, uiSize) &&
			::DuplicateHandle(::GetCurrentProcess(), hPooled, ::GetCurrentProcess(), &hLent, 0, FALSE, DUPLICATE_SAME_ACCESS))
		{
			return hLent;
		}
	}

	// every pooled file is lent: a file of its own
	HANDLE hFile = CreateTempFile();
	if(hFile == INVALID_HANDLE_VALUE)
		return INVALID_HANDLE_VALUE;

	if(!WriteTempFile(hFile, pData, uiSize))
	{
		::CloseHandle(hFile);
		return INVALID_HANDLE_VALUE;
	}

	return hFile;
}

void CNtlPLResoucePackManager::CloseTempFiles(void)
{
	// a file still lent stays open through the FILE*'s handle and is deleted when that is closed
	std::lock_guard<std::mutex> lock(m_mutexTempFile);

	for(HANDLE hTempFile : m_vecTempFile)
		::CloseHandle(hTempFile);

	m_vecTempFile.clear();
}

const std::string& CNtlPLResoucePackManager::GetPackRoot(void)
{
	if(m_strPackRoot.empty())
	{
		RwChar chPath[MAX_PATH];
		DWORD dwLen = ::GetFullPathName(NTL_PACK_FILE_PATH, MAX_PATH, chPath, nullptr);
		if(dwLen > 0 && dwLen < MAX_PATH)
			m_strPackRoot = chPath;
		else
			m_strPackRoot = NTL_PACK_FILE_PATH;
	}

	return m_strPackRoot;
}

void CNtlPLResoucePackManager::GetVolumePath(RwUInt8 byPackType, RwUInt8 byUnit, std::string& strPath)
{
	std::string strPackFileName;
	m_pResPack[byPackType]->GetPackDataFileName(byUnit, strPackFileName);

	strPath = GetPackRoot();
	strPath += strPackFileName;
}

void CNtlPLResoucePackManager::FillPackFileData(RwUInt8 byPackType, const SFilePackHeaderElement *pElement, SPackResFileData& sPackFileData)
{
	GetVolumePath(byPackType, pElement->byUnitKey, sPackFileData.strPackFileName);

	sPackFileData.uiOffset		= pElement->uiOffset;
	sPackFileData.uiSize		= pElement->uiSize;
	sPackFileData.uiStoredSize	= pElement->uiStoredSize;
	sPackFileData.byCodec		= pElement->byCodec;
}

RwBool CNtlPLResoucePackManager::ReadStored(const std::string& strPath, RwUInt32 uiOffset, void *pBuffer, RwUInt32 uiSize)
{
	// a volume stays open for the next read; a loose file (the model tool edits them) is opened each time
	const std::string& strRoot = GetPackRoot();
	const RwBool bVolume = strPath.compare(0, strRoot.size(), strRoot) == 0;

	HANDLE hFile = INVALID_HANDLE_VALUE;
	if(bVolume)
	{
		std::lock_guard<std::mutex> lock(m_mutexVolume);

		std::unordered_map<std::string, void*>::iterator it = m_mapVolume.find(strPath);
		if(it != m_mapVolume.end())
		{
			hFile = (*it).second;
		}
		else
		{
			hFile = ::CreateFile(strPath.c_str(), GENERIC_READ, FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE, nullptr, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, nullptr);
			if(hFile == INVALID_HANDLE_VALUE)
				return FALSE;

			m_mapVolume[strPath] = hFile;
		}
	}
	else
	{
		hFile = ::CreateFile(strPath.c_str(), GENERIC_READ, FILE_SHARE_READ | FILE_SHARE_WRITE, nullptr, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, nullptr);
		if(hFile == INVALID_HANDLE_VALUE)
			return FALSE;
	}

	// a positional read: there is no shared file position for the threads to race on
	RwBool		bSuccess	= TRUE;
	RwUInt8		*pDst		= static_cast<RwUInt8*>(pBuffer);
	RwUInt64	uiPos		= uiOffset;
	RwUInt32	uiLeft		= uiSize;
	while(uiLeft > 0)
	{
		OVERLAPPED sOverlapped = {};
		sOverlapped.Offset		= static_cast<DWORD>(uiPos & 0xFFFFFFFF);
		sOverlapped.OffsetHigh	= static_cast<DWORD>(uiPos >> 32);

		DWORD dwRead = 0;
		if(!::ReadFile(hFile, pDst, uiLeft, &dwRead, &sOverlapped) || dwRead == 0)
		{
			bSuccess = FALSE;
			break;
		}

		pDst	+= dwRead;
		uiPos	+= dwRead;
		uiLeft	-= dwRead;
	}

	if(!bVolume)
		::CloseHandle(hFile);

	return bSuccess;
}

RwBool CNtlPLResoucePackManager::ReadEntry(const SPackResFileData& sPackFileData, void *pBuffer)
{
	if(sPackFileData.byCodec == NTL_PACK_CODEC_STORED)
		return ReadStored(sPackFileData.strPackFileName, sPackFileData.uiOffset, pBuffer, sPackFileData.uiSize);

	if(sPackFileData.byCodec != NTL_PACK_CODEC_ZSTD || sPackFileData.uiStoredSize == 0)
		return FALSE;

	std::vector<RwUInt8> vecStored(sPackFileData.uiStoredSize);
	if(!ReadStored(sPackFileData.strPackFileName, sPackFileData.uiOffset, vecStored.data(), sPackFileData.uiStoredSize))
		return FALSE;

	if(t_ZstdContext.pDCtx == nullptr)
		t_ZstdContext.pDCtx = ZSTD_createDCtx();

	if(t_ZstdContext.pDCtx == nullptr)
		return FALSE;

	size_t uiDecoded = ZSTD_decompressDCtx(t_ZstdContext.pDCtx, pBuffer, sPackFileData.uiSize, vecStored.data(), sPackFileData.uiStoredSize);
	if(ZSTD_isError(uiDecoded) || uiDecoded != sPackFileData.uiSize)
	{
		DBO_WARNING_MESSAGE("pack entry does not decode: " << sPackFileData.strPackFileName << " offset " << sPackFileData.uiOffset);
		return FALSE;
	}

	return TRUE;
}

FILE* CNtlPLResoucePackManager::OpenEntryFile(const SPackResFileData& sPackFileData)
{
	if(sPackFileData.byCodec == NTL_PACK_CODEC_STORED)
	{
		FILE *fp = nullptr;
		if(fopen_s(&fp, sPackFileData.strPackFileName.c_str(), "rb") != 0)
			return nullptr;

		fseek(fp, sPackFileData.uiOffset, SEEK_SET);
		return fp;
	}

	if(sPackFileData.uiSize == 0)
		return nullptr;

	std::vector<RwUInt8> vecData(sPackFileData.uiSize);
	if(!ReadEntry(sPackFileData, vecData.data()))
		return nullptr;

	// the readers seek and read through a FILE*, so they get a temporary file of the decoded bytes
	HANDLE hFile = LendTempFile(vecData.data(), sPackFileData.uiSize);
	if(hFile == INVALID_HANDLE_VALUE)
		return nullptr;

	int iFd = _open_osfhandle(reinterpret_cast<intptr_t>(hFile), _O_RDONLY | _O_BINARY);
	if(iFd == -1)
	{
		::CloseHandle(hFile);
		return nullptr;
	}

	FILE *fp = _fdopen(iFd, "rb");
	if(fp == nullptr)
	{
		_close(iFd);
		return nullptr;
	}

	setvbuf(fp, nullptr, _IOFBF, 64 * 1024);
	return fp;
}

void CNtlPLResoucePackManager::CloseVolumes(void)
{
	std::lock_guard<std::mutex> lock(m_mutexVolume);

	std::unordered_map<std::string, void*>::iterator it;
	for(it = m_mapVolume.begin(); it != m_mapVolume.end(); ++it)
		::CloseHandle((*it).second);

	m_mapVolume.clear();
}

void* CNtlPLResoucePackManager::ReadEntryAlloc(RwUInt8 byPackType, const SFilePackHeaderElement *pElement)
{
	if(pElement->uiSize == 0)
		return nullptr;

	SPackResFileData sPackFileData;
	FillPackFileData(byPackType, pElement, sPackFileData);

	BYTE *pData = NTL_NEW BYTE[pElement->uiSize];
	if(!ReadEntry(sPackFileData, pData))
	{
		NTL_ARRAY_DELETE(pData);
		return nullptr;
	}

	return pData;
}

void CNtlPLResoucePackManager::FilterPathBuffer(const RwChar *pPath, const RwChar *pFileName)
{
	RwInt32 iOffset = 0;
	RwInt32 iLen = 0;

	// 확장자 filter 만들기.
	iLen = (RwInt32)strlen(pFileName);
	for(RwInt32 i = 0; i < iLen; i++)
	{
		m_chFileBuffer[iOffset] = tolower(pFileName[i]);

		if(m_chFileBuffer[iOffset] == '/')
			m_chFileBuffer[iOffset] = '\\';

		if(m_chFileBuffer[iOffset] == '\\' && iOffset > 0)
		{
			if(m_chFileBuffer[iOffset-1] != '\\')
				iOffset++;
		}
		else
			iOffset++;
	}

	m_chFileBuffer[iOffset] = 0;

	if(pPath == NULL)
		return;

	// path를 소문자로 만들기.
	m_iCurrPathNum = 0;
	iOffset = 0;
	iLen = (RwInt32)strlen(pPath);
	for(RwInt32 i = 0; i < iLen; i++)
	{
		if(pPath[i] == ';')
		{
			m_chPathBuffer[m_iCurrPathNum][iOffset] = 0;
			iOffset = 0;
			m_iCurrPathNum++;
		}

		m_chPathBuffer[m_iCurrPathNum][iOffset] = tolower(pPath[i]);
		if(m_chPathBuffer[m_iCurrPathNum][iOffset] == '/')
			m_chPathBuffer[m_iCurrPathNum][iOffset] = '\\';

		if(m_chPathBuffer[m_iCurrPathNum][iOffset] == '\\')
		{
			if(iOffset > 0)
				if(m_chPathBuffer[m_iCurrPathNum][iOffset-1] != '\\')
					iOffset++;
		}
		else
			iOffset++;
	}

	m_chPathBuffer[m_iCurrPathNum][iOffset] = 0;
}


void CNtlPLResoucePackManager::CheckMemoryBuffer(RwInt32 iSize)
{
	if(iSize > m_iMemSize)
	{
		m_iMemSize = iSize;

		NTL_ARRAY_DELETE( m_pMemBuffer );

		m_pMemBuffer = NTL_NEW RwChar [m_iMemSize];
	}
}


RwTexture* CNtlPLResoucePackManager::LoadTexture(const RwChar *pPath, const RwChar *pFileName, const RwChar *pMaskName)
{
	if(m_uiFlags == 0)
		return NULL;

	FilterPathBuffer(pPath, pFileName);

	// find header.

#define PACK_TEXUTRE_EXT_PNG	0
#define PACK_TEXUTRE_EXT_BMP	1
#define PACK_TEXUTRE_EXT_DDS	2

	static RwChar chExt[3][5] = {".png", ".bmp", ".dds" };

	SFilePackHeaderElement *pElement = NULL;
	CNtlPLResourcePack *pResPack = m_pResPack[NTL_PACK_TYPE_TEXTURE];
	RwUInt8 byExtType = 0;
	
	for (RwInt32 j = 0; j <= m_iCurrPathNum; j++)
	{
		RwChar *pPathRoot = rwstrstr(m_chPathBuffer[j], "texture");
		if (pPathRoot == NULL)
		{
			DBO_WARNING_MESSAGE("1 Load texture: " << pFileName << " path " << pPath);
			return NULL;
		}

		m_iBufferSize	= 0;
		byExtType		= 0;

		m_chFullBuffer[m_iBufferSize++] = '.';
		m_chFullBuffer[m_iBufferSize++] = '\\';

		strcpy_s(&m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot);
		m_iBufferSize += strlen(pPathRoot);

		strcpy_s(&m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, m_chFileBuffer);
		m_iBufferSize += strlen(m_chFileBuffer);
			
		RwChar *extender  = rwstrrchr(m_chFileBuffer, '.');
		if( extender != NULL )
		{
			m_chFullBuffer[m_iBufferSize] = 0;

			for(RwInt32 i = 0; i < 3; i++)
			{
				if(_stricmp(extender, chExt[i]) == 0)
				{
					byExtType = i;
					break;
				}
			}

			pElement = pResPack->FindHeader(m_chFullBuffer);
			if(pElement)
				goto ResourcPackTextureLoad_Exit;
		}
		else
		{
			RwInt32 iTempOffset = m_iBufferSize;

			for(RwInt32 i = 0; i < 3; i++)
			{
				m_iBufferSize = iTempOffset;
				strcpy_s(&m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, chExt[i]);
				m_iBufferSize += strlen(chExt[i]);
				m_chFullBuffer[m_iBufferSize] = 0;

				pElement = pResPack->FindHeader(m_chFullBuffer);
				if(pElement)
				{
					byExtType = i;
					goto ResourcPackTextureLoad_Exit;
				}
			}
		}
	}

ResourcPackTextureLoad_Exit:

	if (pElement == NULL)
	{
		DBO_WARNING_MESSAGE("2 Load texture: " << pFileName << " path " << pPath);
		return NULL;
	}

	SPackResFileData sPackFileData;
	FillPackFileData(NTL_PACK_TYPE_TEXTURE, pElement, sPackFileData);

	SNtlPackImage sPackImage;
	sPackImage.pName				= pFileName;
	sPackImage.pMaskName			= pMaskName;
	sPackImage.strPackFileName		= sPackFileData.strPackFileName;
	sPackImage.uiPackOffset			= sPackFileData.uiOffset;
	sPackImage.uiPackSize			= sPackFileData.uiSize;

	// dds and png are decoded from memory; RenderWare reads a bmp from the volume itself, so the packer stores those as they are
	RwUInt8 *pPackData = nullptr;
	if(byExtType != PACK_TEXUTRE_EXT_BMP)
	{
		pPackData = static_cast<RwUInt8*>(RwMalloc(sPackFileData.uiSize, rwMEMHINTDUR_GLOBAL));
		if(pPackData == nullptr || !ReadEntry(sPackFileData, pPackData))
		{
			if(pPackData)
				RwFree(pPackData);

			DBO_WARNING_MESSAGE("fail read texture: " << pFileName << " path " << pPath);
			return NULL;
		}

		sPackImage.pPackData = pPackData;
	}
	else if(sPackFileData.byCodec != NTL_PACK_CODEC_STORED)
	{
		DBO_WARNING_MESSAGE("compressed bmp in the texture pack: " << pFileName);
		return NULL;
	}

	RwTexture *pTexture = NULL;
	if(byExtType == PACK_TEXUTRE_EXT_DDS)
		pTexture = Ntl_D3D9DDSTextureRead(&sPackImage);
	else if(byExtType == PACK_TEXUTRE_EXT_PNG)
		pTexture = Ntl_PNGTextureRead(&sPackImage);
	else if(byExtType == PACK_TEXUTRE_EXT_BMP)
		pTexture = Ntl_BMPTextureRead(&sPackImage);

	if(pPackData)
		RwFree(pPackData);

	if (!pTexture)
	{
		DBO_WARNING_MESSAGE("fail Load texture: " << pFileName << " path " << pPath << " byExtType: " << (int)byExtType);
	}

	return pTexture;
}

RwBool CNtlPLResoucePackManager::LoadObject(const RwChar *pFileName, SPackResFileData& sPackFileData)
{
	if(m_uiFlags == 0)
		return FALSE;

	// a loose file is handed out like a pack entry (whole file, offset 0): callers read it with fopen, not the RW file system
	if(m_bLooseObjectFirst)
	{
		struct _stat64 st;
		if(_stat64(pFileName, &st) == 0 && (st.st_mode & _S_IFREG))
		{
			sPackFileData.strPackFileName = pFileName;
			sPackFileData.uiOffset = 0;
			sPackFileData.uiSize = (RwUInt32)st.st_size;
			sPackFileData.uiStoredSize = sPackFileData.uiSize;
			sPackFileData.byCodec = NTL_PACK_CODEC_STORED;
			return TRUE;
		}
	}

	FilterPathBuffer(NULL, pFileName);

	SFilePackHeaderElement *pElement = NULL;
	RwChar *pPathRoot = NULL;

	static char szPath[4096];
	static char szName[1024];
	static std::string strPath;

	_splitpath_s( m_chFileBuffer, 0, 0, szPath, 4096, szName, 1024, 0, 0 );
	strPath = szPath;

	if ( strPath.find( "character" ) != std::string::npos )
	{
		pPathRoot = rwstrstr(m_chFileBuffer, "character");
	}
	if ( strPath.find( "item" ) != std::string::npos )
	{
		pPathRoot = rwstrstr(m_chFileBuffer, "item");
	}
	if ( strPath.find( "object" ) != std::string::npos )
	{
		pPathRoot = rwstrstr(m_chFileBuffer, "object");
	}
	if ( strPath.find( "effect" ) != std::string::npos )
	{
		pPathRoot = rwstrstr(m_chFileBuffer, "effect");
	}
	if ( strPath.find( "world" ) != std::string::npos )
	{
		pPathRoot = rwstrstr(m_chFileBuffer, "world");
	}

	// a file outside the packed folders (the meshes of the world editor, tool/saber) is never in a pack
	if ( pPathRoot == NULL )
		return FALSE;

	m_iBufferSize	= 0;
	m_chFullBuffer[m_iBufferSize++] = '.';
	m_chFullBuffer[m_iBufferSize++] = '\\';

	strcpy_s(&m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot);
	m_iBufferSize += strlen(pPathRoot);
	m_chFullBuffer[m_iBufferSize] = 0;

	RwChar *extender  = rwstrrchr(m_chFileBuffer, '.');
	if( extender == NULL )
		return FALSE;

	CNtlPLResourcePack *pResPack = m_pResPack[NTL_PACK_TYPE_OBJECT];
	pElement = pResPack->FindHeader(m_chFullBuffer);
	if(pElement == NULL)
		return FALSE;

	FillPackFileData(NTL_PACK_TYPE_OBJECT, pElement, sPackFileData);

	return TRUE;
}

RwBool CNtlPLResoucePackManager::LoadTerrain(const RwChar *pFileName, SPackResFileData& sPackFileData)
{
	if(m_uiFlags == 0)
		return FALSE;

	FilterPathBuffer(NULL, pFileName);

	SFilePackHeaderElement *pElement = NULL;
	RwChar *pPathRoot = NULL;
	
	m_iBufferSize	= 0;

	pPathRoot = rwstrstr(m_chFileBuffer, "world");
	
	m_chFullBuffer[m_iBufferSize++] = '.';
	m_chFullBuffer[m_iBufferSize++] = '\\';

	strcpy_s(&m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot);
	m_iBufferSize += strlen(pPathRoot);
	m_chFullBuffer[m_iBufferSize] = 0;
	
	CNtlPLResourcePack *pResPack = m_pResPack[NTL_PACK_TYPE_TERRAIN];
	pElement = pResPack->FindHeader(m_chFullBuffer);
	if(pElement == NULL)
		return FALSE;

	FillPackFileData(NTL_PACK_TYPE_TERRAIN, pElement, sPackFileData);

	return TRUE;
}

void CNtlPLResoucePackManager::LoadGui(const RwChar *pFileName, void **pData, RwUInt32 *uiSize)
{
	*pData	= NULL;
	*uiSize = 0;

	if(m_uiFlags == 0)
		return;

	FilterPathBuffer(NULL, pFileName);

	SFilePackHeaderElement *pElement = NULL;
	RwChar *pPathRoot = NULL;
	
	m_iBufferSize	= 0;

	pPathRoot = rwstrstr(m_chFileBuffer, "gui");
	
	m_chFullBuffer[m_iBufferSize++] = '.';
	m_chFullBuffer[m_iBufferSize++] = '\\';

	strcpy_s(&m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot);
	m_iBufferSize += strlen(pPathRoot);
	m_chFullBuffer[m_iBufferSize] = 0;
	
	CNtlPLResourcePack *pResPack = m_pResPack[NTL_PACK_TYPE_GUI];
	pElement = pResPack->FindHeader(m_chFullBuffer);
	if(pElement == NULL)
		return;

	*pData = ReadEntryAlloc(NTL_PACK_TYPE_GUI, pElement);
	if(*pData)
		*uiSize = pElement->uiSize;

	return;
}

void CNtlPLResoucePackManager::LoadFlash(const RwChar *pFileName, void **pData, RwInt32 *iSize)
{
	*pData	= NULL;
	*iSize = 0;

	if(m_uiFlags == 0)
		return;

	FilterPathBuffer(NULL, pFileName);

	SFilePackHeaderElement *pElement = NULL;
	RwChar *pPathRoot = NULL;

	m_iBufferSize	= 0;

	pPathRoot = rwstrstr(m_chFileBuffer, "flash");

	m_chFullBuffer[m_iBufferSize++] = '.';
	m_chFullBuffer[m_iBufferSize++] = '\\';

	strcpy_s(&m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot);
	m_iBufferSize += strlen(pPathRoot);
	m_chFullBuffer[m_iBufferSize] = 0;

	CNtlPLResourcePack *pResPack = m_pResPack[NTL_PACK_TYPE_FLASH];
	pElement = pResPack->FindHeader(m_chFullBuffer);
	if(pElement == NULL)
		return;

	// Flash Size占쏙옙 int占쏙옙 占쏙옙占쏙옙.
	if(pElement->uiSize >= 0x80000000 )
		return;

	*pData = ReadEntryAlloc(NTL_PACK_TYPE_FLASH, pElement);
	if(*pData)
		*iSize = static_cast<RwInt32>(pElement->uiSize);

	return;
}

void CNtlPLResoucePackManager::LoadSound(const RwChar *pFileName, void **pData, RwInt32 *iSize)
{
	*pData	= NULL;
	*iSize = 0;

	if(m_uiFlags == 0)
		return;

	FilterPathBuffer(NULL, pFileName);

	SFilePackHeaderElement *pElement = NULL;
	RwChar *pPathRoot = NULL;

	m_iBufferSize	= 0;

	pPathRoot = rwstrstr(m_chFileBuffer, "sound");

	m_chFullBuffer[m_iBufferSize++] = '.';
	m_chFullBuffer[m_iBufferSize++] = '\\';

	strcpy_s(&m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot);
	m_iBufferSize += strlen(pPathRoot);
	m_chFullBuffer[m_iBufferSize] = 0;

	CNtlPLResourcePack *pResPack = m_pResPack[NTL_PACK_TYPE_SOUND];
	pElement = pResPack->FindHeader(m_chFullBuffer);
	if(pElement == NULL)
		return;

	*pData = ReadEntryAlloc(NTL_PACK_TYPE_SOUND, pElement);
	if(*pData)
		*iSize = static_cast<RwInt32>(pElement->uiSize);

	return;
}


void CNtlPLResoucePackManager::LoadLanguage( const RwChar* pFileName, void** pData, RwInt32* iSize ) 
{
    *pData	= NULL;
    *iSize = 0;

    if(m_uiFlags == 0)
        return;

    FilterPathBuffer(NULL, pFileName);

    SFilePackHeaderElement *pElement = NULL;
    RwChar *pPathRoot = NULL;

    m_iBufferSize	= 0;

    pPathRoot = rwstrstr(m_chFileBuffer, "language");

    m_chFullBuffer[m_iBufferSize++] = '.';
    m_chFullBuffer[m_iBufferSize++] = '\\';

    strcpy_s(&m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot);
    m_iBufferSize += strlen(pPathRoot);
    m_chFullBuffer[m_iBufferSize] = 0;

    CNtlPLResourcePack *pResPack = m_pResPack[NTL_PACK_TYPE_LANGUAGE];
    pElement = pResPack->FindHeader(m_chFullBuffer);
    if(pElement == NULL)
        return;

	*pData = ReadEntryAlloc(NTL_PACK_TYPE_LANGUAGE, pElement);
	if(*pData)
		*iSize = static_cast<RwInt32>(pElement->uiSize);

    return;
}

void CNtlPLResoucePackManager::LoadScript( const RwChar* pFileName, void** pData, RwInt32* iSize ) 
{
    *pData	= NULL;
    *iSize = 0;

    if(m_uiFlags == 0)
        return;

    FilterPathBuffer(NULL, pFileName);

    SFilePackHeaderElement *pElement = NULL;
    RwChar *pPathRoot = NULL;

    m_iBufferSize	= 0;

    pPathRoot = rwstrstr(m_chFileBuffer, "script");

    m_chFullBuffer[m_iBufferSize++] = '.';
    m_chFullBuffer[m_iBufferSize++] = '\\';

    strcpy_s(&m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot);
    m_iBufferSize += strlen(pPathRoot);
    m_chFullBuffer[m_iBufferSize] = 0;

    CNtlPLResourcePack *pResPack = m_pResPack[NTL_PACK_TYPE_SCRIPT];
    pElement = pResPack->FindHeader(m_chFullBuffer);
#if defined(_WIN64)
    OutputDebugStringA("LoadScript lookup: ");
    OutputDebugStringA(m_chFullBuffer);
    OutputDebugStringA("\nPack keys:\n");
    auto& headers = pResPack->GetHeaders();
    for (auto& h : headers) {
        OutputDebugStringA(h.first.c_str());
        OutputDebugStringA("\n");
    }
    OutputDebugStringA("---\n");
#endif
    if(pElement == NULL)
        return;

	*pData = ReadEntryAlloc(NTL_PACK_TYPE_SCRIPT, pElement);
	if(*pData)
		*iSize = static_cast<RwInt32>(pElement->uiSize);

    return;
}

void CNtlPLResoucePackManager::LoadProperty( const RwChar* pFileName, void** pData, RwInt32* iSize ) 
{
    *pData	= NULL;
    *iSize = 0;

    if(m_uiFlags == 0)
        return;

    FilterPathBuffer(NULL, pFileName);

    SFilePackHeaderElement *pElement = NULL;
    RwChar *pPathRoot = NULL;

    m_iBufferSize	= 0;

    pPathRoot = rwstrstr(m_chFileBuffer, "property");

    m_chFullBuffer[m_iBufferSize++] = '.';
    m_chFullBuffer[m_iBufferSize++] = '\\';

    strcpy_s(&m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot);
    m_iBufferSize += strlen(pPathRoot);
    m_chFullBuffer[m_iBufferSize] = 0;

    CNtlPLResourcePack *pResPack = m_pResPack[NTL_PACK_TYPE_PROPERTY];
    pElement = pResPack->FindHeader(m_chFullBuffer);
    if(pElement == NULL)
        return;

	*pData = ReadEntryAlloc(NTL_PACK_TYPE_PROPERTY, pElement);
	if(*pData)
		*iSize = static_cast<RwInt32>(pElement->uiSize);
}

void CNtlPLResoucePackManager::LoadTable( const RwChar* pFileName, void** pData, RwInt32* iSize ) 
{
	*pData	= NULL;
	*iSize = 0;

	if(m_uiFlags == 0)
		return;
	
	FilterPathBuffer(NULL, pFileName);

	SFilePackHeaderElement *pElement = NULL;
	RwChar *pPathRoot = NULL;

	m_iBufferSize	= 0;

	pPathRoot = rwstrstr(m_chFileBuffer, "data");

	m_chFullBuffer[m_iBufferSize++] = '.';
	m_chFullBuffer[m_iBufferSize++] = '\\';

	strcpy_s(&m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot);
	m_iBufferSize += strlen(pPathRoot);
	m_chFullBuffer[m_iBufferSize] = 0;

	CNtlPLResourcePack *pResPack = m_pResPack[NTL_PACK_TYPE_TABLE];
	pElement = pResPack->FindHeader(m_chFullBuffer);
	if (pElement == NULL)
	{
		return;
	}

	*pData = ReadEntryAlloc(NTL_PACK_TYPE_TABLE, pElement);
	if(*pData)
		*iSize = static_cast<RwInt32>(pElement->uiSize);
}

bool CNtlPLResoucePackManager::IsExistSoundFile(const RwChar *pFileName)
{
	if(m_uiFlags == 0)
		return false;

	FilterPathBuffer(NULL, pFileName);

	SFilePackHeaderElement *pElement = NULL;
	RwChar *pPathRoot = NULL;

	m_iBufferSize	= 0;

	pPathRoot = rwstrstr(m_chFileBuffer, "sound");

	m_chFullBuffer[m_iBufferSize++] = '.';
	m_chFullBuffer[m_iBufferSize++] = '\\';

	strcpy_s(&m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot);
	m_iBufferSize += strlen(pPathRoot);
	m_chFullBuffer[m_iBufferSize] = 0;

	CNtlPLResourcePack *pResPack = m_pResPack[NTL_PACK_TYPE_SOUND];
	pElement = pResPack->FindHeader(m_chFullBuffer);
	if(pElement == NULL)
		return false;

	std::string strVolume;
	GetVolumePath(NTL_PACK_TYPE_SOUND, pElement->byUnitKey, strVolume);

	return ::GetFileAttributes(strVolume.c_str()) != INVALID_FILE_ATTRIBUTES;
}



RwTexture* ResourcPackTextureLoad(const RwChar *pPath, const RwChar *pFileName, const RwChar *pMaskName)
{
	return GetNtlResourcePackManager()->LoadTexture(pPath, pFileName, pMaskName);
}

void GuiPackLoad(const RwChar *pFileName, void **pData, unsigned int *uiSize)
{
	GetNtlResourcePackManager()->LoadGui(pFileName, pData, uiSize);
}

void FlashPackLoad(const RwChar *pFileName, void **pData, int *iSize)
{
	GetNtlResourcePackManager()->LoadFlash( pFileName, pData, iSize );
}

void SoundPackLoad(const RwChar *pFileName, void **pData, int *iSize)
{
	GetNtlResourcePackManager()->LoadSound( pFileName, pData, iSize );
}

void LanguagePackLoad(const RwChar *pFileName, void **pData, int *iSize)
{
	GetNtlResourcePackManager()->LoadLanguage( pFileName, pData, iSize );
}

void ScriptPackLoad( const RwChar* pFileName, void **pData, int *iSize )
{
	GetNtlResourcePackManager()->LoadScript( pFileName, pData, iSize );
}

bool IsExistSoundFile(const RwChar *pFileName)
{
	return GetNtlResourcePackManager()->IsExistSoundFile(pFileName);
}

//////////////////////////////////////////////////////////////////////////

CTablePackLoad::CTablePackLoad( void )
{
}

CTablePackLoad::~CTablePackLoad( void )
{
}

bool CTablePackLoad::Call( const char* pfilename, CNtlFileSerializer* pSeralize, const char* pszCryptPassword ) 
{
	if ( pszCryptPassword )
	{
		char* pBuffer = NULL;
		RwInt32 iBufferSize = 0;
		
		GetNtlResourcePackManager()->LoadTable( pfilename, (void**)&pBuffer, &iBufferSize );
		if ( NULL == pBuffer || 0 == iBufferSize )
		{
			NTL_ARRAY_DELETE( pBuffer );

			return false;
		}
		
		if ( !pSeralize->LoadFile( pBuffer, iBufferSize, TRUE, (char*)pszCryptPassword ) )
		{
			NTL_ARRAY_DELETE( pBuffer );

			return false;
		}

		NTL_ARRAY_DELETE( pBuffer );
	}
	else
	{
		void* pBuffer = NULL;
		RwInt32 iBufferSize = 0;


		GetNtlResourcePackManager()->LoadTable( pfilename, (void**)&pBuffer, &iBufferSize );
		if ( NULL == pBuffer || 0 == iBufferSize )
		{
			NTL_ARRAY_DELETE( pBuffer );

			return false;
		}

		pSeralize->In( pBuffer, iBufferSize );

		NTL_ARRAY_DELETE( pBuffer );
	}

	return true;
}
