/**
 * @param {number[]} matchsticks
 * @return {boolean}
 */
var makesquare = function(matchsticks) {
    let sum = matchsticks.reduce((a,b)=>a+b,0);
    if(sum % 4 !== 0) return false;
    let side = sum / 4;
    matchsticks.sort((a,b)=>b-a);
    let sides = [0,0,0,0];
    function dfs(i){
        if(i === matchsticks.length) return true;
        for(let j=0;j<4;j++){
            if(sides[j] + matchsticks[i] <= side){
                sides[j] += matchsticks[i];
                if(dfs(i+1)) return true;
                sides[j] -= matchsticks[i];
            }
            if(sides[j] === 0) break;
        }
        return false;
    }
    return dfs(0);
};