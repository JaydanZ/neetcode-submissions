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
        let slow = head
        let fast = head
        let isCycle = false

        while(fast && fast.next){
            slow = slow.next
            fast = fast.next.next
            
            if(slow === fast){
                // cycle detected
                isCycle = true
                break;
            }
            
        }
        return isCycle
    }
}
