#ifndef WR_WRCOURSE_H
#define WR_WRCOURSE_H

// Functions of wrCourse.c.

#include <dolphin.h>
#include <wr/coursefiles.h>

void InitCourseNST(u8 course);
void UpdateCourseSceneAndCulling(void);
void DrawCourseGeometry(void);
void FreeCourseNST(void);
void DrawSprites(void);

extern char* MovieFilePathList[10][5][3];
extern CourseFiles CourseVariantFiles[10][21];
extern s16 StuntCourseVariants[10][3]; // stunt mode weather variant by course and difficulty
extern RewardCourseFiles RewardVariantFiles[10][3];

#endif // WR_WRCOURSE_H
