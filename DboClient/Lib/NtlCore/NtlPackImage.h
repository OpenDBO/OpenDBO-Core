/*****************************************************************************
 *
 * File			: NtlPackImage
 * Author		: HongHoDong
 * Copyright	: (주)NTL
 * Date			: 2007. 3. 22	
 * Abstract		: Load Pack Image(dds, png, bmp)
 *****************************************************************************
 * Desc         : 
 *
 *****************************************************************************/
#ifndef _NTL_PACK_IMAGE_H_
#define _NTL_PACK_IMAGE_H_

struct SNtlPackImage
{
	const RwChar	*pName;				//Texture 이름
	const RwChar	*pMaskName;			//Mask 이름
	
	std::string		strPackFileName;	//Pack 이름
	RwUInt32		uiPackOffset;		//Offset
	RwUInt32		uiPackSize;			//File Size
	const RwUInt8	*pPackData;			///< the file already read into memory (uiPackSize bytes); nullptr to read it from strPackFileName
	
	SNtlPackImage() : pName(nullptr), pMaskName(nullptr), uiPackOffset(0), uiPackSize(0), pPackData(nullptr) {}
};

RwTexture	*Ntl_D3D9DDSTextureRead(SNtlPackImage *pPackImage);
RwTexture	*Ntl_PNGTextureRead(SNtlPackImage *pPackImage);
RwTexture	*Ntl_BMPTextureRead(SNtlPackImage *pPackImage);

// a loose texture file under the image path (or a path of its own), read as a pack of that one file: RenderWare's
// own reader does not take the png files of this build; .png, .dds or .bmp are tried when the name has no extension
RwTexture	*Ntl_LooseTextureRead(const RwChar *pPath, const RwChar *pFileName, const RwChar *pMaskName);

#endif

