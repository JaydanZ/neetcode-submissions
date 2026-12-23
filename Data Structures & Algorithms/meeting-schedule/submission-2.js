/**
 * Definition of Interval:
 * class Interval {
 *   constructor(start, end) {
 *     this.start = start;
 *     this.end = end;
 *   }
 * }
 */

class Solution {
    /**
     * @param {Interval[]} intervals
     * @returns {boolean}
     */
    canAttendMeetings(intervals) {
        // approach:
        // maybe sort the intervals first
        // check if any intervals overlap
        // if any do, then return false
        // one way to do this: selecting one interval, loop through the rest of the intervals and see if they overlap
        // another way: keep track of tracked interval, then check if current interval overlaps with tracked interval
        // if not, set tracked interval to current interval and then iterate to next interval
        
        if(intervals.length === 0) return true
        if(intervals.length === 1) return true

        intervals.sort((a,b) => a.start - b.start)

        let trackedInterval = intervals[0]

        for(let i = 1; i < intervals.length; i++){
            let trackedEnd = trackedInterval.end
            let start = intervals[i].start

            if(trackedEnd <= start){
                // they dont overlap
                trackedInterval = intervals[i]
            } else {
                return false
            }
        }

        return true
    }
}
