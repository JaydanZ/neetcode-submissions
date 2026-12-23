class Solution {
    /**
     * @param {number[]} numbers
     * @param {number} target
     * @return {number[]}
     */
    twoSum(numbers, target) {
        let pointerStart = 0;
        let pointerEnd = numbers.length - 1;

        let finalAnswer = [];

        for(let i = 0; i < numbers.length; i++){
            if(numbers[pointerStart] + numbers[pointerEnd] < target){
                pointerStart++;
            } else if(numbers[pointerStart] + numbers[pointerEnd] > target){
                pointerEnd--;
            } else if(numbers[pointerStart] + numbers[pointerEnd] === target){
                finalAnswer.push(pointerStart + 1);
                finalAnswer.push(pointerEnd + 1);
                break;
            }
        }

        return finalAnswer;
    }
}
