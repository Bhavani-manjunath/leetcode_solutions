class Solution(object):
    def fullJustify(self, words, maxWidth):
        res = []
        line = []
        length = 0

        for word in words:
            if length + len(line) + len(word) > maxWidth:
                extra_space = maxWidth - length
                spaces = extra_space // max(1, len(line) - 1)
                remainder = extra_space % max(1, len(line) - 1)

                for j in range(max(1, len(line) - 1)):
                    line[j] += " " * spaces
                    if remainder:
                        line[j] += " "
                        remainder -= 1

                res.append("".join(line))
                line = []
                length = 0

            line.append(word)
            length += len(word)

        last_line = " ".join(line)
        trail_space = maxWidth - len(last_line)
        res.append(last_line + " " * trail_space)

        return res
