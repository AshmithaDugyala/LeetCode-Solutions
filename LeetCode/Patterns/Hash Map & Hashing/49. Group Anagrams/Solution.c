/**
 * Return an array of arrays of size *returnSize.
 * The sizes of the arrays are returned as *returnColumnSizes array.
 * Note: Both returned array and *columnSizes array must be malloced, assume caller calls free().
 */
 int cmpChar(const void* a, const void* b) {
    return (*(char*)a - *(char*)b);
}

int findKey(char** keys, int keyCount, char* key) {
    for (int i = 0; i < keyCount; i++) {
        if (strcmp(keys[i], key) == 0)
            return i;
    }
    return -1;
}
char*** groupAnagrams(char** strs, int strsSize, int* returnSize, int** returnColumnSizes) {
    char** keys = (char**)malloc(sizeof(char*) * strsSize);
    char*** groups = (char***)malloc(sizeof(char**) * strsSize);
    int* groupSizes = (int*)calloc(strsSize, sizeof(int));

    *returnColumnSizes = (int*)malloc(sizeof(int) * strsSize);
    *returnSize = 0;

    for (int i = 0; i < strsSize; i++) {

        char* temp = strdup(strs[i]);
        int len = strlen(temp);

        qsort(temp, len, sizeof(char), cmpChar);

        int idx = findKey(keys, *returnSize, temp);

        if (idx == -1) {
            idx = *returnSize;
            keys[idx] = strdup(temp);
            groups[idx] = (char**)malloc(sizeof(char*) * strsSize);
            groupSizes[idx] = 0;
            (*returnSize)++;
        }

        groups[idx][groupSizes[idx]++] = strs[i];
        free(temp);
    }

    for (int i = 0; i < *returnSize; i++) {
        (*returnColumnSizes)[i] = groupSizes[i];
    }

    free(keys);
    free(groupSizes);

    return groups;
}