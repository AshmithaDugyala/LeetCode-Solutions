/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
 char* mapping[] = {
    "",     // 0
    "",     // 1
    "abc",  // 2
    "def",  // 3
    "ghi",  // 4
    "jkl",  // 5
    "mno",  // 6
    "pqrs", // 7
    "tuv",  // 8
    "wxyz"  // 9
};
void backtrack(char* digits, int index, char* temp,
               char** result, int* returnSize) {
    if (digits[index] == '\0') {
        result[*returnSize] = (char*)malloc(strlen(temp) + 1);
        strcpy(result[*returnSize], temp);
        (*returnSize)++;
        return;
    }
    char* letters = mapping[digits[index] - '0'];
    for (int i = 0; letters[i] != '\0'; i++) {
        temp[index] = letters[i];
        backtrack(digits, index + 1, temp, result, returnSize);
    }
}
char** letterCombinations(char* digits, int* returnSize) {
    *returnSize = 0;
    if (digits == NULL || digits[0] == '\0')
        return NULL;
    int len = strlen(digits);
    char** result = (char**)malloc(256 * sizeof(char*));
    char* temp = (char*)malloc(len + 1);
    temp[len] = '\0';
    backtrack(digits, 0, temp, result, returnSize);
    free(temp);
    return result;
}