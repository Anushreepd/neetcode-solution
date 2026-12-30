class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        left = 0
        max_length = 0
        char_freq = {}
        max_freq = 0

        for right in range(len(s)):
            right_char = s[right]
            char_freq[right_char] = char_freq.get(right_char,0)+ 1
            max_freq = max(max_freq,char_freq[right_char])

            window_length = right - left + 1

            while window_length - max_freq > k :
                left_char = s[left]
                char_freq[left_char] -= 1
                left += 1
                window_length = right - left + 1

            max_length = max(max_length, window_length)

        return max_length

        