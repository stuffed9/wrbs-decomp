#ifndef _WCHAR_H_
#define _WCHAR_H_

#include <stdio.h>

#if !defined(_WCHAR_T_DEFINED) && !defined(__cplusplus)
#define _WCHAR_T_DEFINED
typedef unsigned short wchar_t;
#endif

int fwide(FILE *stream, int mode);

#endif
