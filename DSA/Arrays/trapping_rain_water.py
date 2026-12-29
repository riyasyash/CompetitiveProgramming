def trapped_water(heights):
    """Return the volume trapped by non-negative, unit-width bars.

    Time: O(n). Extra space: O(1).
    """
    left, right = 0, len(heights) - 1
    left_max = right_max = 0
    volume = 0

    while left <= right:
        left_max = max(left_max, heights[left])
        right_max = max(right_max, heights[right])

        # The taller wall already bounds the water on the shorter side.
        if left_max <= right_max:
            volume += left_max - heights[left]
            left += 1
        else:
            volume += right_max - heights[right]
            right -= 1

    return volume
