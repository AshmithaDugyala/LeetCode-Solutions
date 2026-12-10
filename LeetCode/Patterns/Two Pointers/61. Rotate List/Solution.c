/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
struct ListNode* rotateRight(struct ListNode* head, int k) {
    if (!head || !head->next || k == 0)
        return head;

    // Step 1: Find length and last node
    struct ListNode* curr = head;
    int len = 1;
    while (curr->next) {
        curr = curr->next;
        len++;
    }

    // Step 2: Connect last node to head (make it circular)
    curr->next = head;

    // Step 3: Find new head position
    k = k % len;
    int stepsToNewHead = len - k;

    struct ListNode* newTail = head;
    for (int i = 1; i < stepsToNewHead; i++) {
        newTail = newTail->next;
    }

    // Step 4: Break the circle
    struct ListNode* newHead = newTail->next;
    newTail->next = NULL;

    return newHead;
}