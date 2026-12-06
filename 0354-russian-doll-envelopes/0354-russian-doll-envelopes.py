class Solution:
    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:

        # Step 1: Sort by width ascending,
        # and height descending for equal widths
        envelopes.sort(key=lambda x: (x[0], -x[1]))

        # Step 2: Find LIS on heights
        import bisect

        lis = []

        for w, h in envelopes:
            pos = bisect.bisect_left(lis, h)

            if pos == len(lis):
                lis.append(h)
            else:
                lis[pos] = h

        return len(lis)