# contigous -> subwindows
# in pure c++ it would be more obvious if using old std::vector<char> convention
# aaaaaaaaaaaaa -> a
# z x y z x y - increase right boundary 
# looks like stack like z, x, y, then - no, doesn't make sense. We need o(1) access to both retrieve and modify seen values
# z - seen, x - seen, y - seen -> set? {z, x, y}. When encountering duplicate, we need to move the left (!) boundary AND drop it from the set (wait, we don't need to do that. it's a duplicate so it's already present. however, consider {z, x, y, x, z, b, c, d, e, z}. If we don't remove it - ah shit, we reintroduce it anyway if we meet. Ok, better just drop anything as we move the l. But no, then we won't recoginze the duplicate. Nah, seeing z for second time doesn't render others useless). as for the right - keep updating it until the array length is hit. So as soon as r == len(nums), we stop
# {z, x, y}, then {}
# dvdf -> {d}, {d,v}, {v, d}, {v, d, f}

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        l = 0
        r = 0
        result = 0
        cur = 0
        while r < len(s):
            elem = s[r]
            if elem not in seen:
                seen.add(elem)
                result = max(result, r - l + 1)
            else:
                while l <= r and elem in seen:
                    seen.remove(s[l])
                    l += 1
                seen.add(elem)
            r += 1
        return result