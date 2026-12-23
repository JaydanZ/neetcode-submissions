class Solution {
    /**
     * @param {number[][]} intervals
     * @return {number[][]}
     */
    merge(intervals) {
        // approach:
        // sorting the array, makes it easier to work with
        // to see if intervals overlap, we really only need to keep track of the end (for the trackedInterval we are looking at)
        // trackedInterval[1] >= y[0], then we merge, then iterate to next interval
        // otherwise, push interval onto the array (mergedIntervals) and change trackedInterval to the current interval we are at

        // sort array
        intervals.sort((a,b) => a[0] - b[0])

        let trackedInterval = intervals[0];
        const mergedIntervals = []

        if(intervals.length === 1){
            mergedIntervals.push(trackedInterval)
            return mergedIntervals
        }

        for(let i = 1; i<intervals.length; i++){
            if(trackedInterval[1] >= intervals[i][0] && trackedInterval[1] <= intervals[i][1]){
                trackedInterval[1] = intervals[i][1]
            } else if(trackedInterval[1] >= intervals[i][0] && trackedInterval[1] > intervals[i][1]){
               continue
            } else {
                mergedIntervals.push(trackedInterval)
                trackedInterval = intervals[i]
            }
        }

        mergedIntervals.push(trackedInterval)



        return mergedIntervals
    }
}
