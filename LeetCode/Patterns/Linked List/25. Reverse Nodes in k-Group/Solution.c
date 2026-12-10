/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
struct ListNode* reverseKGroup(struct ListNode* head, int k) {
    struct ListNode *curr = head, *prev = NULL, *next = NULL;
    int count = 0;

    // Check if at least k nodes exist
    struct ListNode *temp = head;
    for (int i = 0; i < k; i++) {
        if (temp == NULL)
            return head;
        temp = temp->next;
    }

    // Reverse k nodes
    while (curr != NULL && count < k) {
        next = curr->next;
        curr->next = prev;
        prev = curr;
        curr = next;
        count++;
    }

    // Recursive call for next group
    if (next != NULL)
        head->next = reverseKGroup(next, k);

    return prev;
}