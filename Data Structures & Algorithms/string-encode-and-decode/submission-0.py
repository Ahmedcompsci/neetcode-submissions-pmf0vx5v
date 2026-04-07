class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res


    def decode(self, s: str) -> List[str]:

        res = []
        i = 0

        while i < len(s):
            # match digits followed by #
            match = re.match(r"(\d+)#", s[i:])
            length = int(match.group(1))

            # compute where the actual string starts
            start = i + match.end()
            res.append(s[start:start + length])

            # move pointer
            i = start + length

        return res