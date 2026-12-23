/**
 * Definition for singly-linked list.
 * class ListNode {
 *     constructor(val = 0, next = null) {
 *         this.val = val;
 *         this.next = next;
 *     }
 * }
 */

class Solution {
    /**
     * @param {ListNode} head
     * @return {boolean}
     */
    hasCycle(head) {
        // we need to detect if there is a cycle in the linked list
        // we are initially given the head
        // approach:
        // we can use fast and slow ptrs
        // slow ptr will increase by one (moving one node at a time)
        // fast ptr will increase by two (jumping two nodes at a time)
        // if the fast and slow ptrs eventually equal each other, then we know there is a cycle and return true
        // but if the fast or slow ptrs ever equal null, then we know there is no cycle
        
        let slow = head
        let fast = head

        while(fast && fast.next){
            let next = fast.next

            fast = next.next
            slow = slow.next

            if(fast === slow){
                // is cycle
                return true
            }
        }

        return false
    }
}
