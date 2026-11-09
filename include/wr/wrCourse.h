#ifndef WR_WRCOURSE_H
#define WR_WRCOURSE_H

// Functions of wrCourse.c.

#include <dolphin.h>

void InitCourseNST(u8 course);
void UpdateCourseSceneAndCulling(void);
void DrawCourseGeometry(void);
void FreeCourseNST(void);
void DrawSprites(void);

#endif // WR_WRCOURSE_H
