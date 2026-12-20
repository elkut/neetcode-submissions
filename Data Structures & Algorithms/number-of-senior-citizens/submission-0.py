class Solution:
    def countSeniors(self, details: List[str]) -> int:
        # First ten char is phonNo
        # 10th is gender
        # 11th 12th Age
        # 13th 14th SeatNo

        # look for [11][12] > 60

        senior = 0

        for person in details:
            if int((person[11] + person[12])) > 60:
                senior += 1

        return senior
