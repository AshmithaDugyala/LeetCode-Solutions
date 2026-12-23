#include <stdlib.h>

int** insert(int** intervals, int intervalsSize, int* intervalsColSize,
             int* newInterval, int newIntervalSize,
             int* returnSize, int** returnColumnSizes) {

    int** result = (int**)malloc(sizeof(int*) * (intervalsSize + 1));
    *returnColumnSizes = (int*)malloc(sizeof(int) * (intervalsSize + 1));

    int index = 0;
    int i = 0;

    // 1. Add all intervals before newInterval
    while (i < intervalsSize && intervals[i][1] < newInterval[0]) {
        result[index] = (int*)malloc(sizeof(int) * 2);
        result[index][0] = intervals[i][0];
        result[index][1] = intervals[i][1];
        (*returnColumnSizes)[index++] = 2;
        i++;
    }

    // 2. Merge overlapping intervals
    int start = newInterval[0];
    int end = newInterval[1];

    while (i < intervalsSize && intervals[i][0] <= end) {
        if (intervals[i][0] < start)
            start = intervals[i][0];
        if (intervals[i][1] > end)
            end = intervals[i][1];
        i++;
    }

    result[index] = (int*)malloc(sizeof(int) * 2);
    result[index][0] = start;
    result[index][1] = end;
    (*returnColumnSizes)[index++] = 2;

    // 3. Add remaining intervals
    while (i < intervalsSize) {
        result[index] = (int*)malloc(sizeof(int) * 2);
        result[index][0] = intervals[i][0];
        result[index][1] = intervals[i][1];
        (*returnColumnSizes)[index++] = 2;
        i++;
    }

    *returnSize = index;
    return result;
}