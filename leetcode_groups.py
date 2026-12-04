class Solution:
    def flatten(self, x):
        output = [[]]
        for a in x:
            for b in a:
                output.append(b)
        return output
        
    def groupThePeople(self, groupSizes):
        group = []
        output = []
        while len(self.flatten(groupSizes)) > len(self.flatten(output)):
            inc_value = 1
            position = 0
            while position < len(groupSizes):

                selected_element = groupSizes[position]
                if selected_element == inc_value:
                    j = position
                    count = 0
                    while j < len(groupSizes):
                        if count == selected_element:
                            break
                        elif groupSizes[j] == selected_element:
                            group.append(j)
                            count += 1
                            j += 1
                        else:
                            j += 1
                    output.append(group)
                    group = []
                    position = 0
                elif inc_value < selected_element:
                    inc_value += 1
        return output

abc = Solution()
output = abc.groupThePeople([2,1,3,3,3,2])
print(output)