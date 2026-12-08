#include <stdlib.h>

// comparator for qsort
int compare(const void* a, const void* b) {
    int* x = *(int**)a;
    int* y = *(int**)b;
    return x[0] - y[0];
}

int** merge(int** intervals, int intervalsSize, int* intervalsColSize,
            int* returnSize, int** returnColumnSizes) {

    if (intervalsSize == 0) {
        *returnSize = 0;
        return NULL;
    }

    // sort intervals by start
    qsort(intervals, intervalsSize, sizeof(int*), compare);

    int** result = (int**)malloc(sizeof(int*) * intervalsSize);
    *returnColumnSizes = (int*)malloc(sizeof(int) * intervalsSize);

    int index = 0;

    // first interval
    result[index] = (int*)malloc(sizeof(int) * 2);
    result[index][0] = intervals[0][0];
    result[index][1] = intervals[0][1];
    (*returnColumnSizes)[index] = 2;

    for (int i = 1; i < intervalsSize; i++) {

        // overlap
        if (intervals[i][0] <= result[index][1]) {

            if (intervals[i][1] > result[index][1])
                result[index][1] = intervals[i][1];

        } else {
            // no overlap → new interval
            index++;
            result[index] = (int*)malloc(sizeof(int) * 2);
            result[index][0] = intervals[i][0];
            result[index][1] = intervals[i][1];
            (*returnColumnSizes)[index] = 2;
        }
    }

    *returnSize = index + 1;
    return result;
}