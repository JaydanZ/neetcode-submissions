class MinStack {
    constructor() {
        // initialize the stack
        this.stack = []
        this.minStack = []
    }

    /**
     * @param {number} val
     * @return {void}
     */
    push(val) {
        // push item onto the top of stack
        this.stack.push(val)
        if(this.minStack.length === 0){
            this.minStack.push(val)
        } else {
            this.minStack.push(Math.min(this.minStack[this.minStack.length - 1], val))
        }
        return null
    }

    /**
     * @return {void}
     */
    pop() {
        if(this.stack.length === 0) return
        this.stack.pop()
        this.minStack.pop()
        return null
    }

    /**
     * @return {number}
     */
    top() {
        if(this.stack.length === 0) return
        return this.stack[this.stack.length - 1]
    }

    /**
     * @return {number}
     */
    getMin() {
        if(this.stack.length === 0) return
        return this.minStack[this.minStack.length - 1]
    }
}
