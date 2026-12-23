class Solution {
    /**
     * @param {number[]} heights
     * @return {number}
     */
    maxArea(heights) {
        let firstPos = 0;
        let endPos = heights.length - 1;

        let latestMax = 0;

        function calculateMaxWater(pos1, pos2, heights){
            let result = Math.min(heights[pos1],heights[pos2]) * (pos2 - pos1);
            return result;
        }

        while(firstPos < endPos){
            let tempMaxWater = calculateMaxWater(firstPos,endPos,heights);
            if(tempMaxWater > latestMax){
                latestMax = tempMaxWater;
            }

            if(heights[firstPos] <= heights[endPos]){
                firstPos++;
            } else {
                endPos--;
            }

        }

        return latestMax;
    }
}
