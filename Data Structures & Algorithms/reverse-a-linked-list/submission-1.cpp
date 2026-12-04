/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

 /*
 Input: head of singly linkedlist 
 Output: return head of reversed given linkedlist 
 How many temps do we need to manage pointers to reverse two singly linked list nodes. 
 N -> 1 -> 2 -> 3 -> 4 
      ^
 Node* curr = head 
 Node* prev = null 
 while curr hits end 
    temp_next = curr -> next 
    curr -> next = prev 
    prev = curr 
    curr = temp_next 
return prev

 */
class Solution {
public:
    ListNode* reverseList(ListNode* head) {
        ListNode* curr = head; 
        ListNode* prev = nullptr;
        while (curr != nullptr) { 
            ListNode* temp_next = curr -> next; 
            curr -> next = prev; 
            prev = curr; 
            curr = temp_next;
        }

        return prev;
    }
};
