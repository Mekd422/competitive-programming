/**
 * @param {number} maxChoosableInteger
 * @param {number} desiredTotal
 * @return {boolean}
 */
var canIWin = function(maxChoosableInteger, desiredTotal) {
    if (desiredTotal <= 0) return true;

    const sum = (maxChoosableInteger * (maxChoosableInteger + 1)) / 2;
    
    if (sum < desiredTotal) return false;

    const memo = new Map();

    function dfs(usedMask, total) {
        if (memo.has(usedMask)) return memo.get(usedMask);

        for (let i = 1; i <= maxChoosableInteger; i++) {
            let bit = 1 << i;

            if ((usedMask & bit) === 0) {
                
                if (i >= total) {
                    memo.set(usedMask, true);
                    return true;
                }

                if (dfs(usedMask | bit, total - i) === false) {
                    memo.set(usedMask, true);
                    return true;
                }
            }
        }

        memo.set(usedMask, false);
        return false;
    }

    return dfs(0, desiredTotal);
    
};