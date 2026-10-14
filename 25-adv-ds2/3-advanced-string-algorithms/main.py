# Advanced String Algorithms - Python example (KMP pattern search)

def compute_lps(pattern):
    """
    Computes the Longest Proper Prefix which is also a Suffix (LPS) array.
    The LPS array is a pre-processing step for the KMP algorithm.
    lps[i] stores the length of the longest proper prefix of pattern[0...i] which is also a suffix of pattern[0...i].
    """
    lps = [0] * len(pattern)
    length = 0  # Length of the previous longest prefix suffix
    i = 1
    # The loop calculates lps[i] for i from 1 to len(pattern)-1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            # If characters match, we extend the current longest prefix suffix.
            length += 1
            lps[i] = length
            i += 1
        else:
            # If characters do not match.
            if length != 0:
                # We fall back to the previous longest prefix suffix.
                # This is the core idea of KMP. We don't go back to the beginning.
                length = lps[length - 1]
            else:
                # If length is 0, it means we can't extend any prefix, so lps[i] is 0.
                lps[i] = 0
                i += 1
    return lps

def kmp_search(text, pattern):
    """
    Finds all occurrences of a pattern in a text using the KMP algorithm.
    """
    lps = compute_lps(pattern)
    i = 0  # index for text
    j = 0  # index for pattern
    positions = []

    while i < len(text):
        # If characters match, move to the next characters in both text and pattern.
        if text[i] == pattern[j]:
            i += 1
            j += 1

            # If we have found the full pattern.
            if j == len(pattern):
                # Record the starting position of the match.
                positions.append(i - j)
                # Continue searching for more occurrences.
                # We use the lps array to decide the next position in the pattern to compare.
                j = lps[j - 1]
        else:
            # If there is a mismatch.
            if j != 0:
                # We do not need to start from the beginning of the pattern.
                # We can resume from the position given by lps[j-1].
                j = lps[j - 1]
            else:
                # If j is 0, it means the first character of the pattern did not match.
                # So we move to the next character in the text.
                i += 1
    return positions

if __name__ == "__main__":
    text = "ababcabcabababd"
    pattern = "ababd"
    # The lps array for "ababd" will be [0, 0, 1, 2, 0].
    # This is because:
    # 'a' -> no proper prefix, so 0
    # 'ab' -> no proper prefix that is also a suffix, so 0
    # 'aba' -> 'a' is a proper prefix and suffix, length 1
    # 'abab' -> 'ab' is a proper prefix and suffix, length 2
    # 'ababd' -> no proper prefix that is also a suffix, so 0
    
    # The search will find the pattern at index 10.
    print(f"Pattern '{pattern}' found at indices: {kmp_search(text, pattern)}")  # Output: [10]
