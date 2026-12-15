# Problem: Decode XORed Array

# Method: XOR Inverse Simulation

# Logic: 

      """Start arr with first; since encoded[i] = arr[i] ^ arr[i + 1]
         XORing the previous element arr[-1] with each i in encoded recovers the next element"""


class Solution:
    def decode(self, encoded: list[int], first: int) :
        arr = [first]

        for i in encoded:
            arr.append(arr[-1] ^ i)

        return arr
