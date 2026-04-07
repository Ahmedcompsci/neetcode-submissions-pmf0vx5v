class Solution {
    public int[] twoSum(int[] nums, int target) {
        // new hashmap 
        Map<Integer, Integer> prevMap = new HashMap<>();

     for(int i = 0; i < nums.length; i++){
        // we are taking the value of nums arrayh and putting it num
        // for the hash map to go. 
        int num = nums[i];
        // 9-2 = 7
        int complement = target - num; 
        
        if (prevMap.containsKey(complement)) {
              return new int[] { prevMap.get(complement), i };
        } // end of if
     
        prevMap.put(num, i);
    } // end of for loop
      return new int[] {};
} // end of public 

} // end of class
