class Solution:
    # for encode we want to add a delimiter for each string in the encoded string
    # we also need to add the length of the string at the beginning of each string (i.e 3#string)

    def encode(self, strs: List[str]) -> str:
        encoded_list = list()
        for s in strs:
            encoded_list.append(f"{len(s)}#{s}")
        encoded_string = "".join(encoded_list)
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_strs = list()

        i, j = 0, 0
        while i < len(s):
            lengthOfSubstring = 0
            if s[j] != "#":
                j += 1
            else:
                lengthOfSubstring = int(s[i:j])
                i = j + 1
                j = i + lengthOfSubstring

                # build substring
                decoded_strs.append(s[i:j])
                i = j

        return decoded_strs
