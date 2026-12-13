class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        if len(s) <= 10:
            return []

        ten_key_hm = set()
        repeated = set()
        result = []
        string = ""

        for i in range(len(s)):
            string += s[i]

            if len(string) == 10:
                if string in ten_key_hm:
                    if string not in repeated:
                        result.append(string)
                        repeated.add(string)
                else:
                    ten_key_hm.add(string)

                string = string[1:]

        return result