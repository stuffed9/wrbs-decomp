#ifndef _MSL_FDLIBM_H
#define _MSL_FDLIBM_H

#define __HI(x) *(int*)&x
#define __LO(x) *(1 + (int*)&x)
#define __HIp(x) *(int*)x
#define __LOp(x) *(1 + (int*)x)

#endif
