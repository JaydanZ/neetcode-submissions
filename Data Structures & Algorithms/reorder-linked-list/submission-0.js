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
     * @return {void}
     */
    reorderList(head) {
        // reorder the singly linked list to be [0, n-1, 1, n-2, 2, n-3, ...]
        // we can utilize two pointers
        // initally given the head of the list
        // could we use fast and slow pointers?
        // slow pointer will be current node
        // fast pointer will be current node + 1

        let slow = head
        let fast = head.next

        // Find middle of list

        while(fast && fast.next){
            slow = slow.next
            fast = fast.next.next
        }

        // Reverse second half of list

        let splitedList = slow.next
        slow.next = null
        let prev = null

        while(splitedList){
            let next = splitedList.next
            splitedList.next = prev
            prev = splitedList
            splitedList = next
        }

        // merge both lists
        let second = prev
        let first = head

        while(second){
            let nextSecond = second.next
            let nextFirst = first.next

            first.next = second
            second.next = nextFirst
            first = nextFirst
            second = nextSecond
        }

    }
}
