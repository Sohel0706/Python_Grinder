def SearchingChallenge(strArr):
    # Convert the array of strings into a 2D list of integers (0s and 1s)
    matrix = [list(map(int, row)) for row in strArr]
    
    # Define a function to perform DFS to mark all connected 0's
    def dfs(x, y):
        # Stack for DFS
        stack = [(x, y)]
        while stack:
            cx, cy = stack.pop()
            # If the current cell is out of bounds or is not 0, skip it
            if cx < 0 or cx >= len(matrix) or cy < 0 or cy >= len(matrix[0]) or matrix[cx][cy] != 0:
                continue
            # Mark the current cell as visited by setting it to 1
            matrix[cx][cy] = 1
            # Push all neighboring cells (up, down, left, right) to the stack
            stack.append((cx + 1, cy))
            stack.append((cx - 1, cy))
            stack.append((cx, cy + 1))
            stack.append((cx, cy - 1))

    # Variable to count the number of holes (contiguous 0's regions)
    varFiltersCg = 0
    
    # Iterate through every cell in the matrix
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] == 0:
                # Found an unvisited 0, start DFS to mark all connected 0's
                dfs(i, j)
                # Increment the hole counter
                varFiltersCg += 1

    # Return the number of holes found
    return varFiltersCg

# Test the function with an example
strArr = ["10111", 
          "10101", 
          "11101", 
          "10111"]
print(SearchingChallenge(strArr))  # Output should be 2